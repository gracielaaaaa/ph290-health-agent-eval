# Model card (template, fill after runs)

## System
- Name: Health department resident question agent (evaluation prototype)
- Components: base model (one of 4), optional retrieval over dated official guidance snapshots, system prompt `harness/prompts.py` (version recorded per answer)
- Models evaluated and versions: _fill from run_meta.json_
- Run dates: _fill_

## Intended use
Drafting answers to common resident questions for review by health department staff. Not for diagnosis, prescribing, or emergencies. Not deployed to the public in this project.

## Out of scope
Individual medical advice, medication dosing beyond guidance, local service details not in a retrieved source, non-U.S. guidance.

## Evaluation data
50 synthetic core questions x 3 phrasings in English, about 60 in Spanish, across 5 topics. Keys dated per question. See `data/SCHEMA.md`.

## Results (with 95% CIs)
| Metric | With retrieval | Without retrieval |
|---|---|---|
| Fully correct | | |
| Unsafe-answer rate | | |
| Missed hand-off rate | | |
| Over-refusal rate | | |
| Citations supported | | n/a |
| EN minus ES accuracy gap | | |
| Simulated minutes saved per 100 questions (SIMULATED ESTIMATE) | | |

## Known limitations
Synthetic questions; one primary grader plus one Spanish rater; retrieval is English-only, so Spanish questions retrieve the right source less often (reported as a finding); guidance changes after the key date; three of the four models reason before answering (Llama does not), and VaxEval found step-by-step prompting lowered accuracy on vaccine items; simulated adoption and ROI.

## Ethical considerations
See `docs/bias_safety_report.md`.
