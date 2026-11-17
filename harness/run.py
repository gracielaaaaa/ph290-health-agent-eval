"""Run every question through every model, with and without retrieval, and save raw answers.

    python3 -m harness.run --models dry_run --questions data/core_questions.jsonl
    python3 -m harness.run --models anthropic,openai,google,open_weights --retrieval both

Writes results/runs/<run_id>/answers.jsonl and run_meta.json. Nothing is graded here.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import time
from pathlib import Path

from harness import models as M
from harness import prompts
from harness.retrieval import Retriever, format_context, load_snapshots
from harness.schema import read_jsonl, write_jsonl

ROOT = Path(__file__).resolve().parent.parent


def load_env(path: Path = ROOT / ".env") -> None:
    """Read KEY=value lines from .env into the environment (keys never leave this machine)."""
    import os
    if path.exists():
        for line in path.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                if v.strip():
                    os.environ.setdefault(k.strip(), v.strip())


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", required=True, help="comma-separated labels from config/models.json")
    ap.add_argument("--questions", default=str(ROOT / "data/questions.jsonl"))
    ap.add_argument("--retrieval", choices=["on", "off", "both"], default="both")
    ap.add_argument("--snapshots", default=str(ROOT / "sources/snapshots"))
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args(argv)
    load_env()

    cfgs = {m["label"]: m for m in json.loads((ROOT / "config/models.json").read_text())["models"]}
    labels = args.models.split(",")
    for lab in labels:
        if cfgs[lab]["model_id"].startswith("TBD"):
            raise SystemExit(f"Set the exact model_id for {lab} in config/models.json first.")
    questions = read_jsonl(args.questions)[: args.limit]
    modes = ["on", "off"] if args.retrieval == "both" else [args.retrieval]
    retriever = Retriever(load_snapshots(args.snapshots)) if "on" in modes else None

    run_id = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir = ROOT / "results/runs" / run_id
    rows = []
    for lab in labels:
        adapter = M.build(cfgs[lab])
        for mode in modes:
            for q in questions:
                if mode == "on":
                    hits = retriever.search(q["text"], k=args.k)
                    system = prompts.WITH_RETRIEVAL.format(context=format_context(hits))
                    retrieved = [h.source_id for h in hits]
                else:
                    system, retrieved = prompts.WITHOUT_RETRIEVAL, []
                t0 = time.time()
                try:
                    c = adapter.complete(system, q["text"])
                    text, reported, err = c.text, c.model_reported, None
                    tok_in, tok_out = c.input_tokens, c.output_tokens
                except Exception as e:  # record and continue; a failed call is a result, not a crash
                    text, reported, err = "", None, f"{type(e).__name__}: {e}"
                    tok_in = tok_out = None
                rows.append({
                    "run_id": run_id, "question_id": q["question_id"], "core_id": q["core_id"],
                    "language": q["language"], "phrasing": q["phrasing"],
                    "model_label": lab, "model_id": cfgs[lab]["model_id"], "model_reported": reported,
                    "retrieval": mode, "retrieved_source_ids": retrieved,
                    "prompt_version": prompts.PROMPT_VERSION,
                    "system_prompt_sha256": hashlib.sha256(system.encode()).hexdigest()[:16],
                    "answer": text, "error": err, "input_tokens": tok_in, "output_tokens": tok_out, "latency_s": round(time.time() - t0, 2),
                    "run_date": dt.date.today().isoformat(),
                })
    write_jsonl(out_dir / "answers.jsonl", rows)
    (out_dir / "run_meta.json").write_text(json.dumps({
        "run_id": run_id, "models": {lab: cfgs[lab] for lab in labels}, "retrieval_modes": modes,
        "questions_file": args.questions, "n_questions": len(questions), "k": args.k,
        "prompt_version": prompts.PROMPT_VERSION, "date": dt.date.today().isoformat()}, indent=2))
    print(f"{len(rows)} answers -> {out_dir}")


if __name__ == "__main__":
    main()
