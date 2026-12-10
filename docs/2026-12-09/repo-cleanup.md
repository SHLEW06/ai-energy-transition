# Repo cleanup (2026-12-09)

Goal: put the final results in one easy-to-find place and keep superseded drafts somewhere else. No estimate, data file or result row changed.

## What moved (50 files; log with SHA-256: `logs/2026-12-09/phase2_moves.csv`)
- `outputs/` Dec 2 reports and workbook -> `final/reports/` (Explained PDF+HTML, FangFocus report PDF+HTML, Master_Data xlsx).
- `final_report/` -> `final/` (`figures/`, `figure_data/`, `make_figures.py`). The data path inside `make_figures.py` was updated; run it as `python3 final/make_figures.py . final/figures`.
- Older `outputs/` files (Nov reports, Nov workbooks, meeting notes, progress assessments, plain guide) -> `history/outputs/`; `outputs/old/` -> `history/outputs/old_workbooks/`; `outputs/ECON499R_csv_for_R/` -> `history/outputs/ECON499R_csv_for_R/`.

## What did not move, and why
- `results/<date>/`: append-only, and `paper_numbers.md` (584 rows) plus later scripts read it by path. New index: `results/README.md`.
- `docs/`, `logs/`, `prompts/`: dated process records in the locations CLAUDE.md prescribes; EXPERIMENTS.md and the summaries cite them by path.
- `outputs/` stays as the build folder (the report and workbook builders write there); it has a README saying where finished files go.

## New and updated files
- New: `final/README.md`, `history/README.md`, `results/README.md`, `outputs/README.md`.
- Updated paths: `README.md` (start-here note, layout tree), `CLAUDE.md` (section 2 and section 5 note), `data/DATA_AUDIT.md`, `data/DATA_INDEX.md`, `data/receipts/README.md`, `data/receipts/master_workbook.md`, and the version-history text in `code/python/master_workbook_meta.py`.
- Older dated handoffs, logs and summaries still name the old paths; they are records of their date and were not rewritten.

## Checks
- `final/make_figures.py` reruns without error into a scratch folder. All 14 figures match the committed ones in content. 13 differ slightly in anti-aliasing, while figure 04 is pixel-identical, so the committed PNGs were kept.
- Every relative link in the four READMEs resolves to a tracked file or folder.
