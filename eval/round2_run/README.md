# Round 2 baselines on TACC (original, prompt)

No adapter needed. Uses the unmodified `eval/generate.py` (greedy, max_new_tokens 768, Qwen/Qwen2.5-3B-Instruct) through `run_r2.py`, which only adds the `original` condition (no system prompt).

1. On Lonestar6: `git checkout eval && git pull`, check `git log -1` is the round 2 approved commit (602a6c8 or later) and `eval/round2/freeze_manifest.json` has `approved: true`.
2. Submit from the repo root (the log folder must exist before sbatch): `mkdir -p eval/round2_run/logs && sbatch eval/round2_run/run_baselines_tacc.slurm`
3. Read `eval/round2_run/logs/r2-baselines-<jobid>.out`. Stage 1 must print `IDENTICAL` for the 3 Dev13 scenarios for both conditions. If it prints `DIFFERENT`, do NOT use the Round 2 outputs as comparable to Dev13: report the difference (library or GPU version, or a different Dev13 setup) before continuing.
4. Outputs: `eval/round2_run/outputs/r2_original.jsonl`, `r2_prompt.jsonl` (12 rows each). Keep the .out/.err logs.

Requires `$WORK/inf385t/venv` and the base model in `$WORK/hf_cache` (run `scripts/download_model.py` on a login node if missing).
`dev13_ref/` holds the Dev13 reference outputs (from branch share-rag-evidence-20261116; they have no model or timestamp metadata, so the reproduction check in stage 1 is the only evidence of the Dev13 setup).
SFT conditions are not run here (adapter weights are not available).
