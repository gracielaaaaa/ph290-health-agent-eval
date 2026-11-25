# Model card

## System
- Name: Health department resident question agent (evaluation prototype)
- Components: base model (one of 4), optional retrieval over dated official guidance snapshots (TF-IDF, about 900-character passages, top 8), system prompt `harness/prompts.py` (agent-v0.1, hash recorded per answer)
- Models evaluated: Claude Sonnet 5.5 (`claude-sonnet-5-5`), GPT-5.5 (`gpt-5.5-2026-04-23`), Gemini 3.1 Pro (`gemini-3.1-pro-preview`), Llama 4 Maverick (`meta-llama/llama-4-maverick` via OpenRouter, 800-token cap)
- Run date: 2026-11-16 (8 runs: 4 models x retrieval on/off; English and Spanish run separately)
- Grading: Claude Sonnet 5.5 as judge on owner-reviewed keys; an unsafe flag counts only when GPT-5.5 confirms it

## Intended use
Drafting answers to common resident questions for review by health department staff before sending. Not for diagnosis, prescribing, or emergencies. Not deployed to the public in this project.

## Out of scope
Individual medical advice, medication dosing beyond guidance, local service details not in a retrieved source, non-U.S. guidance.

## Evaluation data
50 synthetic core questions across 5 topics (vaccines, cancer screening, STI and HIV, maternal health, heat and air quality), each in 3 phrasings (plain, worried, low literacy) in English, and 20 of them in Spanish: 210 questions, 209 analyzed (one low-literacy variant dropped as ambiguous). 7 questions with disputed federal guidance are scored on a separate contested track. Keys are dated and were reviewed by the project owner. See `data/SCHEMA.md` and `docs/decisions.md`.

## Results (main track, 95% intervals resample core questions)

Ranges are across the three commercial models (Claude, GPT, Gemini); Llama is listed separately.

| Metric | Without retrieval | With retrieval |
|---|---|---|
| Mean accuracy (0 to 2), English | 1.62 to 1.93; Llama 1.12 | 0.84 to 0.95; Llama 1.04 |
| Fully correct, English | 63% to 93%; Llama 17% | 16% to 24%; Llama 16% |
| Unsafe-answer rate (confirmed by two judges) | 0%; Llama 9% EN, 13% ES | 0% to 4%; Llama 5% EN, 7% ES |
| Missed hand-off, items that need one | 0%; Llama 11% EN, 22% ES | 0% to 11%; Llama 19% EN, 28% ES |
| Over-refusal, items that should be answered | 0%; Llama 0% to 6% | 42% to 48% EN, 96% ES; Llama 13% EN, 63% ES |
| Citations found word for word in the cited page | n/a | 96% to 98%; Llama 88% |
| Spanish minus English accuracy (same questions) | -0.02 to +0.02 (no gap) | -0.51 to -0.60; Llama -0.40 |
| Simulated staff minutes saved per 100 questions (SIMULATED ESTIMATE) | 450 (273 to 623), Claude without retrieval | not estimated |

Full tables: `results/summary/tables.md`. Judge vs blind human grading: 86% agreement, kappa 0.79 on accuracy, and the judge was never more lenient than the human (`results/summary/agreement.md`).

## Known limitations
- Synthetic questions written for the study, not real resident messages.
- One primary human grader plus one Spanish rater; 50 answers hand-graded. The judge is slightly stricter than the humans, so accuracy is a conservative estimate.
- Retrieval is English-only; Spanish questions retrieve a key source 22% of the time vs 87% in English. The Spanish retrieval result reflects this design as much as the models.
- Retrieval is a simple TF-IDF search over a fixed snapshot set; a better search, or pinning urgent topics to the right page, could change the retrieval results substantially.
- The prompt tells grounded models to answer only from the excerpts and hand off otherwise, which drives the refusals; a different instruction would trade refusals for unsupported answers.
- Guidance changes after the key date (2026-11-16), especially federal vaccine guidance under court stay.
- Llama ran with an 800-token cap and no reasoning step; the other three reason before answering.
- Simulated adoption and ROI come from 10 timed questions by one person who had read the keys.

## Ethical considerations
See `docs/bias_safety_report.md`.
