# Overlap check

Scenarios: 12.

| Training file | Examples | Exact | Near (>= 0.8) | Same source URL | Scenario/example pairs sharing a 5-word phrase |
|---|---|---|---|---|---|
| train_v2_en.v2.1.jsonl | 1000 | 0 | 0 | 0 | 103 |
| train_v2_en.v2.2.jsonl | 1000 | 0 | 0 | 0 | 103 |
| train_v2_reserve.jsonl | 57 | 0 | 0 | 0 | 0 |
| grounded_sft_500.jsonl | 500 | 0 | 0 | 0 | 27 |

Shared 5-word phrases are mostly generic wording. Read any pair with 3 or more shared phrases by hand.

Corpus files searched: 0.

**Result: PASS** (0 problems, 0 items for a person to read)

Limits: wording and source URL only; meaning-level overlap is not checked.
