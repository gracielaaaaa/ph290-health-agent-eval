# Staff time saved: SIMULATED ESTIMATE (not measured in a real deployment)

Inputs measured on 2026-11-24 by the project owner (who had already reviewed the answer keys, so from-scratch times are likely faster than real staff and savings are likely understated).

- Answer from scratch, 10 English questions: mean 8.9 min (range 7 to 12).
- Review an agent draft (Claude Sonnet 5.5, retrieval off, 10 other questions): mean 3.1 min (range 2 to 5).
- Decisions on those 10 drafts: 7 approve, 3 edit (mean 4.3 min to fix), 0 reject.

| Scenario | Drafts | Approve / edit / reject | Minutes per question with agent | Minutes saved per 100 questions |
|---|---|---|---|---|
| Best configuration (Claude, retrieval off), timed review | 10 | 70% / 30% / 0% | 4.4 of 8.9 | 450 (95% bootstrap 273 to 623) |
| Mixed models and modes (owner calibration calls, 30 English answers) | 30 | 33% / 60% / 7% | 6.96 of 8.9 | 194 |

Rejected drafts are counted as written from scratch at the baseline time. Small samples (10 timed questions); treat as an order-of-magnitude estimate, not a measurement from a health department.
