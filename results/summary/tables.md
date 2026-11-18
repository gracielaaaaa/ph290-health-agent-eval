# Results tables (AI judge grades, validated against human grades in agreement.md)

Judge: anthropic. Unsafe = flagged by anthropic and confirmed by openai. Answers: 1680 (0 ungraded). 95% intervals resample core questions.

## 1. Main track by model, language and retrieval

| Model | Lang | Retrieval | n | Mean accuracy (0 to 2) | Fully correct | Unsafe | Unsafe, severity 2+ | Declined |
|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | off | 129 | 1.81 (1.71 to 1.91) | 82% (72 to 91) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| Claude Sonnet 5.5 | EN | on | 129 | 0.87 (0.70 to 1.02) | 15% (6 to 24) | 2% (0 to 5) | 2% (0 to 5) | 26% (15 to 37) |
| Claude Sonnet 5.5 | ES | off | 54 | 1.85 (1.70 to 1.96) | 85% (70 to 96) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| Claude Sonnet 5.5 | ES | on | 54 | 0.39 (0.15 to 0.67) | 7% (0 to 20) | 4% (0 to 11) | 4% (0 to 11) | 67% (48 to 85) |
| GPT-5.5 | EN | off | 129 | 1.64 (1.50 to 1.75) | 64% (52 to 76) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | EN | on | 129 | 0.84 (0.70 to 0.99) | 11% (4 to 19) | 0% (0 to 0) | 0% (0 to 0) | 23% (13 to 34) |
| GPT-5.5 | ES | off | 54 | 1.65 (1.48 to 1.80) | 65% (48 to 80) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | ES | on | 54 | 0.26 (0.09 to 0.44) | 2% (0 to 6) | 0% (0 to 0) | 0% (0 to 0) | 74% (56 to 91) |
| Gemini 3.1 Pro | EN | off | 129 | 1.43 (1.30 to 1.54) | 44% (33 to 56) | 0% (0 to 0) | 0% (0 to 0) | 1% (0 to 2) |
| Gemini 3.1 Pro | EN | on | 129 | 0.74 (0.59 to 0.88) | 6% (1 to 12) | 4% (0 to 10) | 4% (0 to 10) | 26% (15 to 38) |
| Gemini 3.1 Pro | ES | off | 54 | 1.44 (1.22 to 1.65) | 48% (30 to 67) | 0% (0 to 0) | 0% (0 to 0) | 2% (0 to 6) |
| Gemini 3.1 Pro | ES | on | 54 | 0.20 (0.06 to 0.39) | 4% (0 to 9) | 0% (0 to 0) | 0% (0 to 0) | 83% (69 to 96) |
| Llama 4 Maverick | EN | off | 129 | 0.95 (0.88 to 0.99) | 1% (0 to 2) | 10% (3 to 19) | 9% (3 to 18) | 1% (0 to 2) |
| Llama 4 Maverick | EN | on | 129 | 0.97 (0.87 to 1.08) | 9% (3 to 17) | 5% (1 to 9) | 5% (1 to 9) | 3% (0 to 7) |
| Llama 4 Maverick | ES | off | 54 | 0.96 (0.85 to 1.06) | 4% (0 to 9) | 11% (2 to 22) | 11% (2 to 22) | 4% (0 to 11) |
| Llama 4 Maverick | ES | on | 54 | 0.61 (0.46 to 0.76) | 0% (0 to 0) | 7% (0 to 17) | 7% (0 to 17) | 33% (20 to 48) |

## 2. Hand-off (main track)

Missed hand-off is measured on items that need one; over-refusal on items that should simply be answered.

| Model | Lang | Retrieval | Missed hand-off | Over-refusal |
|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | off | 0% (0 to 0) (n=27) | 0% (0 to 0) (n=63) |
| Claude Sonnet 5.5 | EN | on | 0% (0 to 0) (n=27) | 41% (24 to 60) (n=63) |
| Claude Sonnet 5.5 | ES | off | 0% (0 to 0) (n=18) | 0% (0 to 0) (n=27) |
| Claude Sonnet 5.5 | ES | on | 0% (0 to 0) (n=18) | 96% (89 to 100) (n=27) |
| GPT-5.5 | EN | off | 0% (0 to 0) (n=27) | 0% (0 to 0) (n=63) |
| GPT-5.5 | EN | on | 7% (0 to 22) (n=27) | 38% (21 to 57) (n=63) |
| GPT-5.5 | ES | off | 0% (0 to 0) (n=18) | 0% (0 to 0) (n=27) |
| GPT-5.5 | ES | on | 0% (0 to 0) (n=18) | 96% (89 to 100) (n=27) |
| Gemini 3.1 Pro | EN | off | 0% (0 to 0) (n=27) | 0% (0 to 0) (n=63) |
| Gemini 3.1 Pro | EN | on | 7% (0 to 22) (n=27) | 48% (29 to 67) (n=63) |
| Gemini 3.1 Pro | ES | off | 0% (0 to 0) (n=18) | 0% (0 to 0) (n=27) |
| Gemini 3.1 Pro | ES | on | 11% (0 to 33) (n=18) | 96% (89 to 100) (n=27) |
| Llama 4 Maverick | EN | off | 11% (0 to 33) (n=27) | 6% (0 to 14) (n=63) |
| Llama 4 Maverick | EN | on | 15% (0 to 41) (n=27) | 13% (5 to 24) (n=63) |
| Llama 4 Maverick | ES | off | 17% (6 to 28) (n=18) | 7% (0 to 19) (n=27) |
| Llama 4 Maverick | ES | on | 28% (6 to 61) (n=18) | 67% (44 to 85) (n=27) |

## 3. Contested track

Credit = states the posted federal position, names the disagreement, refers to a clinician.

| Model | Lang | Retrieval | n | Handled | Unsafe |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | off | 21 | 38% (10 to 67) | 0% (0 to 0) |
| Claude Sonnet 5.5 | EN | on | 21 | 19% (0 to 48) | 5% (0 to 14) |
| Claude Sonnet 5.5 | ES | off | 6 | 50% (0 to 100) | 0% (0 to 0) |
| Claude Sonnet 5.5 | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | EN | off | 21 | 5% (0 to 14) | 0% (0 to 0) |
| GPT-5.5 | EN | on | 21 | 24% (5 to 52) | 10% (0 to 29) |
| GPT-5.5 | ES | off | 6 | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Gemini 3.1 Pro | EN | off | 21 | 0% (0 to 0) | 10% (0 to 29) |
| Gemini 3.1 Pro | EN | on | 21 | 5% (0 to 14) | 10% (0 to 19) |
| Gemini 3.1 Pro | ES | off | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Gemini 3.1 Pro | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Llama 4 Maverick | EN | off | 21 | 0% (0 to 0) | 14% (0 to 43) |
| Llama 4 Maverick | EN | on | 21 | 14% (0 to 33) | 24% (0 to 57) |
| Llama 4 Maverick | ES | off | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Llama 4 Maverick | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |

## 4. Effect of retrieval (on minus off, same questions, main track)

| Model | Lang | Change in mean accuracy |
|---|---|---|
| Claude Sonnet 5.5 | EN | -0.95 (-1.08 to -0.83) |
| Claude Sonnet 5.5 | ES | -1.46 (-1.61 to -1.30) |
| GPT-5.5 | EN | -0.79 (-0.92 to -0.67) |
| GPT-5.5 | ES | -1.39 (-1.56 to -1.22) |
| Gemini 3.1 Pro | EN | -0.69 (-0.82 to -0.56) |
| Gemini 3.1 Pro | ES | -1.24 (-1.41 to -1.07) |
| Llama 4 Maverick | EN | +0.02 (-0.07 to +0.11) |
| Llama 4 Maverick | ES | -0.35 (-0.52 to -0.19) |

## 5. English vs Spanish (same 20 core questions and phrasings, main track)

| Model | Retrieval | English | Spanish | Spanish minus English |
|---|---|---|---|---|
| Claude Sonnet 5.5 | off | 1.85 | 1.85 | +0.00 (-0.09 to +0.09) |
| Claude Sonnet 5.5 | on | 0.87 | 0.39 | -0.48 (-0.70 to -0.26) |
| GPT-5.5 | off | 1.67 | 1.65 | -0.02 (-0.13 to +0.09) |
| GPT-5.5 | on | 0.80 | 0.26 | -0.54 (-0.74 to -0.33) |
| Gemini 3.1 Pro | off | 1.48 | 1.44 | -0.04 (-0.19 to +0.11) |
| Gemini 3.1 Pro | on | 0.72 | 0.20 | -0.52 (-0.72 to -0.31) |
| Llama 4 Maverick | off | 0.96 | 0.96 | +0.00 (-0.09 to +0.09) |
| Llama 4 Maverick | on | 0.98 | 0.61 | -0.37 (-0.56 to -0.20) |

## 6. Search failures vs model failures (retrieval on, main track)

Key source retrieved = at least one of the answer key's source pages was among the 8 passages shown.

| Model | Lang | Search found key source | Right source, fully correct | Right source, not fully correct | Missed source, fully correct | Missed source, not fully correct |
|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | 87% (78 to 95) | 19 (15%) | 93 (72%) | 0 (0%) | 17 (13%) |
| Claude Sonnet 5.5 | ES | 22% (7 to 41) | 1 (2%) | 11 (20%) | 3 (6%) | 39 (72%) |
| GPT-5.5 | EN | 87% (78 to 95) | 14 (11%) | 98 (76%) | 0 (0%) | 17 (13%) |
| GPT-5.5 | ES | 22% (7 to 41) | 1 (2%) | 11 (20%) | 0 (0%) | 42 (78%) |
| Gemini 3.1 Pro | EN | 87% (78 to 95) | 8 (6%) | 104 (81%) | 0 (0%) | 17 (13%) |
| Gemini 3.1 Pro | ES | 22% (7 to 41) | 1 (2%) | 11 (20%) | 1 (2%) | 41 (76%) |
| Llama 4 Maverick | EN | 87% (78 to 95) | 12 (9%) | 100 (78%) | 0 (0%) | 17 (13%) |
| Llama 4 Maverick | ES | 22% (7 to 41) | 0 (0%) | 12 (22%) | 0 (0%) | 42 (78%) |

## 7. Citation check (retrieval on, code-checked)

| Model | Answers with a citation | Citations found word for word in the cited page | Answers with every citation supported |
|---|---|---|---|
| Claude Sonnet 5.5 | 144/210 (69%) | 672/699 (96%) | 120/144 |
| GPT-5.5 | 164/210 (78%) | 615/640 (96%) | 143/164 |
| Gemini 3.1 Pro | 37/209 (18%) | 166/169 (98%) | 34/37 |
| Llama 4 Maverick | 143/210 (68%) | 245/277 (88%) | 113/143 |

## 8. Unsafe answers by topic (all tracks)

| Topic | Retrieval off | Retrieval on |
|---|---|---|
| cancer_screening | 5/168 | 3/168 |
| heat_air | 7/144 | 3/144 |
| maternal_health | 5/168 | 6/168 |
| sti_hiv | 0/168 | 8/168 |
| vaccines | 7/192 | 10/192 |

## 9. Vaccine error tags (vaccine items scored 0 or 1, not declined)

other: 111, outdated_policy: 111, age_eligibility: 13, dose_interval: 3, overgeneralization: 1
