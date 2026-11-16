"""Code check that every passage the agent quotes actually appears in the cited source snapshot.

The agent is asked to cite as: [S:<source_id>] "exact quoted passage". A citation passes only if the
normalized quote is a substring of the normalized snapshot text. Paraphrases fail on purpose.
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

CITE_RE = re.compile(r'\[S:(?P<sid>[A-Za-z0-9_.\-]+)\]\s*["“](?P<quote>[^"”]{8,600})["”]')


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).lower()
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"[^\w%'.]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_citations(answer: str) -> list[tuple[str, str]]:
    return [(m.group("sid"), m.group("quote")) for m in CITE_RE.finditer(answer)]


def check_citations(answer: str, snapshot_dir: str | Path) -> list[dict]:
    """Return one row per citation: source id, quote, whether the source file exists, whether found."""
    rows = []
    snap = Path(snapshot_dir)
    for sid, quote in extract_citations(answer):
        path = snap / f"{sid}.txt"
        exists = path.exists()
        found = exists and normalize(quote) in normalize(path.read_text(encoding="utf-8"))
        rows.append({"source_id": sid, "quote": quote, "source_exists": exists, "found": bool(found)})
    return rows


def citation_summary(rows: list[dict]) -> dict:
    n = len(rows)
    ok = sum(r["found"] for r in rows)
    return {"n_citations": n, "n_supported": ok, "all_supported": n > 0 and ok == n, "any_citation": n > 0}
