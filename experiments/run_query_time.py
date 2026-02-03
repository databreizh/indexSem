from __future__ import annotations

import time
from pathlib import Path
import pandas as pd
import yaml

from experiments.common import make_schemas, sample_queries
from code.utils.randomness import set_seed
from code.utils.io import write_csv
from code.utils.plotting import save_line_plot

from code.baselines.path_index import PathIndex
from code.semantic_index.semantic_index import SemanticIndex
from code.hybrid_index.hybrid_index import HybridIndex


ROOT = Path(__file__).resolve().parents[1]
CFG_PATH = ROOT / "code" / "config" / "default.yaml"


def timed_build_and_query(index_name: str, schemas: list[dict], queries: list[str]) -> float:
    t0 = time.perf_counter()
    if index_name == "PATH":
        idx = PathIndex.build(schemas)
        _ = [idx.query(q) for q in queries]
    elif index_name == "SEM":
        idx = SemanticIndex.build(schemas)
        _ = [idx.query(q) for q in queries]
    elif index_name == "HYB":
        idx = HybridIndex.build(schemas, alpha=0.5)
        _ = [idx.query(q) for q in queries]
    else:
        raise ValueError(index_name)
    t1 = time.perf_counter()
    return (t1 - t0) * 1000.0  # ms


def main() -> None:
    cfg = yaml.safe_load(CFG_PATH.read_text(encoding="utf-8"))
    seed = int(cfg["seed"])
    sizes = list(map(int, cfg["sizes"]))
    qps = int(cfg["queries_per_size"])

    set_seed(seed)

    rows = []
    for n in sizes:
        schemas = make_schemas(n, seed=seed + n)
        queries = sample_queries(seed=seed + 1, m=qps)

        for name in ["PATH", "SEM", "HYB"]:
            ms = timed_build_and_query(name, schemas, queries)
            rows.append({"n_schemas": n, "index": name, "time_ms": ms})

    df = pd.DataFrame(rows)
    out_csv = ROOT / "results" / "processed" / "query_time.csv"
    write_csv(df, out_csv)

    out_fig = ROOT / "paper" / "figures" / "fig3_query_time.png"
    save_line_plot(df, x="n_schemas", y="time_ms", group="index", out=out_fig, title="Query time vs #schemas")
    print(f"Wrote: {out_csv}")
    print(f"Wrote: {out_fig}")


if __name__ == "__main__":
    main()
