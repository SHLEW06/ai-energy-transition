# Canonical directory tree

Local raw inputs, private saved chats, untracked manuscript drafts and scratch reruns are excluded. Each result-run directory retains every original output; see the file mapping for all 992 baseline files.

```text
econ499r-ai-renewables/
├── README.md
├── CITATION.cff
├── .gitignore
├── CLAUDE.md
├── paper/
│   ├── README.md
├── presentation/
│   ├── README.md
│   ├── figure_data/
│   │   ├── georgia_generation_by_source_2015_2025.csv
│   ├── figures/
│   │   └── 14 indexed files (see mapping)
├── data/
│   ├── DATA_AUDIT.md
│   ├── DATA_DICTIONARY.md
│   ├── DATA_INDEX.md
│   ├── DATA_VALIDATION.md
│   ├── FILE_INVENTORY.csv
│   ├── INDEPENDENT_AUDIT_2026-11-04.md
│   ├── MANIFEST.csv
│   ├── README.md
│   ├── audit_2026-12-02/
│   ├── data_links.md
│   ├── documentation/
│   ├── hand_coded/
│   ├── processed/
│   ├── raw/
│   ├── raw_unused.csv
│   ├── receipts/
│   ├── sources/
│   ├── variable_registry.csv
├── code/
│   ├── README.md
│   ├── data_preparation/
│   │   └── 31 indexed files (see mapping)
│   ├── fang_replication/
│   │   ├── 04h2_fang_net_producer.R
│   │   ├── 04h3_fang_finalize.R
│   │   ├── 09a_fang_crosscheck.R
│   │   ├── 09h_fang_supplement.R
│   │   ├── 09i_fang_supplement_b.R
│   │   ├── README.md
│   │   ├── fang_extended_retest.R
│   │   ├── fang_post_hoc_followup.R
│   │   ├── fang_published_specification.R
│   │   ├── verify_fang_starting_estimates.R
│   ├── robustness_tests/
│   │   ├── 04e2_spillover_placebo.R
│   │   ├── 04e3_stretch.R
│   │   ├── 04e4_weather_check.R
│   │   ├── 04e_robustness.R
│   │   ├── README.md
│   │   ├── advanced_robustness_estimators.R
│   │   ├── measurement_error_and_quantiles.R
│   │   ├── post_hoc_outcome_families.R
│   │   ├── review_response_checks.R
│   │   ├── verify_inputs_and_epu.R
│   ├── state_panel_analysis/
│   │   └── 14 indexed files (see mapping)
│   ├── tables_and_figures/
│   │   └── 39 indexed files (see mapping)
│   ├── utilities/
│   │   ├── 09_common.R
│   │   ├── README.md
│   │   ├── load_panel.R
│   │   ├── packages.R
├── experiments/
│   ├── README.md
│   ├── advanced_robustness/
│   │   ├── README.md
│   ├── capacity_and_planned_projects/
│   │   ├── README.md
│   ├── difference_in_differences/
│   │   ├── staggered_did/
│   │   ├── triple_difference/
│   ├── electricity_demand_and_emissions/
│   │   ├── README.md
│   ├── energy_consumption/
│   │   ├── README.md
│   ├── energy_efficiency/
│   │   ├── README.md
│   ├── experiment_catalog.csv
│   ├── fang_replication/
│   │   ├── README.md
│   ├── generation_by_fuel/
│   │   ├── README.md
│   ├── georgia_case_study/
│   │   ├── README.md
│   ├── measurement_error/
│   │   ├── README.md
│   ├── mediation/
│   │   ├── README.md
│   ├── renewable_energy_transition/
│   │   ├── README.md
│   ├── robustness_and_falsification/
│   │   ├── README.md
│   ├── spatial_spillovers/
│   │   ├── README.md
│   ├── stock_market_comovement/
│   │   ├── README.md
│   ├── stock_market_event_studies/
│   │   ├── README.md
├── results/
│   ├── 2026-11-02/
│   ├── 2026-11-03/
│   ├── 2026-11-04/
│   ├── 2026-11-07/
│   ├── 2026-11-09/
│   ├── 2026-11-25/
│   ├── 2026-11-26/
│   ├── 2026-12-02/
│   ├── README.md
│   ├── main_results/
├── literature/
│   ├── README.md
│   ├── references.bib
├── replication/
│   ├── README.md
│   ├── environment/
│   │   ├── README.md
│   ├── requirements.txt
│   ├── research_companion.md
│   ├── run_all.sh
│   ├── specifications/
│   │   ├── original_experiment_register.md
│   ├── verification/
│   │   └── 25 indexed files (see mapping)
├── archive/
│   ├── README.md
│   ├── development_logs/
│   │   ├── docs/
│   │   ├── final_products_original_index.md
│   │   ├── logs/
│   │   ├── notes/
│   │   ├── outputs_original_index.md
│   │   ├── prompts/
│   ├── historical_experiments/
│   │   ├── notebooks/
│   │   ├── starter/
│   ├── preliminary_reports/
│   │   ├── README.md
│   │   ├── outputs/
```
