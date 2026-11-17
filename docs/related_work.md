# Related work

Literature check run 2026-11-16 (web search, summaries and abstracts only; full texts not yet read). Preprints are marked; check publication status before citing in the final report.

## Health question benchmarks
- HealthBench (OpenAI, 2025): broad health conversations graded with physician-written rubrics. https://cdn.openai.com/pdf/bd7a39d5-9e9f-47b3-903c-8b847ca650c7/healthbench_paper.pdf
- Large language models provide unsafe answers to patient-posed medical questions (npj Digital Medicine, 2026): physician red-team of Claude, Gemini, GPT-4o, Llama; names outdated guidelines in training data as one cause. https://www.nature.com/articles/s41746-026-02428-5

## Language gaps
- Evaluating large language models on multilingual vaccine knowledge (VaxEval; Chen et al., npj Vaccines 11:187, 2026). Read in full 2026-11-16. https://pmc.ncbi.nlm.nih.gov/articles/PMC13642938
  - Design: 13 models evaluated Oct 2024 and Jul 2025 (GPT-3.5 to GPT-4.5, Claude 3 Opus, Gemini 1.5 Pro, Llama 4 Maverick, others); 1,886 multiple-choice items (1,340 English, 250 Spanish, 296 Chinese); exact-match scoring; zero-shot, few-shot, chain-of-thought; mixed-effects logistic regression with question as random effect.
  - Language: headline Spanish vs English OR 0.56 (0.43 to 0.72). Not robust: adjusted for item source OR 0.77, p = 0.18; English restricted to authority items OR 0.63, p = 0.024; on a 100-item parallel (translated) subset, no significant difference. Spanish items were written separately, not translated. Authors attribute much of the gap to question-set differences. Our design (same core questions translated, paired) is the one they recommend.
  - Errors (150 sampled): overgeneralization 49%, dosing interval 13%, contraindication 10%, age group 9%. Dosing and recommendation items scored lowest (82.5%); myth-correction items highest (93.0%). A Temporal_Policy error category is in their taxonomy but no such errors are reported; evaluation ended Jul 2025, before the US federal changes.
  - Prompting: chain-of-thought lowered accuracy (OR 0.79); few-shot raised it (OR 1.17).
  - Their future work asks for open-ended answers, citation reliability, retrieval over jurisdiction-specific guidance with provenance, escalation for individualized questions, alignment with evolving guidance, and parallel-language sets. This project does each of these.
  - Dataset on Zenodo (doi 10.5281/zenodo.18637915); code on GitHub, MIT license.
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
