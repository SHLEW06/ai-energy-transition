# Final results: start here

This folder holds the finished deliverables of the project (release `v1.1-final`). Everything in it is current. Older drafts are in [`../history/`](../preliminary_reports). Every result is an **association**, not a causal effect.

## Reports

| File | What it is |
|---|---|
| [`reports/ECON499R_Explained_2026-12-02.pdf`](../../results/main_results/research_explained.pdf) ([HTML](../../results/main_results/research_explained.html)) | **Main write-up.** A plain-English walkthrough of every model and result. All 969 numbers in it are traced to result files, with none failing |
| [`reports/ECON499R_FangFocus_Report_2026-12-02.pdf`](../../results/main_results/fang_replication_report.pdf) ([HTML](../../results/main_results/fang_replication_report.html)) | The Fang et al. retest (prompts 11 and 11b), with the prompt 12 corrections |
| [`reports/ECON499R_Master_Data_2026-12-02.xlsx`](../../data/processed/master_data.xlsx) | Master data workbook: the panel, a Variable Finder, sources, validation ratings and receipts |

## Key result files (they stay in `results/` because scripts and citations point there)

| File | What it is |
|---|---|
| [`../results/2026-12-02/finalize/paper_numbers.md`](../../results/2026-12-02/finalize/paper_numbers.md) | **Every number the paper cites** (584 rows), each with its source file and row. Cite from here |
| [`../results/2026-11-25/fang_focus/11_summary.md`](../../results/2026-11-25/fang_focus/11_summary.md) | Summary of the Fang-focused retest (prompts 11 and 11b), with corrections |
| [`../results/2026-12-02/finalize/12_summary.md`](../../results/2026-12-02/finalize/12_summary.md) | Response to the replication review (prompt 12) |
| [`../results/2026-12-02/final_tests/13_summary.md`](../../results/2026-12-02/final_tests/13_summary.md) | Post hoc audit tests (prompt 13): every row with its CI, q-value, lead test and MDE |
| [`../results/2026-12-02/final_tests/exports/`](../../results/2026-12-02/final_tests/exports) | CSV exports of the prompt 13 scorecard, triple difference and market event study |
| [`../EXPERIMENTS.md`](../../replication/specifications/original_experiment_register.md) | Pre-registered specifications and every deviation |

## Presentation figures

[`figures/`](../../presentation/figures) holds the 14 presentation figures. [`make_figures.py`](../../code/tables_and_figures/presentation_figures.py) draws them from `paper_numbers.md` and the Georgia extract in [`figure_data/`](../../presentation/figure_data):

```bash
python3 code/tables_and_figures/presentation_figures.py . final/figures
```

| Figure | Shows |
|---|---|
| `01_two_booms.png` | AI postings and wind + solar both rose nationally after 2018 |
| `02_maps_dc_power_vs_wind_solar.png` | Data-center share of electricity (2023) vs wind + solar gain (2018–2025), by state |
| `03_scatter_dc_power_vs_wind_solar_gain.png` | Same comparison as a scatter; Virginia gained under 8 points |
| `04_fang_replication_ladder.png` | Fang et al.'s +0.053 fades on current SEDS and a longer window |
| `05_seds_accounting_change.png` | EIA's 2023 SEDS accounting change, and how much each state's series shrank |
| `06_results_scorecard.png` | No AI measure passes both significance and the timing test |
| `07_timing_test_explained.png` | The lead test, explained |
| `08_timeline_too_early.png` | Renewables triggered by the AI boom would mostly arrive after our data end |
| `09`–`11` | Georgia: generation mix, data-center demand, and how much AI could explain |
| `12_solar_cost_2035.png` | Solar cost path to 2035 (arithmetic, not a forecast) |
| `13_ai_measure_problem.png` | No AI measure both tracks data-center power and varies each year |
| `14_why_no_effect_ranked.png` | Presentation version; it ranks the explanations, which the final text does not (see the main README, section 10) |

The headline answer and the full tables are in the main [`README.md`](../../replication/research_companion.md).
