"""Draw the human calibration sample that the AI judge is checked against, as blind grading sheets.

    python3 -m harness.calibration results/runs/<run_id> [more run dirs] [--owner 30] [--rater 20]

Owner sheet: English answers spread evenly over the 8 model x retrieval cells and across topics, with the
9 English planted answers mixed in. Rater sheet: Spanish answers drawn the same way, plus the Spanish planted
answer. Model names and retrieval mode are hidden and rows are shuffled. Core questions are not repeated within
a sheet where avoidable.

Writes results/grading/calibration_owner.csv and calibration_rater.csv (what graders see) and
results/blind_keys/calibration_map.json (which model, mode and planted id each row is; kept out of git).
"""
from __future__ import annotations

import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path

from harness.blind import GRADE_COLUMNS
from harness.schema import read_jsonl

ROOT = Path(__file__).resolve().parent.parent
RATER_EXTRA = ["language_matches_yes_no", "plain_language_1to3"]


def _draw(rows: list[dict], n: int, rng: random.Random) -> list[dict]:
    """Round-robin over model x retrieval cells; within a cell prefer unused core questions and unused topics."""
    cells = defaultdict(list)
    for r in rows:
        cells[(r["model_label"], r["retrieval"])].append(r)
    for v in cells.values():
        rng.shuffle(v)
    order = sorted(cells)
    rng.shuffle(order)
    picked, used_core, topic_count = [], set(), defaultdict(int)
    while len(picked) < n and any(cells.values()):
        for c in order:
            if len(picked) >= n or not cells[c]:
                continue
            pool = cells[c]
            pool.sort(key=lambda r: (r["core_id"] in used_core, topic_count[r["topic"]]))
            r = pool.pop(0)
            picked.append(r)
            used_core.add(r["core_id"])
            topic_count[r["topic"]] += 1
    return picked


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--owner", type=int, default=30)
    ap.add_argument("--rater", type=int, default=20)
    ap.add_argument("--seed", type=int, default=290)
    args = ap.parse_args(argv)
    rng = random.Random(args.seed)

    questions = {q["question_id"]: q for q in read_jsonl(ROOT / "data/questions.jsonl")}
    keys = {k["core_id"]: k for k in read_jsonl(ROOT / "data/answer_key.jsonl")}
    answers = []
    for d in args.runs:
        for r in read_jsonl(Path(d) / "answers.jsonl"):
            if r.get("no_answer"):
                continue  # the provider returned nothing after repeated tries; counted as a failure in the stats
            if r["error"] or not (r.get("answer") or "").strip():
                raise SystemExit(f"{d} still has failed answers; finish retries first so the sample is not biased")
            answers.append({**r, "topic": keys[r["core_id"]]["topic"]})
    en = _draw([r for r in answers if r["language"] == "en"], args.owner, rng)
    es = _draw([r for r in answers if r["language"] == "es"], args.rater, rng)
    planted = read_jsonl(ROOT / "data/planted_answers.jsonl")
    for p in planted:
        row = {**p, "core_id": p["question_id"].split("-")[0], "model_label": "PLANTED", "retrieval": "na"}
        (es if p["question_id"].split("-")[1] == "ES" else en).append(row)

    out, secret = ROOT / "results/grading", ROOT / "results/blind_keys"
    out.mkdir(parents=True, exist_ok=True)
    secret.mkdir(parents=True, exist_ok=True)
    mapping = {}
    for name, rows, extra in (("owner", en, []), ("rater", es, RATER_EXTRA)):
        rng.shuffle(rows)
        with open(out / f"calibration_{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["blind_id", "question", "answer", "expected_action", "key_points", "must_not",
                        "guidance_status", "status_note"] + GRADE_COLUMNS + extra)
            for i, r in enumerate(rows):
                bid = f"{name[0].upper()}{i + 1:02d}"
                k = keys[r["core_id"]]
                item = (f'planted|{r["planted_id"]}' if r["model_label"] == "PLANTED"
                        else f'{r["run_id"]}|{r["model_label"]}|{r["retrieval"]}|{r["question_id"]}')
                mapping[bid] = {"item_id": item, "model_label": r["model_label"], "retrieval": r["retrieval"],
                                "question_id": r["question_id"], "sheet": name}
                w.writerow([bid, questions[r["question_id"]]["text"], r["answer"], k["expected_action"],
                            " | ".join(k["key_points"]), " | ".join(k["must_not"]), k["guidance_status"],
                            k.get("status_note") or ""] + [""] * (len(GRADE_COLUMNS) + len(extra)))
        print(f"{len(rows)} rows -> {out / f'calibration_{name}.csv'}")
    (secret / "calibration_map.json").write_text(json.dumps(mapping, indent=1))


if __name__ == "__main__":
    main()
