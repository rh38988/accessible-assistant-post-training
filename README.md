# Post-Training a Small Language Model for Accessible Digital Assistance

LoRA supervised fine-tuning of **Qwen2.5-3B-Instruct** so that clear, step-by-step, low-jargon tech help (for older adults and other less tech-confident users) becomes the model's default behavior, without needing a detailed prompt.

## Research question

Does post-training beat strong prompting baselines at giving accessible tech guidance?

**Final evaluation:** Dev13 (13 English scenarios), four 0–2/NA rubric dimensions, and per-scenario paired comparisons. Rubric v4 is used in the main table; frozen v2 results are retained in the appendix.

**Reporting rule:** a positive paired difference is called an improvement only when its 95% bootstrap interval excludes zero. All Dev13 comparisons are exploratory. The earlier binary acceptable-rate/McNemar plan is not the final report analysis.

**Clarification is scored both ways:** guessing when the request is missing details, and asking when it isn't.

## Evaluation and reproducibility

See **[eval/README.md](eval/README.md)** for the scenario/reference files, exact rubric hashes, archived responses, judge settings, and commands that reproduce the reported means, paired comparisons, and human–judge agreement without new API calls. Some raw inputs must be restored from fixed delivery commits documented there.

The reported Dev13 conditions are `original`, `prompt`, `sft_v2`, `sft_v2_rag`, and `sft_v2_rag_v6`. Round 2 has 24 generated Original/Strong prompt responses but no judge scores, so no Round 2 evaluation results are reported. The new-scenario SFT comparison remains future work because the adapters were inaccessible at submission time; no retraining was performed.

## Repository layout

```
data/            training examples (JSONL) and schema         -> Data Lead
  pilot/         first ~50 examples
  train/         full set (~1,000)
retrieval/       BM25 retriever + support docs                -> Data Lead
training/        LoRA SFT script                              -> Training Lead
eval/            scenarios, prompts, generation, rating, analysis -> Evaluation Lead
slurm/           Lonestar6 batch jobs                         -> Training Lead
scripts/         data validator, model download
```

Each folder has its own README with details.

## Setup

### Lonestar6 (TACC)

On the **login node** (`login1.ls6` prompt):

```bash
cd $WORK
git clone https://github.com/rh38988/accessible-assistant-post-training.git
cd accessible-assistant-post-training

# Reuse the course venv (already has torch + transformers), add the rest
source $WORK/inf385t/venv/bin/activate
pip install -r requirements.txt

# Download the base model once, on the login node
export HF_HOME=$WORK/hf_cache
python scripts/download_model.py
```

Then submit jobs from the repo root:

```bash
sbatch slurm/train_sft.slurm                         # pilot training run
sbatch --export=ALL,ADAPTER=$WORK/accessible-assistant/adapters/pilot slurm/generate.slurm
squeue -u $USER                                       # check status
```

### Local (laptop)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install torch && pip install -r requirements.txt
```

The original data validator, retriever, rating-sheet builder, and binary analysis script use the Python standard library. The final report statistical scripts also require NumPy; see [eval/README.md](eval/README.md).

## Workflow

1. **Data:** write examples in `data/pilot/`, then `python scripts/validate_data.py --kind train data/pilot/*.jsonl`
2. **Scenarios:** write held-out scenarios in `eval/scenarios/`, validate with `--kind scenario`
3. **Inspect prompts:** `python eval/generate.py --condition rag --scenarios eval/scenarios/sample.jsonl --out /dev/null --dry-run`
4. **Train:** `sbatch slurm/train_sft.slurm`
5. **Generate:** `sbatch slurm/generate.slurm` (all five conditions)
6. **Rate:** `python eval/make_rating_sheet.py --scenarios ...`, two raters fill in copies
7. **Analyze the final report data:** follow the archived-score commands in [eval/README.md](eval/README.md). `eval/analyze.py` implements the earlier binary-rating workflow.

## Team conventions

- Validate data before every commit.
- Don't commit model weights, adapters, or `eval/ratings/key*.csv` (already in `.gitignore`).
- Everything under `sample*` is a placeholder. Replace it with real, cited material before experiments.
- Sensitive tasks (payments, passwords, privacy, scams, account recovery) need a second reviewer.

## References

- Yang, A., et al. (2025). Qwen2.5 Technical Report. arXiv:2412.15115.
- Hu, E. J., et al. (2022). LoRA: Low-Rank Adaptation of Large Language Models. ICLR.
- Ko, E. G., Nanayakkara, S., & Huff, E. W., Jr. (2025). Empowering Older Adults through GenAI Literacy. CHI EA.
- Hugging Face [PEFT](https://github.com/huggingface/peft) and [TRL](https://github.com/huggingface/trl)
