from __future__ import annotations

from pathlib import Path
import pandas as pd

from experiments.common import make_schemas
from code.utils.io import write_csv, write_text
from code.baselines.path_index import PathIndex
from code.semantic_index.semantic_index import SemanticIndex
from code.hybrid_index.hybrid_index import HybridIndex


ROOT = Path(__file__).resolve().parents[1]

def main() -> None:
    rows = []
    for n in [100, 300, 600, 1000]:
        schemas = make_schemas(n, seed=900+n)

        path = PathIndex.build(schemas)
        sem = SemanticIndex.build(schemas)
        hyb = HybridIndex.build(schemas, alpha=0.5)

        rows += [
            {"n_schemas": n, "index": "PATH", "storage_bytes": path.storage_bytes()},
            {"n_schemas": n, "index": "SEM", "storage_bytes": sem.storage_bytes()},
            {"n_schemas": n, "index": "HYB", "storage_bytes": hyb.storage_bytes()},
        ]

    df = pd.DataFrame(rows)
    out_csv = ROOT / "results" / "processed" / "storage_overhead.csv"
    write_csv(df, out_csv)

    # Simple LaTeX table (can be directly included in the paper)
    table = df.pivot(index="n_schemas", columns="index", values="storage_bytes").reset_index()
    latex = table.to_latex(index=False, caption="Index storage overhead (bytes).", label="tab:overhead_index")

    out_tex = ROOT / "paper" / "tables" / "overhead_index.tex"
    write_text(latex, out_tex)

    print(f"Wrote: {out_csv}")
    print(f"Wrote: {out_tex}")

if __name__ == "__main__":
    main()
