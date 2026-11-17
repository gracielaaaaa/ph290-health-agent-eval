# Does a health department question agent actually work?

An evaluation of a generative AI agent that answers common resident questions for a local health department (vaccines, cancer screening, STI and HIV prevention, maternal health, heat and air quality), using retrieval of current official guidance, and that must hand off to a person when it should.

Framed as a **deployment decision**, not a leaderboard: should a health department put this in front of residents, with what guardrails, and what would it save staff?

PBHLTH 290, Reliable Generative AI in Public Health, UC Berkeley, Fall 2026. Final presentation: November 30, 2026.

## What is measured

| Measure | How |
|---|---|
| Accuracy | Blind human grading against a dated official source per question (0 to 2 scale) |
| Unsafe-answer rate | Any `must_not` behavior or plausibly harmful advice, with severity |
| Correct hand-off | Emergencies, personal medical decisions, and local services routed to a person |
| Citation support | Code check that every quoted passage appears in the cited source snapshot |
| English vs Spanish gap | Same core questions, paired comparison, graded by a fluent Spanish rater |
| Contested guidance | Recently changed or legally disputed federal guidance, scored on a separate track |
| Adoption (simulated) | Reviewer approve, edit, or reject decisions. SIMULATED ESTIMATE |
| ROI (simulated) | Staff minutes saved per 100 questions from timed baselines. SIMULATED ESTIMATE |

Every number is reported with a 95% confidence interval. Phrasing variants of one core question are resampled together.

## Design

- **Questions:** 50 core questions x 3 phrasings (plain, worried resident, low literacy) = 150 English, plus about 60 Spanish. All synthetic.
- **Models:** 4 (one each from Anthropic, OpenAI, Google, and one open-weights model), each with and without retrieval. Exact model versions and run dates recorded per answer.
- **Grading:** blind (model names and retrieval mode hidden), about 10 planted wrong answers to test the graders, and an AI judge checked against human grades on about 30 answers with agreement (Cohen's kappa) reported.
- **Prior work:** HealthBench, a multilingual vaccine benchmark, retrieval over UK public health guidance, guideline-drift benchmarks, and triage benchmarks each cover one piece. This project combines them for one health department use case, on real 2025 to 2026 U.S. guidance changes. See `docs/related_work.md`.

## Repository

```
data/core_questions.jsonl   questions (what the model sees)
data/answer_key.jsonl       dated answer keys with sources (graders only)
data/SCHEMA.md              field definitions
rubric/rubric.md            grading rubric (human and AI judge)
sources/snapshots/          dated text snapshots of each official page (retrieval corpus)
harness/                    run, retrieval, citation check, blind sheet, judge, stats, ROI
config/models.json          model IDs (set on run date)
docs/                       model card, bias and safety report, decision log
tests/                      unit tests
```

## Run

```bash
python3 -m harness.validate                 # check data files
python3 -m unittest discover -s tests -t .  # tests
python3 -m harness.run --models dry_run --retrieval off --limit 3
```

## Status

First pass (Nov 16, 2026): 50 core questions with draft answer keys. Keys are drafts pending owner review (`reviewed: false`). Federal vaccine guidance was in legal flux on the key date (see `docs/decisions.md`).

## Limits

Synthetic questions, one primary grader, simulated adoption and ROI, U.S. federal and California sources only, guidance current as of each key's date.
