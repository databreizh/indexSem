# Artifact Description

This document describes the artifact associated with the paper:

**From JSON Paths to Semantic Labels: Indexing Semi-Structured Data by Meaning**

The goal of this artifact is to support the reproducibility of the experimental results presented in the paper and to provide insight into the implementation choices behind the proposed semantic indexing approach.

## 1. Artifact Overview

The artifact includes:

- A prototype implementation of:
  - the proposed **Semantic Index**
  - a **Hybrid Index** combining structural and semantic signals
  - baseline approaches
- Scripts to reproduce the main experiments reported in the paper
- Processed results used to generate figures and tables
- A subset of data (synthetic and small real-world samples)

The artifact is intended for **research and evaluation purposes**, not for production use.

## 2. Claimed Contributions Supported by the Artifact

The artifact supports the following claims made in the paper:

1. **Semantic indexing reduces query time** compared to path-based approaches.
2. **Semantic indexing improves retrieval quality** (MRR) in heterogeneous schema collections.
3. **The storage overhead** introduced by semantic representations remains moderate.
4. **Hybrid indexing** provides a trade-off between efficiency and effectiveness.

## 3. Repository Structure

- paper/ Figures and tables referenced in the paper
- code/ Index implementations and utilities
- experiments/ Scripts running individual experiments
- data/ Synthetic and small real datasets
- results/ Raw and processed experimental results
- scripts/ Helper scripts for reproducibility

Each figure and table in the paper can be traced back to a specific script and output file (see `README.md`).

## 4. Requirements

### Software
- Python **3.10** or later
- Standard Python scientific stack (see `code/requirements.txt`)

### Hardware
- At least **8 GB RAM** recommended
- No GPU required

The experiments were tested on a standard laptop-class machine.


## 5. Installation

From the root of the repository:
pip install -r code/requirements.txt

No compilation is required.

## 6. Reproducibility Instructions

To reproduce all main experimental results:

bash scripts/reproduce_all.sh

This script performs the following steps:

- Generates or loads the required datasets
- Builds the different index variants
- Runs the experimental evaluations
- Produces result files used to generate figures and tables
- Random seeds are fixed in the experiment scripts to ensure deterministic results.

## 7. Expected Runtime

Approximate execution times:

- Individual experiment: 1–5 minutes
- Full reproduction pipeline: ~15 minutes
- Execution times may vary depending on hardware.

## 8. Data Description

-  data/synthetic/ Automatically generated JSON schema collections used for scalability experiments.
- data/real/ Small anonymized schema samples included for illustration purposes.
Larger real-world datasets used in the paper are not included due to size constraints but can be provided upon request.

## 9. Limitations

The implementation is a research prototype.
The focus is on clarity and reproducibility, not on performance optimization.

The artifact does not cover:
- distributed indexing
- incremental updates
- production-scale deployments

## 10. Reusability

The code is modular and organized to facilitate:
- experimentation with alternative semantic representations
- comparison with additional baselines
- adaptation to other semi-structured data models

Researchers are encouraged to reuse and extend the artifact for further studies.

## 11. Contact

For questions regarding the artifact or reproducibility issues, please contact the paper’s corresponding author.

