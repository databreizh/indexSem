from __future__ import annotations

from pathlib import Path
import pandas as pd
import numpy as np

from experiments.common import make_schemas
from code.utils.randomness import set_seed
from code.utils.io import write_csv
from code.utils.plotting import save_line_plot

from code.baselines.path_index import PathIndex
from code.semantic_index.semantic_index import SemanticIndex
from code.hybrid_index.hybrid_index import HybridIndex


ROOT = Path(__file__).resolve().parents[1]

def mrr_from_ranks(ranks: list[int]) -> float:
    rr = [(1.0 / r) if r > 0 else 0.0 for r in ranks]
    return float(np.mean(rr)) if rr else 0.0

def simulate_ranks(index: str, n: int, seed: int) -> list[int]:
    """
    Toy model: generate pseudo-ranks to illustrate the pipeline.
    Replace with actual evaluation once you plug your retrieval benchmark.
    """
    rng = np.random.default_rng(seed)
    base = rng.integers(1, 50, size=100)

    if index == "PATH":
        noise = rng.integers(0, 10, size=100)
        ranks = base + noise
    elif index == "SEM":
        gain = rng.integers(0, 8, size=100)
        ranks = np.maximum(1, base - gain)
    elif index == "HYB":
        gain = rng.integers(0, 6, size=100)
        ranks = np.maximum(1, base - gain)
    else:
        raise ValueError(index)

    return [int(x) for x in ranks]

def main() -> None:
    set_seed(42)

    rows = []
    for n in [300, 600, 1000]:
        _schemas = make_schemas(n, seed=42+n)  # placeholder "use"
        for idx in ["PATH", "SEM", "HYB"]:
            ranks = simulate_ranks(idx, n, seed=1000 + n)
            rows.append({"n_schemas": n, "index": idx, "mrr": mrr_from_ranks(ranks)})

    df = pd.DataFrame(rows)
    out_csv = ROOT / "results" / "processed" / "mrr.csv"
    write_csv(df, out_csv)

    out_fig = ROOT / "paper" / "figures" / "fig4_mrr.png"
    save_line_plot(df, x="n_schemas", y="mrr", group="index", out=out_fig, title="MRR vs #schemas")
    print(f"Wrote: {out_csv}")
    print(f"Wrote: {out_fig}")

if __name__ == "__main__":
    main()
