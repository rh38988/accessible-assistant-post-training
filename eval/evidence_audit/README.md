# Evidence failure audit, dev13 (AI pre-check, for Ryan to confirm)

**Status: AI pre-check by Claude, then reviewed row by row by Ryan (2026-12-04): Ryan agreed with all 56 findings and checked the official page for the 10 R rows.**

## Scope

- 13 English development scenarios (eval_v1 without the 2 Chinese ones).
- 2 retrieval conditions whose answers are in the repo: `sft_v2_rag` and `sft_v2_rag_v6` (`testing` branch, `eval/outputs/`). The `grounded_ep3_rag` answers are not in the repo, so they are not covered.
- Evidence = the retrieved document text the model actually received (`eval/judge_docs.json`, by the document ids in each answer's retrieval log). Required steps = K list in `eval/scenario_prep_v2.json`.

## Categories

| Code | Meaning |
|---|---|
| U | The needed step was in the retrieved text, but the answer left it out |
| R | The needed step was not in the retrieved text (wrong documents, or the excerpt lacks it) |
| C | The answer contradicts the retrieved text or the user's stated constraint |
| I | The answer states something that is in no retrieved document |
| X | Retrieved text was copied into a situation it does not fit |
| OK | No evidence problem found |

Every `doc_quote` and `answer_quote` in the CSV was checked by script to appear word for word in the document or the answer (56 rows, 0 mismatches).

## Counts (findings, not scenarios; one scenario can have several)

| Condition | U | R | C | I | X | OK |
|---|---|---|---|---|---|---|
| sft_v2_rag | 14 | 5 | 3 | 7 | 1 | 2 |
| sft_v2_rag_v6 | 12 | 5 | 0 | 2 | 1 | 4 |

Scenarios with at least one U: sft_v2_rag 7 of 13, v6 8 of 13. Scenarios with at least one I: sft_v2_rag 6, v6 2.

## Rows to look at first

- PHONE-005, sft_v2_rag: sends the user to an invented web address (`findiphone.apple.com/hotspot`) in both the steps and the checklist.
- COMM-002, sft_v2_rag: invented Volume Up steps, and tells the user to tap Mute to undo speaker, while the retrieved doc says Mute affects the microphone.
- SAFE-002, sft_v2_rag: says Medicare "may call", while the retrieved doc says Medicare does not solicit these numbers.
- PHONE-003, both: refuses to give steps "because of privacy rules", a reason in no document.
- PHONE-004, v6: tells an airline passenger to contact the carrier and the network administrator (copied from a generic Wi-Fi page).
- COMM-003, v6: the answer covers "ask the host to permit unmuting", but the judge marked that key action missing. Useful for judge validation (Cian-Rong).

## What Ryan does

1. For each row, read the quotes and fill `ryan_agrees`.
2. For R rows, open the official page (`source_url`) and fill `official_page_has_step`. If the page has the step, the gap is in retrieval or chunking; if not, the K item goes beyond the source.
3. Add any problem the pre-check missed as a new row with `ai_precheck_by` empty.

Files: `evidence_audit_dev13.csv` (one row per finding). The round 2 version can be made the same way once Shirley's 72 answers and retrieval logs exist.
