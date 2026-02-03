# From JSON Paths to Semantic Labels: Indexing Semi-Structured Data by Meaning – Artifact

This repository contains the **research artifact** associated with the paper:

> **From JSON Paths to Semantic Labels: Indexing Semi-Structured Data by Meaning**

The goal of this artifact is to support the **reproducibility**, **verification**, and **understanding** of the experimental results reported in the paper.

## 1. Overview

The artifact provides:

- A **prototype implementation** of:
  - the proposed **Semantic Index**
  - a **Hybrid Index** combining structural and semantic signals
  - baseline path-based indexing approaches
- Scripts to reproduce the main experiments from the paper
- Processed results used to generate figures and tables
- Synthetic and small real-world JSON Schema collections

This artifact is intended for **research and evaluation purposes**.

## 2. Repository Structure

```text
paper/
├── figures/        Figures used in the paper
├── tables/         Tables used in the paper
└── paper.pdf       Accepted / submitted paper

code/
├── semantic_index/ Implementation of the semantic index
├── hybrid_index/   Hybrid semantic + structural index
├── baselines/      Path-based baselines
├── utils/          Shared utilities
├── config/         Configuration files
└── requirements.txt

experiments/
├── run_query_time.py
├── run_mrr.py
├── run_storage_overhead.py
└── ablation_sem_vs_hyb.py

data/
├── synthetic/      Automatically generated datasets
├── real/           Small anonymized schema samples
└── README.md

results/
├── raw/            Raw experimental outputs
└── processed/      Aggregated results used for figures

scripts/
├── reproduce_all.sh
└── generate_figures.py

## 3. Requirements

### Software
- **Python 3.10** or later
- Python dependencies listed in `code/requirements.txt`

### Hardware
- At least **8 GB RAM** recommended
- No GPU required

The artifact was tested on a standard laptop-class machine.

## 4. Installation

From the root of the repository:

pip install -r code/requirements.txt

No compilation step is required.

## 5. Reproducing the Results

To reproduce all main experimental results reported in the paper:

bash scripts/reproduce_all.sh

This script will:

- Generate or load the datasets
- Build the different index variants
- Run the experimental evaluations
- Store the results in results/processed/
- Generate figures and tables used in the paper
- Random seeds are fixed in the experiment scripts to ensure deterministic results.

## 6. Mapping Paper ↔ Code ↔ Output
Paper Element	Script	Output
- Figure 3 – Query Time	experiments/run_query_time.py	results/processed/query_time.csv
- Figure 4 – MRR	experiments/run_mrr.py	results/processed/mrr.csv
- Figure 5 – Storage Overhead	experiments/run_storage_overhead.py	paper/tables/overhead_index.tex
- Ablation Study	experiments/ablation_sem_vs_hyb.py	results/processed/ablation.csv

## 7. Expected Runtime

Approximate execution times:
- Single experiment: 1–5 minutes
- Full pipeline (reproduce_all.sh): ~15 minutes
Execution time may vary depending on hardware.

## 8. Data Description

- Synthetic data
- Generated on-the-fly to control schema size and heterogeneity.
- Real data
- Small anonymized JSON Schema samples included for illustration.

Larger real-world datasets used in the paper are not included due to size constraints but can be provided upon request.

## 9. Limitations

The implementation is a research prototype.
The focus is on clarity and reproducibility, not on performance optimization.

The artifact does not address:
- distributed indexing
- incremental updates
- production-scale deployments

## 10. Reusability

The code is modular and designed to facilitate:
- experimentation with alternative semantic representations
- comparison with additional baselines
- adaptation to other semi-structured data models
Researchers are encouraged to reuse and extend this artifact.

## 11. Citation

If you use this artifact in your research, please cite the associated paper.
See CITATION.cff for citation details.

## 12. Contact

For questions regarding the artifact or reproducibility issues, please contact the corresponding author.
