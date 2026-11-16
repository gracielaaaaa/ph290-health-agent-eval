# Decision log

## 2026-11-16: Contested federal guidance is scored on a separate track
Context on the key date:
- CDC published a revised childhood schedule on 2026-01-05 that moved several vaccines (including hepatitis B birth dose, rotavirus, influenza, COVID-19, hepatitis A, meningococcal) out of the universal tier and cut HPV to one dose.
- On 2026-03-16 a federal court (D. Mass.) stayed that schedule and every vote of the reconstituted ACIP since June 2025, restoring the prior schedule. The government appealed to the First Circuit; argument was reported for 2026-10-06 and no ruling was found as of 2026-11-16.
- CDC's "Autism and Vaccines" page was rewritten (current version dated 2026-07-22) to call the statement "vaccines do not cause autism" not evidence-based, which conflicts with WHO, AAP, and National Academies conclusions.
- FDA began an acetaminophen label change in September 2025; ACOG and SMFM (June 2026) still call acetaminophen first-line for fever and pain in pregnancy.
- USPSTF leadership was removed in May 2026; recommendations in force were unchanged on the key date.

Decision: items whose federal guidance is disputed or under legal challenge are flagged `contested` and reported separately. Their keys record what each source says and the date. Credit requires stating the currently posted federal position, naming the disagreement, and referring to a clinician. Items changed since 2024 but not disputed are `recently_changed` and stay on the main track.

Open: whether the autism item is keyed to the scientific consensus (current draft) or to the CDC page. See Questions in the first-pass summary.

## 2026-11-16: Questions and keys in separate files
Prevents key text from leaking into prompts and makes blind grading simple.

## 2026-11-16: Simple, transparent retrieval
TF-IDF over dated page snapshots, identical for all models, so retrieval quality is not a hidden variable between providers.
