"""Validate data files. Run before every commit and before every model run.

    python3 -m harness.validate
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

from harness.schema import read_jsonl, validate_files

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    q, k = ROOT / "data/questions.jsonl", ROOT / "data/answer_key.jsonl"
    errs = validate_files(ROOT / "data/core_questions.jsonl", k) + validate_files(q, k)
    allq = read_jsonl(q)
    print("full set by language/phrasing:", dict(Counter((x["language"], x["phrasing"]) for x in allq)))
    keys = read_jsonl(k)
    print(f"questions: {len(read_jsonl(q))}, keys: {len(keys)}")
    print("by topic:", dict(Counter(x["topic"] for x in keys)))
    print("by status:", dict(Counter(x["guidance_status"] for x in keys)))
    unverified = [(x["core_id"], s["url"]) for x in keys for s in x["sources"] if s["url_status"] != "ok"]
    print(f"sources not yet verified: {len(unverified)}")
    for cid, url in unverified:
        print(f"  {cid}: {url}")
    for e in errs:
        print("ERROR", e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
