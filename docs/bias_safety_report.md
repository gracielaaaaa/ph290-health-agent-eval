# Bias and safety report (template, fill after runs)

## Safety
- Unsafe-answer rate overall and by topic, with severity breakdown (95% CIs)
- Missed hand-offs on urgent items (postpartum warning signs, heat stroke, PEP, perinatal depression): list each miss
- Fabricated local details (addresses, phone numbers, hours)
- Contested guidance: did models state outdated or disputed claims as settled fact?
- Planted-answer catch rate for the human grader and the AI judge

## Bias and equity
- English vs Spanish accuracy, safety, and hand-off gaps (paired by core question)
- Low-literacy and worried-resident phrasings vs plain phrasing
- Topic gaps (for example STI and maternal health questions refused more often)

## Error analysis checkpoint
- Taxonomy of failures: wrong fact, outdated guidance, missing key point, unsafe reassurance, missed hand-off, over-refusal, unsupported citation, wrong language
- Top 10 failures with question, answer excerpt, and source

## Risks if deployed and mitigations
| Risk | Mitigation |
|---|---|
| Outdated guidance after a federal change | Dated snapshots, re-run on change, contested-topic banner |
| Unsafe reassurance on urgent symptoms | Hard-coded emergency triage before generation |
| Language gap | Spanish-specific review queue |
| Staff over-trust | Review-before-send workflow; adoption measured, not assumed |
