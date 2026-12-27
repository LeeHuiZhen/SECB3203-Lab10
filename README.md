# SECB3203 Lab 10 - Visualization

Student: Lee Hui Zhen, A24CS0259

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check
    python src/make_figures.py       # writes results/*.png

## What is in this repository
- `src/plots.py` : plot_gc_histogram, plot_group_scatter, plot_qc_counts, save_figure (my code)
- `src/make_figures.py` : my script that makes the report figures into `results/`
- `data/` : synthetic qc_records.csv and expression_ml.csv
- `tests/` : visible tests and my own tests (`test_lab10_plots.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. After checking `results/group_scatter.png`, some `control` and `treated` points overlapped in the middle of the plot, so I added `alpha=0.8` to `ax.scatter` in `src/plots.py` to make overlapping points easier to see.
