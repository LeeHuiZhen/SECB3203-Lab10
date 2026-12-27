# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 10
- Student name: Lee Hui Zhen
- Matric no: A24CS0259
- Group ID: n/a
- AI level: 1
- Tools cited: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 27 December 2026, 5:05 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: review
- Prompt: "Can you check my src/plots.py and see if my four functions meet the Lab 10 requirements?"
- Output: Confirmed the four functions reuse ax properly, keep the bar chart y-axis at zero, and save figures at the requested dpi without calling plt.show().
- Verified by: Ran python -m pytest on tests/test_visible.py (4 passed) and ruff check src.
- My change: Kept my src/plots.py implementation as written.
- Used in: src/plots.py

## Entry 2

- Date: 27 December 2026, 5:15 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: hint
- Prompt: "How should I write src/make_figures.py using the Agg backend and count the pass and flagged rows in qc_records.csv?"
- Output: Advised calling matplotlib.use('Agg') before importing pyplot, filtering passed rows with (length >= 500) & (n_count <= 10), saving the three plots at 150 dpi, and closing each figure.
- Verified by: Ran python src/make_figures.py from the repo root and checked the three PNG files in results/ (6 pass, 4 flagged).
- My change: Wrote src/make_figures.py and added the Okabe-Ito colour cycle so the scatter groups are easier to tell apart.
- Used in: src/make_figures.py

## Entry 3

- Date: 27 December 2026, 5:25 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: tests-plan
- Prompt: "I wrote three tests in tests/test_lab10_plots.py for histogram, bar chart, and save_figure. What else should I test on the Axes?"
- Output: Noted that plot_group_scatter was missing and the bar test overlapped with test_visible.py. Suggested adding a figure-closing fixture, testing close counts like 950/960/955 for the zero baseline, and testing scatter labels and legend.
- Verified by: Ran python -m pytest -v and confirmed all 8 tests passed.
- My change: Added the _close_figures fixture and updated tests/test_lab10_plots.py to four tests covering all functions in src/plots.py.
- Used in: tests/test_lab10_plots.py

## Entry 4

- Date: 27 December 2026, 5:35 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: debug
- Prompt: "ruff check gave me RUF100 unused noqa E402 and RUF059 unused variable fig. How do I fix these?"
- Output: Explained that E402 is not enabled in this ruff setup so the noqa comments are unused, and suggested running ruff check --fix and renaming the unused fig to _.
- Verified by: Ran ruff check src tests/test_lab10_plots.py (All checks passed!) and re-ran python -m pytest -v (8 passed).
- My change: Removed the unused noqa comments in src/make_figures.py and tests/test_lab10_plots.py, and changed fig, ax to _, ax in the histogram test.
- Used in: src/make_figures.py, tests/test_lab10_plots.py