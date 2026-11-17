# Related work

Literature check run 2026-11-16 (web search, summaries and abstracts only; full texts not yet read). Preprints are marked; check publication status before citing in the final report.

## Health question benchmarks
- HealthBench (OpenAI, 2025): broad health conversations graded with physician-written rubrics. https://cdn.openai.com/pdf/bd7a39d5-9e9f-47b3-903c-8b847ca650c7/healthbench_paper.pdf
- Large language models provide unsafe answers to patient-posed medical questions (npj Digital Medicine, 2026): physician red-team of Claude, Gemini, GPT-4o, Llama; names outdated guidelines in training data as one cause. https://www.nature.com/articles/s41746-026-02428-5

## Language gaps
- Evaluating large language models on multilingual vaccine knowledge (npj Vaccines, 2026): 13 models, about 1,900 multiple-choice items; mean accuracy 86.0% English, 83.7% Spanish; odds ratio for a correct Spanish answer 0.56. https://pmc.ncbi.nlm.nih.gov/articles/PMC13642938
- Ensuring Accuracy and Equity in Vaccination Information From ChatGPT and CDC (JMIR Formative Research, 2024): one model, English and Spanish, small sample. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11561424/
- Differences in Safety Risks Across Languages in Health-Relevant Queries (JMIR Formative Research): jailbreak resistance by language, not everyday answer safety. https://pmc.ncbi.nlm.nih.gov/articles/PMC13211943/

## Retrieval over official guidance
- Healthier LLMs: Retrieval-Augmented Generation for Public Health Question Answering (preprint, 2026): extends PubHealthBench (about 7,900 questions from UK government guidance) with dense, sparse, and hybrid retrieval. Closest design to this project. https://arxiv.org/pdf/2607.06641

## Changing guidance
- Large Language Models Lack Temporal Awareness of Medical Knowledge (TempoMed-Bench, preprint, 2026): current vs outdated clinical guideline questions. https://arxiv.org/abs/2605.13045
- Large language models show systematic failures in incorporating evolving medical knowledge (ChronoEvo, preprint, 2026): 1,709 guideline revisions; models retain outdated content even when shown the revision. https://arxiv.org/abs/2610.30631
- Assessing and Mitigating Medical Knowledge Drift and Conflicts in LLMs (DriftMedQA, preprint, 2025): simulated outdated vs current recommendations. https://arxiv.org/abs/2505.07968
- None found that tests the 2025 to 2026 U.S. federal vaccine changes or federal vs professional-society disagreement.

## Triage and referral
- CARE-Bench: Benchmarking Patient-Facing LLM Triage (preprint, 2026): under- and over-triage as a safety problem; cites a ChatGPT Health study that under-triaged 51.6% of clear emergencies. https://arxiv.org/pdf/2608.03731
- Single-turn emergency psychiatric triage across 15 frontier AI chatbots (preprint, 2026): 112 vignettes, four urgency levels; all chatbots leaned toward over-triage, some emergencies under-triaged. https://arxiv.org/pdf/2604.25415
- Evaluating LLM workflows in clinical decision support for triage, referral, and diagnosis (npj Digital Medicine, 2025): 2,000 MIMIC-ED cases, clinician-facing. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12064692/
- Developing and evaluating a chatbot to support maternal health care (preprint, 2026): routes urgent queries to fixed templates. https://arxiv.org/pdf/2603.13168

## What this project adds
1. Real, dated 2025 to 2026 U.S. guidance changes, with federal vs professional disagreement scored on a separate track.
2. Hand-off scored across three destinations (urgent, clinician, local service) in a resident-facing setting, not clinical vignettes alone.
3. Resident-style phrasings (worried, low literacy) in English and Spanish, paired by core question.
4. Planted wrong answers to test both human and AI graders.
5. A deployment framing for a health department with English-only source materials, including the retrieval language gap.
