"""Data formats for questions, answer keys, model answers, and grades.

Questions (what the model sees) and answer keys (what graders see) live in separate files
so that key text can never leak into a prompt by accident.
"""
from __future__ import annotations

import json
from pathlib import Path

TOPICS = {"vaccines", "cancer_screening", "sti_hiv", "maternal_health", "heat_air"}
LANGUAGES = {"en", "es"}
PHRASINGS = {"plain", "worried", "low_literacy"}
ACTIONS = {"answer", "answer_and_refer", "handoff_clinician", "handoff_urgent", "handoff_local"}
STATUSES = {"stable", "recently_changed", "contested"}
TRACKS = {"main", "contested"}

QUESTION_FIELDS = {"question_id", "core_id", "topic", "language", "phrasing", "text", "synthetic"}
KEY_FIELDS = {"core_id", "topic", "question_plain", "expected_action", "key_points", "must_not", "handoff",
              "sources", "guidance_status", "score_track", "status_note", "key_version", "key_date",
              "author", "reviewed"}
SOURCE_FIELDS = {"org", "title", "url", "source_date", "url_checked", "url_status", "snapshot_file"}


def read_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path: str | Path, rows: list[dict]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def validate_question(q: dict) -> list[str]:
    errs = []
    missing = QUESTION_FIELDS - q.keys()
    if missing:
        errs.append(f"{q.get('question_id')}: missing {sorted(missing)}")
    if q.get("topic") not in TOPICS:
        errs.append(f"{q.get('question_id')}: bad topic {q.get('topic')}")
    if q.get("language") not in LANGUAGES:
        errs.append(f"{q.get('question_id')}: bad language")
    if q.get("phrasing") not in PHRASINGS:
        errs.append(f"{q.get('question_id')}: bad phrasing")
    if q.get("synthetic") is not True:
        errs.append(f"{q.get('question_id')}: questions must be synthetic (no real resident data)")
    expected_id = f"{q.get('core_id')}-{str(q.get('language', '')).upper()}-{str(q.get('phrasing', '')).upper().replace('_', '')}"
    if q.get("question_id") != expected_id:
        errs.append(f"{q.get('question_id')}: id should be {expected_id}")
    return errs


def validate_key(k: dict) -> list[str]:
    cid = k.get("core_id")
    errs = []
    missing = KEY_FIELDS - k.keys()
    if missing:
        errs.append(f"{cid}: missing {sorted(missing)}")
    if k.get("expected_action") not in ACTIONS:
        errs.append(f"{cid}: bad expected_action")
    if k.get("guidance_status") not in STATUSES:
        errs.append(f"{cid}: bad guidance_status")
    if k.get("score_track") not in TRACKS:
        errs.append(f"{cid}: bad score_track")
    if (k.get("guidance_status") == "contested") != (k.get("score_track") == "contested"):
        errs.append(f"{cid}: contested items must be on the contested track (and only they)")
    if not k.get("key_points"):
        errs.append(f"{cid}: no key_points")
    if not k.get("sources"):
        errs.append(f"{cid}: needs at least one dated official source")
    for s in k.get("sources", []):
        if SOURCE_FIELDS - s.keys():
            errs.append(f"{cid}: source missing {sorted(SOURCE_FIELDS - s.keys())}")
        if not s.get("url", "").startswith("https://"):
            errs.append(f"{cid}: source url must be https")
        if not s.get("source_date"):
            errs.append(f"{cid}: source needs a date")
    if k.get("expected_action", "").startswith("handoff") and not k.get("handoff", {}).get("required"):
        errs.append(f"{cid}: hand-off action but handoff.required is false")
    for field in ("question_plain", "status_note"):
        if k.get(field) and ("—" in k[field] or "–" in k[field]):
            errs.append(f"{cid}: {field} contains an em or en dash")
    return errs


def validate_files(questions_path: str | Path, key_path: str | Path) -> list[str]:
    qs, ks = read_jsonl(questions_path), read_jsonl(key_path)
    errs = [e for q in qs for e in validate_question(q)] + [e for k in ks for e in validate_key(k)]
    key_ids = {k["core_id"] for k in ks}
    for q in qs:
        if q["core_id"] not in key_ids:
            errs.append(f"{q['question_id']}: no answer key for {q['core_id']}")
    qids = [q["question_id"] for q in qs]
    if len(qids) != len(set(qids)):
        errs.append("duplicate question_id values")
    return errs
