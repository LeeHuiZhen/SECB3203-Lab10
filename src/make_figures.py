"""Generate the three Lab 10 QC report figures into results/ at 150 dpi."""

import matplotlib
import pandas as pd
from cycler import cycler

OKABE = ["#0072B2", "#D55E00", "#009E73", "#E69F00"]


def main() -> None:
    """Read course CSV data and save the three report figures at 150 dpi."""
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    from plots import (
        plot_gc_histogram,
        plot_group_scatter,
        plot_qc_counts,
        save_figure,
    )

    plt.rcParams["axes.prop_cycle"] = cycler(color=OKABE)

    qc = pd.read_csv("data/qc_records.csv")
    expr = pd.read_csv("data/expression_ml.csv")

    fig, ax = plt.subplots()
    plot_gc_histogram(qc["gc_percent"], ax=ax)
    save_figure(fig, "results/gc_hist.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots()
    plot_group_scatter(expr, "gene_A", "gene_B", "condition", ax=ax)
    save_figure(fig, "results/group_scatter.png", dpi=150)
    plt.close(fig)

    passed = (qc["length"] >= 500) & (qc["n_count"] <= 10)
    counts = {
        "pass": int(passed.sum()),
        "flagged": int((~passed).sum()),
    }
    fig, ax = plt.subplots()
    plot_qc_counts(counts, ax=ax)
    save_figure(fig, "results/qc_counts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()