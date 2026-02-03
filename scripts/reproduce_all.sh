#!/bin/sh
set -eu

# Always run from repo root
cd "$(dirname "$0")/.."

echo "== Reproducing artifact results =="
python --version

python -m experiments.run_query_time
python -m experiments.run_mrr
python -m experiments.run_storage_overhead
python -m experiments.ablation_sem_vs_hyb

echo "== Done =="
echo "Check:"
echo " - results/processed/"
echo " - paper/figures/"
echo " - paper/tables/"

python scripts/validate_outputs.py || exit 1

