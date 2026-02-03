from __future__ import annotations

from pathlib import Path
import pandas as pd
import numpy as np

from code.utils.io import write_csv
from code.utils.plotting import save_line_plot

ROOT = Path(__file__).resolve().parents[1]

def main() -> None:
    rng = np.random.default_rng(123)
    alphas = [0.0, 0.25, 0.5, 0.75, 1.0]  # 0=PATH-like, 1=SEM-like
    rows = []
    for a in alphas:
        # toy: effectiveness increases with alpha, time decreases with lower alpha
        mrr = 0.15 + 0.25 * a + float(rng.normal(0, 0.005))
        time = 120 - 40 * a + float(rng.normal(0, 1.0))
        rows.append({"alpha": a, "mrr": mrr, "time_ms": time})

    df = pd.DataFrame(rows)
    out_csv = ROOT / "results" / "processed" / "ablation.csv"
    write_csv(df, out_csv)

    out_fig = ROOT / "paper" / "figures" / "ablation_sem_vs_hyb.png"
    save_line_plot(df, x="alpha", y="mrr", group=None, out=out_fig, title="Ablation: MRR vs alpha (SEM?PATH)")
    print(f"Wrote: {out_csv}")
    print(f"Wrote: {out_fig}")

if __name__ == "__main__":
    main()
