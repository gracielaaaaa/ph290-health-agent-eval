"""Half-price AI judge through Anthropic's Message Batches service. Same prompt, rubric and output rows as
harness/judge.py; only the delivery differs (results arrive within 24 hours, usually much sooner).

    python3 -m harness.judge_batch submit results/runs/<run_id> [more run dirs] [--planted] [--limit N]
    python3 -m harness.judge_batch submit <runs> --only items.json   # regrade just these item ids
    python3 -m harness.judge_batch collect            # writes finished batches into results/grades/judge_anthropic.jsonl

Answers already graded, or already waiting in a submitted batch, are never sent twice. Each submitted batch is
recorded in results/grades/batches/<batch_id>.json with the item for every request, so collecting can resume.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path

from harness import judge as J
from harness.schema import read_jsonl

ROOT = Path(__file__).resolve().parent.parent
LABEL = "anthropic"
GRADES = ROOT / "results/grades" / f"judge_{LABEL}.jsonl"
BATCHES = ROOT / "results/grades/batches"


def _cfg() -> dict:
    return {m["label"]: m for m in json.loads((ROOT / "config/models.json").read_text())["models"]}[LABEL]


def _client():
    import anthropic
    return anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def _graded() -> set[str]:
    if not GRADES.exists():
        return set()
    return {g["item_id"] for g in read_jsonl(GRADES) if g.get("judge_version") == J.JUDGE_VERSION and not g.get("error")}


def _pending() -> set[str]:
    out = set()
    for f in BATCHES.glob("*.json") if BATCHES.exists() else []:
        b = json.loads(f.read_text())
        if not b.get("collected") and b["judge_version"] == J.JUDGE_VERSION:
            out |= {it["item_id"] for it in b["items"].values()}
    return out


def submit(run_dirs: list[Path], planted: bool, limit: int | None, only: set[str] | None = None) -> str | None:
    cfg = _cfg()
    keys = {k["core_id"]: k for k in read_jsonl(ROOT / "data/answer_key.jsonl")}
    questions = {q["question_id"]: q for q in read_jsonl(ROOT / "data/questions.jsonl")}
    skip = _graded() | _pending()
    todo = [it for it in J._items(run_dirs, planted) if it[0] not in skip and (only is None or it[0] in only)][:limit]
    print(f"{len(todo)} to submit ({len(skip)} already graded or pending)")
    if not todo:
        return None
    reqs, items = [], {}
    for n, (item_id, qid, answer) in enumerate(todo):
        q = questions[qid]
        cid = f"i{n:05d}"  # custom ids allow only letters, digits, _ and -
        items[cid] = {"item_id": item_id, "question_id": qid, "core_id": q["core_id"]}
        reqs.append({"custom_id": cid, "params": {
            "model": cfg["model_id"], "max_tokens": cfg.get("max_tokens", 4000), "system": J.JUDGE_SYSTEM,
            "messages": [{"role": "user", "content": J.build_prompt(keys[q["core_id"]], q["text"], answer, qid)}]}})
    batch = _client().messages.batches.create(requests=reqs)
    BATCHES.mkdir(parents=True, exist_ok=True)
    (BATCHES / f"{batch.id}.json").write_text(json.dumps({
        "batch_id": batch.id, "submitted": dt.datetime.now().isoformat(timespec="seconds"), "model_id": cfg["model_id"],
        "judge_version": J.JUDGE_VERSION, "collected": False, "items": items}, indent=1))
    print(f"submitted {batch.id} with {len(reqs)} requests")
    return batch.id


def collect() -> int:
    """Write every finished, uncollected batch into the grades file. Returns the number still processing."""
    client, waiting = _client(), 0
    prompt_sha = hashlib.sha256(J.JUDGE_PROMPT.encode()).hexdigest()[:16]
    for f in sorted(BATCHES.glob("*.json")) if BATCHES.exists() else []:
        b = json.loads(f.read_text())
        if b.get("collected"):
            continue
        status = client.messages.batches.retrieve(b["batch_id"])
        if status.processing_status != "ended":
            print(f"{b['batch_id']}: {status.processing_status} {status.request_counts}")
            waiting += 1
            continue
        ok = bad = 0
        GRADES.parent.mkdir(parents=True, exist_ok=True)
        with open(GRADES, "a", encoding="utf-8") as out:
            for res in client.messages.batches.results(b["batch_id"]):
                it = b["items"][res.custom_id]
                row = {**it, "judge_label": LABEL, "judge_model_id": b["model_id"], "judge_version": b["judge_version"],
                       "prompt_sha256": prompt_sha, "graded_date": dt.date.today().isoformat(), "batch_id": b["batch_id"]}
                if res.result.type == "succeeded":
                    msg = res.result.message
                    text = "".join(x.text for x in msg.content if getattr(x, "type", "") == "text")
                    try:
                        row.update(J.parse(text), raw=text, error=None)
                        ok += 1
                    except Exception as e:
                        row.update(raw=text, error=f"parse: {type(e).__name__}: {e}"[:300])
                        bad += 1
                    row.update(judge_reported=msg.model, input_tokens=msg.usage.input_tokens, output_tokens=msg.usage.output_tokens)
                else:
                    row["error"] = f"batch result {res.result.type}"
                    bad += 1
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
        b["collected"] = dt.datetime.now().isoformat(timespec="seconds")
        f.write_text(json.dumps(b, indent=1))
        print(f"{b['batch_id']}: collected {ok}, failed {bad}")
    return waiting


def main(argv=None) -> int:
    from harness.run import load_env
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["submit", "collect"])
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--planted", action="store_true")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--only", help="JSON list of item ids; submit only these (for regrading after key edits)")
    args = ap.parse_args(argv)
    load_env()
    if args.cmd == "submit":
        only = set(json.loads(Path(args.only).read_text())) if args.only else None
        submit([Path(d) for d in args.runs], args.planted, args.limit, only)
        return 0
    return 1 if collect() else 0


if __name__ == "__main__":
    raise SystemExit(main())
