from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

EXPECTED = [
    ROOT / "results" / "processed" / "query_time.csv",
    ROOT / "results" / "processed" / "mrr.csv",
    ROOT / "results" / "processed" / "storage_overhead.csv",
    ROOT / "results" / "processed" / "ablation.csv",
    ROOT / "paper" / "figures" / "fig3_query_time.png",
    ROOT / "paper" / "figures" / "fig4_mrr.png",
    ROOT / "paper" / "figures" / "ablation_sem_vs_hyb.png",
    ROOT / "paper" / "tables" / "overhead_index.tex",
]

missing = [p for p in EXPECTED if not p.exists()]

if missing:
    print("ERROR: Missing expected outputs:")
    for p in missing:
        print(f" - {p}")
    sys.exit(1)

print("? All expected outputs are present.")
