from __future__ import annotations
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

def save_line_plot(df: pd.DataFrame, x: str, y: str, group: str | None, out: Path, title: str) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    plt.figure()
    if group is None:
        plt.plot(df[x], df[y])
    else:
        for g, sub in df.groupby(group):
            plt.plot(sub[x], sub[y], label=str(g))
        plt.legend()
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(out, dpi=200)
    plt.close()
