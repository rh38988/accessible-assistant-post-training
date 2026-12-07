#!/bin/bash
# Round 2 baselines (original, prompt) on Lonestar6. No adapter needed.
# Submit from the REPO ROOT on branch eval:   sbatch eval/round2_run/run_baselines_tacc.slurm
#SBATCH -J r2-baselines
#SBATCH -o eval/round2_run/logs/%x-%j.out
#SBATCH -e eval/round2_run/logs/%x-%j.err
#SBATCH -p gpu-a100-small
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -t 01:00:00
#SBATCH -A CDA26008

set -uo pipefail
cd "$SLURM_SUBMIT_DIR"
VENV=${VENV:-$WORK/inf385t/venv}
source "$VENV/bin/activate"
export HF_HOME=$WORK/hf_cache
export HF_HUB_OFFLINE=1
OUT=eval/round2_run/outputs
mkdir -p "$OUT" eval/round2_run/logs eval/round2_run/tmp

echo "=== environment ==="
date -u; hostname; nvidia-smi --query-gpu=name,driver_version --format=csv
python --version; pip freeze | grep -iE "^(torch|transformers|peft|accelerate|tokenizers)=="
git rev-parse HEAD; git status --short | head
sha256sum eval/prompts/system_prompt.txt eval/generate.py eval/round2/scenarios/eval_v2_prompts_only.jsonl

echo "=== frozen inputs ==="
python eval/round2_run/check_frozen.py || { echo "FROZEN CHECK FAILED, stopping"; exit 1; }

echo "=== STAGE 1: reproduce Dev13 (greedy => should be identical) ==="
IDS=EVAL-PHONE-001,EVAL-COMM-001,EVAL-SAFE-001
python eval/round2_run/to_turns.py eval/scenarios/eval_v1.jsonl eval/round2_run/tmp/dev13_check.jsonl $IDS
for COND in original prompt; do
    python eval/round2_run/run_r2.py --condition $COND --scenarios eval/round2_run/tmp/dev13_check.jsonl --out eval/round2_run/tmp/dev13_check_$COND.jsonl
    python eval/round2_run/compare_dev13.py eval/round2_run/tmp/dev13_check_$COND.jsonl eval/round2_run/dev13_ref/eval_v1-$COND.jsonl || echo "WARNING: $COND does not reproduce Dev13 exactly"
done

echo "=== STAGE 2: Round 2 (12 frozen prompts) ==="
python eval/round2_run/to_turns.py eval/round2/scenarios/eval_v2_prompts_only.jsonl eval/round2_run/tmp/round2_turns.jsonl
for COND in original prompt; do
    python eval/round2_run/run_r2.py --condition $COND --scenarios eval/round2_run/tmp/round2_turns.jsonl --out $OUT/r2_$COND.jsonl
done
sha256sum $OUT/*.jsonl
echo "Done at $(date -u)"
