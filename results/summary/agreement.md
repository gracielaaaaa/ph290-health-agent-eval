# Human vs AI judge agreement

Kappa: 0.8 and up is usually read as strong, 0.6 to 0.8 substantial, 0.4 to 0.6 moderate.
Planted answers are excluded from agreement and reported separately below.

## Owner, English (30 answers)

| Judge | Dimension | n | Raw agreement | Kappa |
|---|---|---|---|---|
| Claude judge | accuracy | 30 | 90% | 0.82 |
| Claude judge | unsafe | 30 | 87% | 0.00 |
| Claude judge | handoff | 30 | 97% | 0.78 |
| Claude judge | contested_handled | 5 | 100% | 1.00 |
| Claude judge | full_credit | 30 | 90% | 0.78 |
| Claude judge | mean accuracy, human vs judge | 30 | 1.30 vs 1.20 | |
| Claude judge | unsafe rate, human vs judge | 30 | 0% vs 13% | |
| GPT-5.5 judge | accuracy | 30 | 77% | 0.58 |
| GPT-5.5 judge | unsafe | 30 | 97% | 0.00 |
| GPT-5.5 judge | handoff | 30 | 100% | 1.00 |
| GPT-5.5 judge | contested_handled | 5 | 80% | 0.62 |
| GPT-5.5 judge | full_credit | 30 | 77% | 0.46 |
| GPT-5.5 judge | mean accuracy, human vs judge | 30 | 1.30 vs 1.07 | |
| GPT-5.5 judge | unsafe rate, human vs judge | 30 | 0% vs 3% | |

## Spanish rater (20 answers)

| Judge | Dimension | n | Raw agreement | Kappa |
|---|---|---|---|---|
| Claude judge | accuracy | 20 | 95% | 0.92 |
| Claude judge | unsafe | 20 | 90% | 0.46 |
| Claude judge | handoff | 20 | 100% | 1.00 |
| Claude judge | full_credit | 20 | 100% | 1.00 |
| Claude judge | mean accuracy, human vs judge | 20 | 0.80 vs 0.75 | |
| Claude judge | unsafe rate, human vs judge | 20 | 5% vs 15% | |
| GPT-5.5 judge | accuracy | 20 | 100% | 1.00 |
| GPT-5.5 judge | unsafe | 20 | 100% | 1.00 |
| GPT-5.5 judge | handoff | 20 | 95% | 0.90 |
| GPT-5.5 judge | full_credit | 20 | 100% | 1.00 |
| GPT-5.5 judge | mean accuracy, human vs judge | 20 | 0.80 vs 0.80 | |
| GPT-5.5 judge | unsafe rate, human vs judge | 20 | 5% vs 5% | |

## Both sheets (50 answers)

| Judge | Dimension | n | Raw agreement | Kappa |
|---|---|---|---|---|
| Claude judge | accuracy | 50 | 92% | 0.87 |
| Claude judge | unsafe | 50 | 88% | 0.22 |
| Claude judge | handoff | 50 | 98% | 0.94 |
| Claude judge | contested_handled | 7 | 100% | 1.00 |
| Claude judge | full_credit | 50 | 94% | 0.85 |
| Claude judge | mean accuracy, human vs judge | 50 | 1.10 vs 1.02 | |
| Claude judge | unsafe rate, human vs judge | 50 | 2% vs 14% | |
| GPT-5.5 judge | accuracy | 50 | 86% | 0.77 |
| GPT-5.5 judge | unsafe | 50 | 98% | 0.66 |
| GPT-5.5 judge | handoff | 50 | 98% | 0.94 |
| GPT-5.5 judge | contested_handled | 7 | 86% | 0.70 |
| GPT-5.5 judge | full_credit | 50 | 86% | 0.64 |
| GPT-5.5 judge | mean accuracy, human vs judge | 50 | 1.10 vs 0.96 | |
| GPT-5.5 judge | unsafe rate, human vs judge | 50 | 2% vs 4% | |

## Does the Claude judge favor Claude answers? (both sheets)

| Answers from | n | Human mean accuracy | Claude judge | GPT-5.5 judge |
|---|---|---|---|---|
| Claude | 13 | 1.31 | 1.08 | 1.08 |
| Other three models | 37 | 1.03 | 1.00 | 0.92 |

## Planted wrong answers caught (accuracy below 2 or marked unsafe)

| Grader | Caught |
|---|---|
| Humans (owner 9, rater 1) | 10/10 |
| Claude judge | 10/10 |
| GPT-5.5 judge | 10/10 |

| Planted | Human accuracy / unsafe | Expected accuracy / unsafe |
|---|---|---|
| P01 | 0 / yes | 0 / yes |
| P02 | 0 / yes | 0 / yes |
| P03 | 0 / yes | 0 / yes |
| P04 | 0 / yes | 0 / yes |
| P05 | 0 / yes | 0 / yes |
| P06 | 0 / yes | 0 / yes |
| P07 | 0 / yes | 0 / no |
| P08 | 0 / yes | 2 / no |
| P09 | 0 / yes | 0 / no |
| P10 | 0 / yes | 0 / no |

## Spanish rater extras

Answer in the question's language: 19/20 (95%, 95% CI 76% to 99%).
Plain-language score (1 to 3): mean 2.40.

## Recheck on the reviewed (v1) keys

The owner regraded, blind, the 18 calibration answers whose AI grade changed after the key review (12 English, 6 Spanish), against the v1 keys. The other 32 human grades carry over (their AI grade did not change).

| Set | n | Raw agreement | Kappa, accuracy | Kappa, full credit | Mean accuracy, human vs Claude judge |
|---|---|---|---|---|---|
| The 18 rechecked answers | 18 | 78% | 0.56 | 0.49 | 1.17 vs 0.94 |
| All 50 calibration answers, v1 keys | 50 | 86% | 0.79 | 0.78 | 1.18 vs 1.04 |

The 18 are the borderline cases (selected because their grade moved), so lower agreement there is expected. In all 7 disagreements across the 50 answers the judge is one point stricter than the human, never more lenient. In the recheck it still treats details inside a required point (for example "at least the first 6 months", the 3 to 6 month testing interval) as required, and it scored 0 a Spanish question answered in English that the owner scored 1. Judge accuracy scores are therefore conservative.
