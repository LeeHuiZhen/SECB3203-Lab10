"""Lab 10 - Student tests inspecting Matplotlib Axes and saved figures."""

from pathlib import Path

import matplotlib
import pandas as pd
import pytest

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)


@pytest.fixture(autouse=True)
def _close_figures():
    yield
    plt.close("all")


def test_histogram_counts_all_values_and_reuses_axes():
    _, ax = plt.subplots()
    values = [29.1, 41.3, 45.0, 50.0, 68.5, 72.4]
    out = plot_gc_histogram(values, ax=ax)

    assert out is ax
    assert len(plt.get_fignums()) == 1
    assert "GC" in ax.get_xlabel() and "%" in ax.get_xlabel()
    assert ax.get_ylabel()
    assert ax.get_title()
    assert sum(p.get_height() for p in ax.patches) == len(values)


def test_scatter_labels_legend_and_points():
    df = pd.DataFrame(
        {
            "gene_A": [1.0, 2.0, 5.0, 6.0, 7.0],
            "gene_B": [3.0, 4.0, 1.5, 2.5, 3.5],
            "condition": ["control", "control", "treated", "treated", "treated"],
        }
    )
    ax = plot_group_scatter(df, "gene_A", "gene_B", "condition")

    assert ax.get_xlabel() == "gene_A"
    assert ax.get_ylabel() == "gene_B"
    assert ax.get_title()
    assert len(ax.collections) == 2

    legend = ax.get_legend()
    assert legend is not None
    assert {t.get_text() for t in legend.get_texts()} == {"control", "treated"}
    assert sum(len(c.get_offsets()) for c in ax.collections) == len(df)


def test_bar_chart_starts_at_zero_for_close_counts():
    counts = {"batch_1": 950, "batch_2": 960, "batch_3": 955}
    ax = plot_qc_counts(counts)

    assert [p.get_height() for p in ax.patches] == [950, 960, 955]
    assert [t.get_text() for t in ax.get_xticklabels()] == [
        "batch_1",
        "batch_2",
        "batch_3",
    ]
    assert ax.get_yscale() == "linear"
    assert ax.get_ylim()[0] == 0
    assert ax.get_ylabel()
    assert ax.get_title()


def test_save_figure_creates_folder_and_scales_dpi(tmp_path):
    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [2, 4, 6])

    low_path = save_figure(fig, str(tmp_path / "low" / "f.png"), dpi=50)
    high_path = save_figure(fig, tmp_path / "high" / "f.png", dpi=200)

    assert isinstance(low_path, Path) and low_path.exists()
    assert isinstance(high_path, Path) and high_path.exists()
    assert high_path.stat().st_size > low_path.stat().st_size