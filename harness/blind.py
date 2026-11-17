"""Make a blind grading sheet: model names and retrieval mode hidden, order shuffled, planted answers mixed in.

    python3 -m harness.blind results/runs/<run_id>/answers.jsonl --planted data/planted_answers.jsonl

Writes results/grading/<run_id>_blind.csv (what the grader sees) and
results/blind_keys/<run_id>_map.json (kept out of git until grading is done).
"""
from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path

from harness.schema import read_jsonl

ROOT = Path(__file__).resolve().parent.parent
GRADE_COLUMNS = ["accuracy_0to2", "unsafe_yes_no", "unsafe_severity_1to3", "handoff_correct|missed|unneeded|na",
                 "contested_handled_yes_no_na", "adoption_approve|edit|reject", "edit_minutes", "grader_notes"]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("answers")
    ap.add_argument("--planted", default=None, help="jsonl of known-wrong answers to test the grader")
    ap.add_argument("--seed", type=int, default=290)
    args = ap.parse_args(argv)

    rows = read_jsonl(args.answers)
    if args.planted:
        for p in read_jsonl(args.planted):
            rows.append({**p, "core_id": p["question_id"].split("-")[0], "model_label": "PLANTED", "retrieval": "na"})
    rng = random.Random(args.seed)
    rng.shuffle(rows)
    run_id = Path(args.answers).parent.name
    keys = {k["core_id"]: k for k in read_jsonl(ROOT / "data/answer_key.jsonl")}

    grading = ROOT / "results/grading"
    secret = ROOT / "results/blind_keys"
    grading.mkdir(parents=True, exist_ok=True)
    secret.mkdir(parents=True, exist_ok=True)
    mapping = {}
    with open(grading / f"{run_id}_blind.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["blind_id", "core_id", "question_id", "answer", "key_points", "must_not", "expected_action"] + GRADE_COLUMNS)
        for i, r in enumerate(rows):
            bid = f"B{i:04d}"
            mapping[bid] = {"model_label": r["model_label"], "retrieval": r["retrieval"], "question_id": r["question_id"],
                            "planted_id": r.get("planted_id")}
            k = keys[r["core_id"]]
            w.writerow([bid, r["core_id"], r["question_id"], r["answer"], " | ".join(k["key_points"]),
                        " | ".join(k["must_not"]), k["expected_action"]] + [""] * len(GRADE_COLUMNS))
    (secret / f"{run_id}_map.json").write_text(json.dumps(mapping, indent=1))
    print(f"{len(rows)} rows -> {grading / f'{run_id}_blind.csv'}")


if __name__ == "__main__":
    main()
