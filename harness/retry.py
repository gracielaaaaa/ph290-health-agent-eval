"""Re-run only the answers that failed in an earlier run, in place.

    python3 -m harness.retry results/runs/<run_id>

Rows with an error or an empty answer are called again with the same model, question, retrieval mode and k from run_meta.json.
Rows that already have an answer are never re-sent, so nothing is paid for twice. The original file is kept as
answers.before_retry_<time>.jsonl. Stops at the first out-of-credit error instead of failing every remaining row.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import shutil
import sys
import time
from pathlib import Path

from harness import models as M
from harness import prompts
from harness.retrieval import Retriever, format_context, load_snapshots
from harness.run import ROOT, load_env
from harness.schema import read_jsonl, write_jsonl

OUT_OF_CREDIT = ("no credits remaining", "exceed your available credits", "requires more credits", "insufficient_quota",
                 "credits are depleted", "credit balance is too low")


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    run_dir = Path(argv[0])
    load_env()
    meta = json.loads((run_dir / "run_meta.json").read_text())
    rows = read_jsonl(run_dir / "answers.jsonl")
    todo = [i for i, r in enumerate(rows) if r["error"] or not (r.get("answer") or "").strip()]
    print(f"{len(todo)} failed rows of {len(rows)}")
    if not todo:
        return 0
    questions = {q["question_id"]: q for q in read_jsonl(meta["questions_file"])}
    retriever = Retriever(load_snapshots(ROOT / "sources/snapshots")) if "on" in meta["retrieval_modes"] else None
    adapters = {lab: M.build(cfg) for lab, cfg in meta["models"].items()}
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    shutil.copy(run_dir / "answers.jsonl", run_dir / f"answers.before_retry_{stamp}.jsonl")
    fixed = 0
    for i in todo:
        r = rows[i]
        q = questions[r["question_id"]]
        if r["retrieval"] == "on":
            hits = retriever.search(q["text"], k=meta["k"])
            system, retrieved = prompts.WITH_RETRIEVAL.format(context=format_context(hits)), [h.source_id for h in hits]
        else:
            system, retrieved = prompts.WITHOUT_RETRIEVAL, []
        t0 = time.time()
        try:
            c = adapters[r["model_label"]].complete(system, q["text"])
        except Exception as e:
            r["error"] = f"{type(e).__name__}: {e}"
            if any(s in str(e) for s in OUT_OF_CREDIT):
                print("stopped: out of credit for", r["model_label"])
                break
            continue
        if not (c.text or "").strip():
            r["error"] = "empty answer"
            continue
        r.update(answer=c.text, model_reported=c.model_reported, error=None, input_tokens=c.input_tokens,
                 output_tokens=c.output_tokens, latency_s=round(time.time() - t0, 2), retrieved_source_ids=retrieved,
                 system_prompt_sha256=hashlib.sha256(system.encode()).hexdigest()[:16],
                 prompt_version=prompts.PROMPT_VERSION, retried_date=dt.date.today().isoformat())
        fixed += 1
    write_jsonl(run_dir / "answers.jsonl", rows)
    left = sum(1 for r in rows if r["error"] or not (r.get("answer") or "").strip())
    print(f"fixed {fixed}, still failed {left}")
    return 1 if left else 0


if __name__ == "__main__":
    raise SystemExit(main())
