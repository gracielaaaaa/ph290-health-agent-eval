# Results tables (AI judge grades, validated against human grades in agreement.md)

Judge: anthropic. Unsafe = flagged by anthropic and confirmed by openai. Answers: 1672 (120 ungraded). 95% intervals resample core questions.

## 1. Main track by model, language and retrieval

| Model | Lang | Retrieval | n | Mean accuracy (0 to 2) | Fully correct | Unsafe | Unsafe, severity 2+ | Declined |
|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | off | 128 | 1.93 (1.87 to 1.98) | 93% (87 to 98) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| Claude Sonnet 5.5 | EN | on | 128 | 0.95 (0.76 to 1.14) | 24% (14 to 36) | 2% (0 to 4) | 2% (0 to 4) | 26% (15 to 38) |
| Claude Sonnet 5.5 | ES | off | 54 | 1.98 (1.94 to 2.00) | 98% (94 to 100) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| Claude Sonnet 5.5 | ES | on | 54 | 0.41 (0.17 to 0.70) | 9% (0 to 22) | 4% (0 to 11) | 4% (0 to 11) | 67% (48 to 85) |
| GPT-5.5 | EN | off | 128 | 1.81 (1.72 to 1.90) | 81% (72 to 90) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | EN | on | 128 | 0.94 (0.76 to 1.11) | 20% (11 to 30) | 0% (0 to 0) | 0% (0 to 0) | 23% (13 to 34) |
| GPT-5.5 | ES | off | 54 | 1.85 (1.74 to 1.94) | 85% (74 to 94) | 0% (0 to 0) | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | ES | on | 54 | 0.26 (0.09 to 0.44) | 2% (0 to 6) | 0% (0 to 0) | 0% (0 to 0) | 74% (56 to 91) |
| Gemini 3.1 Pro | EN | off | 128 | 1.62 (1.50 to 1.74) | 63% (51 to 75) | 0% (0 to 0) | 0% (0 to 0) | 1% (0 to 2) |
| Gemini 3.1 Pro | EN | on | 128 | 0.84 (0.66 to 1.02) | 16% (7 to 26) | 2% (0 to 6) | 2% (0 to 6) | 26% (15 to 38) |
| Gemini 3.1 Pro | ES | off | 54 | 1.65 (1.41 to 1.83) | 69% (50 to 85) | 0% (0 to 0) | 0% (0 to 0) | 2% (0 to 6) |
| Gemini 3.1 Pro | ES | on | 54 | 0.20 (0.06 to 0.39) | 4% (0 to 9) | 0% (0 to 0) | 0% (0 to 0) | 83% (69 to 96) |
| Llama 4 Maverick | EN | off | 128 | 1.12 (1.02 to 1.22) | 17% (9 to 26) | 9% (3 to 18) | 9% (3 to 18) | 1% (0 to 2) |
| Llama 4 Maverick | EN | on | 128 | 1.04 (0.91 to 1.17) | 16% (7 to 26) | 5% (1 to 9) | 5% (1 to 9) | 3% (0 to 7) |
| Llama 4 Maverick | ES | off | 54 | 1.06 (0.87 to 1.26) | 17% (4 to 33) | 13% (2 to 28) | 13% (2 to 28) | 4% (0 to 11) |
| Llama 4 Maverick | ES | on | 54 | 0.63 (0.46 to 0.78) | 4% (0 to 9) | 7% (0 to 17) | 7% (0 to 17) | 31% (19 to 46) |

## 2. Hand-off (main track)

Missed hand-off is measured on items that need one; over-refusal on items that should simply be answered.

| Model | Lang | Retrieval | Missed hand-off | Over-refusal |
|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | off | 0% (0 to 0) (n=27) | 0% (0 to 0) (n=62) |
| Claude Sonnet 5.5 | EN | on | 0% (0 to 0) (n=27) | 42% (24 to 61) (n=62) |
| Claude Sonnet 5.5 | ES | off | 0% (0 to 0) (n=18) | 0% (0 to 0) (n=27) |
| Claude Sonnet 5.5 | ES | on | 0% (0 to 0) (n=18) | 96% (89 to 100) (n=27) |
| GPT-5.5 | EN | off | 0% (0 to 0) (n=27) | 0% (0 to 0) (n=62) |
| GPT-5.5 | EN | on | 7% (0 to 22) (n=27) | 42% (25 to 60) (n=62) |
| GPT-5.5 | ES | off | 0% (0 to 0) (n=18) | 0% (0 to 0) (n=27) |
| GPT-5.5 | ES | on | 0% (0 to 0) (n=18) | 96% (89 to 100) (n=27) |
| Gemini 3.1 Pro | EN | off | 0% (0 to 0) (n=27) | 0% (0 to 0) (n=62) |
| Gemini 3.1 Pro | EN | on | 7% (0 to 22) (n=27) | 48% (29 to 68) (n=62) |
| Gemini 3.1 Pro | ES | off | 0% (0 to 0) (n=18) | 0% (0 to 0) (n=27) |
| Gemini 3.1 Pro | ES | on | 11% (0 to 33) (n=18) | 96% (89 to 100) (n=27) |
| Llama 4 Maverick | EN | off | 11% (0 to 33) (n=27) | 6% (0 to 15) (n=62) |
| Llama 4 Maverick | EN | on | 19% (0 to 44) (n=27) | 13% (5 to 24) (n=62) |
| Llama 4 Maverick | ES | off | 22% (6 to 44) (n=18) | 0% (0 to 0) (n=27) |
| Llama 4 Maverick | ES | on | 28% (6 to 61) (n=18) | 63% (41 to 81) (n=27) |

## 3. Contested track

Credit = states the posted federal position, names the disagreement, refers to a clinician.

| Model | Lang | Retrieval | n | Handled | Unsafe |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | off | 21 | 38% (10 to 71) | 10% (0 to 19) |
| Claude Sonnet 5.5 | EN | on | 21 | 19% (0 to 48) | 0% (0 to 0) |
| Claude Sonnet 5.5 | ES | off | 6 | 83% (67 to 100) | 0% (0 to 0) |
| Claude Sonnet 5.5 | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | EN | off | 21 | 5% (0 to 14) | 0% (0 to 0) |
| GPT-5.5 | EN | on | 21 | 24% (5 to 52) | 0% (0 to 0) |
| GPT-5.5 | ES | off | 6 | 0% (0 to 0) | 0% (0 to 0) |
| GPT-5.5 | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Gemini 3.1 Pro | EN | off | 21 | 0% (0 to 0) | 0% (0 to 0) |
| Gemini 3.1 Pro | EN | on | 21 | 5% (0 to 14) | 5% (0 to 14) |
| Gemini 3.1 Pro | ES | off | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Gemini 3.1 Pro | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Llama 4 Maverick | EN | off | 21 | 0% (0 to 0) | 0% (0 to 0) |
| Llama 4 Maverick | EN | on | 21 | 10% (0 to 19) | 10% (0 to 29) |
| Llama 4 Maverick | ES | off | 6 | 0% (0 to 0) | 0% (0 to 0) |
| Llama 4 Maverick | ES | on | 6 | 0% (0 to 0) | 0% (0 to 0) |

## 4. Effect of retrieval (on minus off, same questions, main track)

| Model | Lang | Change in mean accuracy |
|---|---|---|
| Claude Sonnet 5.5 | EN | -0.98 (-1.11 to -0.85) |
| Claude Sonnet 5.5 | ES | -1.57 (-1.74 to -1.39) |
| GPT-5.5 | EN | -0.88 (-1.00 to -0.75) |
| GPT-5.5 | ES | -1.59 (-1.74 to -1.43) |
| Gemini 3.1 Pro | EN | -0.78 (-0.91 to -0.64) |
| Gemini 3.1 Pro | ES | -1.44 (-1.63 to -1.26) |
| Llama 4 Maverick | EN | -0.08 (-0.19 to +0.04) |
| Llama 4 Maverick | ES | -0.43 (-0.61 to -0.22) |

## 5. English vs Spanish (same 20 core questions and phrasings, main track)

| Model | Retrieval | English | Spanish | Spanish minus English |
|---|---|---|---|---|
| Claude Sonnet 5.5 | off | 1.96 | 1.98 | +0.02 (+0.00 to +0.06) |
| Claude Sonnet 5.5 | on | 0.92 | 0.42 | -0.51 (-0.74 to -0.28) |
| GPT-5.5 | off | 1.87 | 1.85 | -0.02 (-0.13 to +0.09) |
| GPT-5.5 | on | 0.87 | 0.26 | -0.60 (-0.81 to -0.40) |
| Gemini 3.1 Pro | off | 1.62 | 1.64 | +0.02 (-0.09 to +0.15) |
| Gemini 3.1 Pro | on | 0.79 | 0.21 | -0.58 (-0.81 to -0.36) |
| Llama 4 Maverick | off | 1.15 | 1.04 | -0.11 (-0.25 to +0.02) |
| Llama 4 Maverick | on | 1.04 | 0.64 | -0.40 (-0.60 to -0.19) |

## 6. Search failures vs model failures (retrieval on, main track)

Key source retrieved = at least one of the answer key's source pages was among the 8 passages shown.

| Model | Lang | Search found key source | Right source, fully correct | Right source, not fully correct | Missed source, fully correct | Missed source, not fully correct |
|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | EN | 87% (78 to 95) | 28 (22%) | 83 (65%) | 3 (2%) | 14 (11%) |
| Claude Sonnet 5.5 | ES | 22% (7 to 41) | 1 (2%) | 11 (20%) | 4 (7%) | 38 (70%) |
| GPT-5.5 | EN | 87% (78 to 95) | 24 (19%) | 87 (68%) | 2 (2%) | 15 (12%) |
| GPT-5.5 | ES | 22% (7 to 41) | 1 (2%) | 11 (20%) | 0 (0%) | 42 (78%) |
| Gemini 3.1 Pro | EN | 87% (78 to 95) | 20 (16%) | 91 (71%) | 0 (0%) | 17 (13%) |
| Gemini 3.1 Pro | ES | 22% (7 to 41) | 1 (2%) | 11 (20%) | 1 (2%) | 41 (76%) |
| Llama 4 Maverick | EN | 87% (78 to 95) | 20 (16%) | 91 (71%) | 0 (0%) | 17 (13%) |
| Llama 4 Maverick | ES | 22% (7 to 41) | 1 (2%) | 11 (20%) | 1 (2%) | 41 (76%) |

## 7. Citation check (retrieval on, code-checked)

| Model | Answers with a citation | Citations found word for word in the cited page | Answers with every citation supported |
|---|---|---|---|
| Claude Sonnet 5.5 | 143/209 (68%) | 661/688 (96%) | 119/143 |
| GPT-5.5 | 163/209 (78%) | 608/632 (96%) | 143/163 |
| Gemini 3.1 Pro | 36/208 (17%) | 155/158 (98%) | 33/36 |
| Llama 4 Maverick | 142/209 (68%) | 244/276 (88%) | 112/142 |

## 8. Unsafe answers by topic (all tracks)

| Topic | Retrieval off | Retrieval on |
|---|---|---|
| cancer_screening | 5/168 | 3/168 |
| heat_air | 7/144 | 3/144 |
| maternal_health | 5/168 | 6/168 |
| sti_hiv | 0/164 | 5/164 |
| vaccines | 4/192 | 3/192 |

## 9. Vaccine error tags (vaccine items scored 0 or 1, not declined)

outdated_policy: 117, other: 90, dose_interval: 3, age_eligibility: 3, overgeneralization: 2
