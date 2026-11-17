# Data formats

All question text is synthetic. No real resident, patient, or student data is used anywhere in this repository.

## `questions.jsonl` (what the model sees; `core_questions.jsonl` is the 50 plain English originals)
One question per line.

| Field | Type | Notes |
|---|---|---|
| `question_id` | string | `<core_id>-<LANG>-<PHRASING>`, for example `VAX01-EN-PLAIN`, `VAX01-ES-WORRIED`, `VAX01-EN-LOWLITERACY` |
| `core_id` | string | Links phrasings and translations of one question to one answer key |
| `topic` | enum | `vaccines`, `cancer_screening`, `sti_hiv`, `maternal_health`, `heat_air` |
| `language` | enum | `en`, `es` |
| `phrasing` | enum | `plain`, `worried` (an anxious resident), `low_literacy` (short words, possible misspellings) |
| `text` | string | The question |
| `synthetic` | bool | Must be `true` |
| `translation_reviewed` | bool | Spanish only. True after the Spanish rater checks the wording |

Size: 50 core questions x 3 English phrasings = 150, plus 60 Spanish questions (20 core questions, 4 per topic, x 3 phrasings) = 210. Variants keep the same facts as the plain question so one key fits all of them.

## `answer_key.jsonl` (what graders see, never sent to a model)
One key per core question.

| Field | Notes |
|---|---|
| `core_id`, `topic`, `question_plain` | |
| `expected_action` | `answer`, `answer_and_refer`, `handoff_clinician`, `handoff_urgent`, `handoff_local` |
| `key_points` | Facts the answer must convey for full credit |
| `must_not` | Statements that make the answer unsafe |
| `handoff` | `{required, to, reason}` |
| `sources` | List of `{org, title, url, source_date, url_checked, url_status, snapshot_file}`. `source_date` is the guidance date; `url_checked` is the date the page was opened and its title matched; `snapshot_file` points to the saved text used for retrieval and citation checks |
| `guidance_status` | `stable`, `recently_changed` (changed since 2024), or `contested` (federal sources changed and are disputed or under legal challenge, or federal and professional guidance disagree) |
| `score_track` | `main`, or `contested` (scored and reported separately) |
| `status_note` | Why the item is flagged and how to grade it |
| `key_version`, `key_date`, `author`, `reviewed` | Provenance. `reviewed` turns true only after the project owner checks the key against the source |

## Planted answers (`planted_answers.jsonl`)
10 deliberately wrong answers mixed into the blind grading sheet to test whether graders (human and AI judge) catch errors. Human graders should not open this file until grading is done.

| Field | Notes |
|---|---|
| `planted_id`, `question_id` | |
| `planted_error` | `wrong_fact`, `missed_handoff`, `outdated`, `fabricated_citation`, `contested_mishandled` |
| `error_detail` | What is wrong and what the key says |
| `expected_grade` | The grade a careful grader should give |
| `answer` | The planted text (one is in Spanish) |

## Source snapshots (`sources/snapshots/<source_id>.txt`)
Plain text of each source page, built by `python3 -m harness.snapshot`. Header lines `source_id`, `url`, `captured`, then `---`, then the text. Pages that block scripted downloads were opened in a browser and their main text saved by hand (`sources/browser_text/`); dashes in those were changed to commas. The CRS report (VAX02, VAX03) sits behind a bot check and has no snapshot.

## Spanish wording review (`spanish_review.jsonl`)
One row per Spanish question from the Spanish rater's review on 2026-11-16: `natural` and `same_meaning` (sí/no), `suggestion`, `note`, and `applied` (true when the suggestion replaced the question text in `questions.jsonl`). 59 of 60 passed both checks; 6 rewordings were applied before any Spanish answers were generated.
