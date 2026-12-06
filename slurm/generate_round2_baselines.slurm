#!/bin/bash
# Generate Round 2 baseline responses (original, prompt) on Lonestar6.
# Submit from the repo root:
#     sbatch slurm/generate_round2_baselines.slurm
#
# Runs both conditions, in this order, against the frozen prompts-only
# test set. No training and no adapter are involved.

#SBATCH -J generate_round2_baselines
#SBATCH -o slurm/logs/%x-%j.out
#SBATCH -e slurm/logs/%x-%j.err
#SBATCH -p gpu-a100-small
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -t 01:00:00
#SBATCH -A CDA26008

set -euo pipefail

SCENARIOS=${SCENARIOS:-eval/round2/scenarios/eval_v2_prompts_only.jsonl}
MAX_NEW_TOKENS=${MAX_NEW_TOKENS:-768}
VENV=${VENV:-$WORK/inf385t/venv}

source "$VENV/bin/activate"
export HF_HOME=${HF_HOME:-$WORK/hf_cache}
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-1}
mkdir -p slurm/logs eval/outputs

# Dry run first: prints the exact inputs without loading the model.
test "$(python eval/round2/run_baselines_round2.py --condition prompt --scenarios "$SCENARIOS" --out x.jsonl --dry-run | wc -l)" -eq 12

python eval/round2/run_baselines_round2.py --condition original \
    --scenarios "$SCENARIOS" --max-new-tokens "$MAX_NEW_TOKENS" \
    --out eval/outputs/round2-original.jsonl

python eval/round2/run_baselines_round2.py --condition prompt \
    --scenarios "$SCENARIOS" --max-new-tokens "$MAX_NEW_TOKENS" \
    --out eval/outputs/round2-prompt.jsonl

wc -l eval/outputs/round2-original.jsonl eval/outputs/round2-prompt.jsonl

echo "Done at $(date)"
