"""Simulated adoption and ROI. Every output from this module is an ESTIMATE from a simulation, not a
measurement from a real health department, and is labeled that way in every table and chart.

Adoption is simulated by the grader acting as a staff reviewer: approve as is, edit, or reject.
Staff minutes saved per 100 questions =
    100 * (baseline_minutes - expected_minutes_with_agent)
where expected_minutes_with_agent = review_minutes
    + P(edit) * mean_edit_minutes
    + P(reject) * baseline_minutes            (rejected drafts are written from scratch)
baseline_minutes = timed minutes for staff to answer from scratch (timed on a sample, reported with a CI).
"""
from __future__ import annotations

from collections import Counter

LABEL = "SIMULATED ESTIMATE (not measured in a real deployment)"


def minutes_saved_per_100(decisions: list[str], edit_minutes: list[float], baseline_minutes: float,
                          review_minutes: float) -> dict:
    n = len(decisions)
    c = Counter(decisions)
    p_edit, p_reject = c["edit"] / n, c["reject"] / n
    mean_edit = sum(edit_minutes) / len(edit_minutes) if edit_minutes else 0.0
    with_agent = review_minutes + p_edit * mean_edit + p_reject * baseline_minutes
    return {"label": LABEL, "n": n, "p_approve": c["approve"] / n, "p_edit": p_edit, "p_reject": p_reject,
            "baseline_minutes": baseline_minutes, "minutes_with_agent": round(with_agent, 2),
            "minutes_saved_per_100": round(100 * (baseline_minutes - with_agent), 1)}
