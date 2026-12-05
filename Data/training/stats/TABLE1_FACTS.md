# Fact sheet for Section 3 (Data) and Table 1

All numbers below were computed by `dataset_stats.py` from the files in this folder, or copied from the named file. This is a list of facts for writing, not report text.

## Draft Table 1 (numbers only; wording and layout are yours)

| | SFT v2 data (v2.1, parent of the trained file) | Grounded SFT data |
|---|---|---|
| Examples | 1,000 built; 981 used to train the SFT v2 adapter | 500 |
| Official pages cited | 209 (217 in v2.2 after fixes) | 213 source groups |
| Main sources (citations) | Google 416, Apple 339, FTC 122, Microsoft 112, Samsung 48, Zoom 13 | Google 298, Apple 246, FTC 126, Microsoft 79, Samsung 21 (225 unique pages) |
| Tasks | 194 tasks, 99 task types | 95 task groups (max 7 per group) |
| Scenario mix | direct 335, missing information 328, constraint 170, failure recovery 167 | direct 200, clarify 125, constraint 100, multi-turn 75 |
| Category | technical support 642, online services 190, communication 168 | technical support 272, online services 142, communication 86 |
| Multi-turn | 303 | 75 |
| Sensitive (safety, accounts, privacy) | 227 | 121 safety-tagged |
| Reply length (words, final assistant turn) | median 66, mean 66.4, max 187 | median 48, mean 48.5, max 149 |
| Human-read | 67 (17 earlier verified + 50 spot-checked, no overlap) | 55 spot-checked |
| Language | English only | English only |

FTC 122 = consumer.ftc.gov 116 + ftc.gov 6.

## Funnel (v2, from `SUMMARY_v2.md` and `train_v2_index.csv`)

- Candidates reviewed: 1,204 (348 existing English drafts, 856 new)
- Kept by the independent AI review: 1,045; rejected 41; flagged and unresolved 70 (dropped); not reviewed 36
- Kept but held in reserve: 57
- Final: 1,000 (280 from existing drafts, 720 new)
- Review rounds for final examples: 1 round 661, 2 rounds 273, 3 rounds 66
- Text changed during AI revision: 341 of 1,000
- 12 final examples kept although the last AI review said "revise" (they were earlier marked human-reviewed). Worth stating honestly in 7.3.

## Grounded funnel (from its manifest)

- Drafted 502, final 500 (1 excluded: no keep review; 1 trimmed: over the direct target)
- Every final example: independent AI review passed; 135 source notes for address differences
- Human spot check: 55 (46 keep, 9 revised, then re-reviewed)
- Evaluation owner cleared all 95 task groups (allow_training)

## Versions (sha256 first 16 characters)

| File | sha256 | Used by |
|---|---|---|
| v2.0 | fec4686554ac8b88 | none (AI review freeze) |
| v2.1 | 1cb5d0d9cdf60c5e | parent of the 981-example training file |
| 981 training file | 000f85584125bf8e | SFT v2 adapter (file held by Shirley) |
| v2.2 | e0ce1fdbe2c545cc | none yet |
| reserve (57) | 3559d39ead042028 | none |
| grounded 500 | 76270874350bf86f | grounded_ep3 (composition to confirm with Shirley) |

## Human spot-check findings (v2)

- Ryan: 15 checked, 8 keep, 7 fixed (v2.1)
- Shirley: 50 checked, 35 keep, 15 fixed (v2.2)
- The 22 fixes became 14 rules; the rule scan of the other 950 examples is in `RULE_SCAN_SUMMARY_v2.2.md` (listed, not edited)

## Evaluation data (Cian-Rong provides; you integrate)

- Round 1 (development, dev13): 15 scenarios in eval_v1; 13 English analyzed, 2 Chinese excluded
- Round 2: 12 new English scenarios, 4 per family (pending from Cian-Rong)
- Overlap: eval_v1 vs v2.0/v2.1/v2.2/reserve: 0 exact, 0 near matches, 0 shared source URLs (`eval/overlap_report_v2_2.md`)

## Still to confirm before writing

1. Why 19 of the 1,000 were excluded from the 981 file (Shirley).
2. Exactly which file(s) trained the grounded_ep3 adapter (Shirley).
3. Token-length check against the 1,028 limit (needs the Qwen tokenizer).
