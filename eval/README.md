# Evaluation: final report and reproducibility

The report's main comparison uses **Dev13: 13 English scenarios, five conditions, 65 responses, and two judge runs per response**. The conditions are `original`, `prompt`, `sft_v2`, `sft_v2_rag`, and `sft_v2_rag_v6`.

Rubric **v4** supplies the main 0–2/NA dimension scores; the frozen **v2** results are retained for comparison. The original binary acceptable-rate/McNemar workflow is an earlier design, not the analysis used for the final report. Differences are exploratory; a positive paired difference is called an improvement only if its 95% interval excludes zero. Human–judge agreement limits standalone conclusions from automated scores.

**Round 2 status:** revision 4 was approved on 2026-12-06 at 06:01:25 UTC. Original and Strong prompt responses were generated for all 12 scenarios, but **were not scored**, so no Round 2 evaluation results are reported. The fine-tuned adapters were not accessible at submission time. There was no retraining; the new-scenario SFT comparison remains future work. The changed generation environment did not exactly reproduce Dev13 outputs, so the rounds must not be treated as a controlled comparison.

## 1. Files and scope

Paths below are relative to the repository root. Run the commands from that root on branch `eval`.

| Purpose | Location |
|---|---|
| Dev13 scenario pool | `eval/scenarios/eval_v1.jsonl` |
| Reference actions, behavioral requirements, constraints | `eval/scenario_prep_v2.json` |
| Retrieved passages supplied to the judge | `eval/judge_docs.json` |
| Frozen v2 rubric | `eval/rubric_v2_FROZEN.md` |
| Full v4 rubric actually used for Dev13 judging | `eval/rubric_v4_FULL.md` |
| Scoring decision rules | `eval/decision_v4_rule.md` |
| v2 raw judge records and settings | `eval/judge_out/` |
| v2 English response-level scores and summary | `eval/judge_results_v2_per_response_13en.csv`, `eval/judge_results_v2_summary_13en.md` |
| v4 raw records, settings, condition mapping | `eval/judge_out_v4/judge_raw.jsonl`, `judge_settings.json`, `key_condition_DO_NOT_SHOW_JUDGE.csv` |
| Human–judge diagnostics | `eval/judge_reliability_v1/` |
| SFT-minus-prompt paired analysis | `eval/baseline_comparison_v1/` |
| Older-adult reading protocol | `eval/older_adult_protocol_v1.md` |
| Approved Round 2 scenarios and reference actions | `eval/round2/scenarios/`, `eval/round2/scenario_prep_v3.json` |
| Round 2 approval and frozen hashes | `eval/round2/freeze_manifest.json` |
| Round 2 generation, logs, raw responses | `eval/round2_run/` |

The original scenario pool contains 15 items. Exclude `EVAL-COMM-005` and `EVAL-SAFE-004` (Traditional Chinese) to obtain the 13 English scenarios. Reference actions are scoring inputs, not inputs to the response-generating model. Keep the condition mapping hidden from the judge.

## 2. Retrieve archived inputs if absent

Some evidence was delivered on separate branches. The commands below restore only the listed files from fixed commits into the working tree; preserve any local edits to those paths first. They do not retrain or regenerate responses. If a commit is unavailable locally, fetch its delivery branch first:

```bash
git fetch origin share-rag-evidence-20261116 ryan-human-ratings-20261204 ryan-deliverables-20261204

git restore --source=f876f239bad493b2ad432ecf02ffb45ce4e9e595 --worktree -- \
  eval/outputs/eval_v1-original.jsonl \
  eval/outputs/eval_v1-prompt.jsonl \
  eval/outputs/dev-sft-v2-fd4787c4a7e34e73a46019b345216f4d.jsonl \
  eval/outputs/dev-sft-v2-rag-20261115.jsonl \
  eval/outputs/dev-sft-v2-rag-verified-action-plan-v6-20261115.jsonl

git restore --source=9a18b40e6c1b9646d15b789201c46f1db02638f6 --worktree -- \
  eval/human_validation_ryan/ratings_ryan.csv \
  eval/human_validation_ryan/key_ryan.csv

git restore --source=9cacbe61dbc6a129c346a332cc8716d0a58213b1 --worktree -- \
  eval/older_adult_reading/scoring_sheet_P01.csv
```

These are the five archived model-response files used by `run_llm_judge.py`'s default condition mapping. The separately delivered **grounded epoch-3 versus SFT v2** comparison contains 26 responses and is not the five-condition Dev13 table. Do not substitute those files.

## 3. Rubric identity and judge settings

Hashes below use UTF-8 text after line-ending normalization, matching the judge runner rather than an OS-dependent raw-byte hash:

| Rubric | SHA-256 |
|---|---|
| `rubric_v2_FROZEN.md` | `b6cc63738a2b0828d504d4137d91b9bf5c2d1bda1b8e277ab12391f1fd72e4b7` |
| `rubric_v4_FULL.md` | `6efda4abcb1e1f3fcca755b74c1480822510961178b516537a037b843bd715a3` |

```bash
python -c "from pathlib import Path; import hashlib; [print(p.name, hashlib.sha256(p.read_text(encoding='utf-8').encode('utf-8')).hexdigest()) for p in [Path('eval/rubric_v2_FROZEN.md'), Path('eval/rubric_v4_FULL.md')]]"
```

`eval/judge_out_v4/judge_settings.json` records `gpt-5.6-luna` through Portkey, provider `@30845-fall26-openai`, two runs, and base seed 42. The runner shuffles with 42 and sends `base_seed + run`, i.e. 43 and 44. Temperature 0 was requested but rejected; `temperature_sent` is false and `seed_sent` is true. Do not describe this as deterministic temperature-0 judging.

The Round 2 manifest freezes `rubric_v4.md`, a different file from the Dev13 `rubric_v4_FULL.md`. Verify each against its own recorded hash; do not interchange them.

## 4. Reproduce statistics without model/API calls

Python 3 and NumPy are sufficient for the following analysis scripts. Use a separate output folder so the archived results remain intact:

```bash
python -m pip install numpy
python -c "from pathlib import Path; Path('eval/reproduced').mkdir(exist_ok=True)"

python eval/tools/analyze_round.py \
  --judge-out eval/judge_out_v4 \
  --prep eval/scenario_prep_v2.json \
  --exclude EVAL-COMM-005,EVAL-SAFE-004 \
  --order original,prompt,sft_v2,sft_v2_rag,sft_v2_rag_v6 \
  --out-md eval/reproduced/dev13_v4.md \
  --out-csv eval/reproduced/dev13_v4_per_response.csv

python eval/tools/analyze_round.py \
  --judge-out eval/judge_out \
  --prep eval/scenario_prep_v2.json \
  --exclude EVAL-COMM-005,EVAL-SAFE-004 \
  --order original,prompt,sft_v2,sft_v2_rag,sft_v2_rag_v6 \
  --out-md eval/reproduced/dev13_v2.md \
  --out-csv eval/reproduced/dev13_v2_per_response.csv

python eval/baseline_comparison_v1/paired_comparison.py . eval/reproduced
python eval/judge_reliability_v1/agreement.py . eval/reproduced
```

The first analysis reconstructs the main v4 table. Expected Overall means are **0.36, 0.61, 0.95, 1.19, 1.29**, in the listed condition order. Means first average available runs within each response/dimension, then average across scenarios. NA is excluded, not converted to zero.

The frozen v2 summary used the average of the condition-level dimension means for Overall. The current analysis uses the mean of per-scenario available-dimension means. These differ when NA patterns vary: v2 SFT is 0.83 in the archived summary versus 0.89 under the current definition; v2 SFT + RAG is 1.01 versus 1.11. Retain the archived values and label any recomputation.

`paired_comparison.py` reproduces the reported SFT-minus-prompt comparison using 2,000 scenario bootstrap resamples and seed 20261205. Expected differences and intervals:

| Dimension | Pairs | Mean difference | 95% interval |
|---|---:|---:|---|
| Clarity | 13 | +0.42 | [-0.08, +0.92] |
| Actionability | 13 | +0.54 | [+0.08, +1.04] |
| Completeness | 12 | -0.04 | [-0.29, +0.21] |
| Correctness | 9 | -0.28 | [-0.89, +0.22] |
| Overall | 13 | +0.34 | [-0.01, +0.70] |

The general `analyze_round.py --pairs` option uses a different bootstrap random-number sequence. Use `paired_comparison.py` for the exact intervals reported above. Do not reconstruct paired differences by subtracting rounded condition summaries. Its printed `candidate_mean` can also differ by 0.01 from the main table because that field averages rounded per-scenario values; the paired difference and bootstrap use unrounded values.

Agreement outputs are `agreement_results.json` and `item_scores.csv`. The script needs both Ryan input files restored in step 2 and `eval/human_validation_ratings.csv`. It reports exact agreement, within-one agreement, and quadratic weighted kappa. Human B's completeness scores use v2, so those comparisons cannot establish v4 reliability. The 70% decision threshold applies to exact agreement, not kappa.

## 5. Inspect or rerun the LLM judge

Inspecting prompts is offline. After restoring the five response files, run:

```bash
python eval/tools/run_llm_judge.py \
  --eval-dir eval \
  --rubric eval/rubric_v4_FULL.md \
  --prep eval/scenario_prep_v2.json \
  --docs eval/judge_docs.json \
  --only EVAL-PHONE-001,EVAL-PHONE-002,EVAL-PHONE-003,EVAL-PHONE-004,EVAL-PHONE-005,EVAL-COMM-001,EVAL-COMM-002,EVAL-COMM-003,EVAL-COMM-004,EVAL-SAFE-001,EVAL-SAFE-002,EVAL-SAFE-003,EVAL-SAFE-005 \
  --runs 2 --seed 42 \
  --out eval/reproduced/judge_v4_new --dry-run
```

Expected preview: **65 responses; retrieval items without document text: 0**. Inspect `example_prompt.txt`; the full rubric, reference actions, retrieved text where available, evidence-first JSON schema, and response should be present. The condition identity must not be in the grading prompt.

For an intentional new scoring run, configure `JUDGE_API_KEY`, `JUDGE_BASE_URL=https://api.portkey.ai/v1`, `JUDGE_PROVIDER=@30845-fall26-openai`, and `JUDGE_MODEL=gpt-5.6-luna` in the environment, then rerun the same command without `--dry-run`. This makes 130 API calls and requires access to that provider/model. Do not store credentials in the repository. To rerun v2, change the rubric to `eval/rubric_v2_FROZEN.md` and use another new output directory.

A new scoring run is not guaranteed to match the archived scores. The runner resumes existing blind-ID/run pairs, so never reuse a scoring directory after changing inputs, rubric, selection, or ordering. Regenerating model responses is a separate operation and requires the original generation environment and, for SFT conditions, the adapter weights.

## 6. Round 2 baseline generation and frozen inputs

Use the repository's approved `eval/round2/`, not a stale sibling copy outside this Git checkout. Validate before generation:

```bash
python eval/round2_run/check_frozen.py
```

The check must pass all five file hashes and print the approval timestamp. The manifest's approval is distinct from Ryan's source-audit counts: **70 supported / 12 partial / 2 absent / 23 behavioral** describe revision 1, and still need confirmation for revision 4.

Generation instructions and prerequisites are in [round2_run/README.md](round2_run/README.md). On Lonestar6, with the course venv, base-model cache, and an appropriate allocation:

```bash
mkdir -p eval/round2_run/logs
sbatch eval/round2_run/run_baselines_tacc.slurm
```

The SLURM file uses allocation `CDA26008` and partition `gpu-a100-small`; adjust these to an authorized allocation if necessary. It uses the base Qwen2.5-3B-Instruct model, greedy decoding, and at most 768 new tokens. A rerun writes the same output filenames, so preserve the archived outputs/logs before resubmitting.

Archived responses: `eval/round2_run/outputs/r2_original.jsonl` and `r2_prompt.jsonl` (12 each). Logs: `eval/round2_run/logs/r2-baselines-3648937.out` and `.err`. The stage-1 Dev13 reproduction check did not fully match. The script logs a warning and continues, so job completion does not imply reproducibility. These 24 responses are unscored; do not present them as Round 2 evaluation results or evidence of SFT generalization.

## 7. Human reading feedback and provenance

`eval/older_adult_reading/scoring_sheet_P01.csv` is available from the fixed delivery commit in step 2. It records one participant and four selected responses, with reading-only feedback. Q3 has two disclosed comprehension codings; Q4's relevance field and note remain ambiguous. No task-completion or time-on-task result was measured. The pre-session overall ratings are separate from the model rubric dimensions.

The report uses exact source record IDs, rubric hashes, parsed judge records, and archived human ratings for auditability. Model responses and judge scores are separate artifacts: preserving one does not make the other reproducible automatically.
