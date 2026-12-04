# Independent human ratings (Ryan, due 12/4)

## Why these 14 items

- **8 items Cian-Rong already rated** (her H02, H04 to H10, the English ones). Your scores on the same responses give the first human-to-human agreement, which the current validation lacks ("no second human rater").
- **6 new items** from scenarios no human has rated yet (PHONE-003, COMM-001, COMM-002, SAFE-002 with a different system, SAFE-003, SAFE-005). These add human-to-judge comparisons.
- Systems are balanced: 3 each for original, prompt, sft_v2 and sft_v2_rag, 2 for v6. The order is shuffled (seed 20261203), and the system is hidden.
- All judge v4 scores for these responses already exist (`eval/judge_out_v4/`), so Cian-Rong can compare without new judge runs.

## How to rate

1. Read `rubric_v4.md` sections 3 and 4 first.
2. **Rate all 14 before opening `../evidence_audit/`, the key file, or any judge output.** The audit discusses some of these same answers, so reading it first would bias your scores.
3. For each item in `rating_items_ryan.md`, fill one row of `ratings_ryan.csv`: four scores (0, 1, 2 or NA), then missing key actions (for example `K2;K3`), constraint violation, invented content, unverified claims, clarification behavior, and notes. Quote the response for any score below 2.
4. RAG items show the documents the model received, as in the rubric. That reveals "a retrieval system", but not which one.
5. Send `ratings_ryan.csv` to Cian-Rong. She keeps `key_ryan_DO_NOT_OPEN.csv` and computes agreement.

## Limits to report

- Two raters, 8 shared items: agreement numbers will be very imprecise.
- The two raters are on the team and know the rubric's design.
- Cian-Rong rated her 8 with rubric v2 (actionability also with v4). Compare on v4 actionability directly; for the other dimensions, note that v4 changed only A2 and the completeness mapping.
