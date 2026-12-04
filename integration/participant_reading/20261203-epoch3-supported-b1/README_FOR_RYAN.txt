Reading-feedback materials for Ryan

Please read TEAM_REVIEW.txt before sharing the participant sheet.
This is a reading-feedback exercise for one older adult, not a task-completion
test. Do not ask the participant to try the instructions or change their phone.

Participant files
- participant.html: printable large-text sheet with four selected questions and
  exact model replies, plus reading-feedback prompts.

Team evidence
- TEAM_REVIEW.txt: selection reasons, rejected attempts, and remaining caveats.
- all_attempts.jsonl: all eight unedited generation records, including the four
  excluded replies, token IDs/counts, routes, timestamps, and latency.
- technical_all_attempts.json: consolidated record for both generation batches;
  includes checkpoint identity, model/settings, source/code hashes, full corpus
  snapshots, exact retrieved passages and model inputs, question provenance,
  output records, selection decisions, and separate official-source checks.
- model_generation_config.json: loaded generation defaults. The actual calls
  override these with greedy decoding and max_new_tokens=768, as documented
  in the consolidated technical record. Sampling defaults are inactive.

Sheet order: READ-008, READ-002, READ-003, READ-004.
Four selected responses came from eight attempts. READ-008 is a disclosed
revision of READ-001's question, supplying that Control Center is already open.
This curated set must not be reported as a representative model accuracy rate.

Model: grounded SFT epoch 3, checkpoint-750, with ordinary RAG.
The v6 plan/checker workflow was not used. No response was rewritten.
No actual participant has supplied feedback or identifying information in
these files. Family relationships in the questions are authored examples.

Sharing checks
The participant HTML has exactly four question/response pairs, checked against
all_attempts.jsonl in the selected order. The text copy matches too. No embedded
scripts, external resource loads, API-key/private-key patterns, email addresses,
or local Windows user paths were found in the intended sharing files. Manual
inspection found no participant-identifying information. This is a targeted
review, not a guarantee that automated scans detect every possible secret.

Local-only files intentionally omitted
The duplicate participant.txt sheet, generation/packaging scripts, per-batch raw/technical records,
candidate files, local verification receipts, and completion receipts remain
in the original local folder. Their source names/hashes can appear in the
consolidated record; the consolidated record embeds the relevant evidence.
Model weights, environment directories, unrelated changes, the earlier five
generic-clarification outputs, and Shirley's report package are not part of
this handoff. Earlier outputs remain preserved locally.

Git text files use normalized LF line endings. The original local artifacts
retain their original bytes; recorded historical hashes refer to those source
artifacts. Question/response strings and JSON values are unchanged.
