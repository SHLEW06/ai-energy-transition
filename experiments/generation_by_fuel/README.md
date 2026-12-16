# Renewable Generation and Capacity by Fuel

**Original identifier:** F13-A.

**Research question:** Which fuel-specific outcomes vary with AI?.

**Hypothesis:** Fuel-specific transition prediction.

**Ai measure:** A1 primary; A2b/A5/A7 secondary.

**Dependent variable:** Generation MWh; shares; MW additions; battery capacity.

**Dataset and sample period:** EIA-923 / EIA-860M; main 2018–2024; row-specific samples.

**Estimator:** OLS; PPML; log-OLS sensitivity.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** Secondary jobs measure predicts solar generation; no robust mix shift.

**Methodological limitations:** PPML support exclusions; leads; NAICS break.

**Code:** [post_hoc_outcome_families.R](../../code/robustness_tests/post_hoc_outcome_families.R). **Results:** [f13a_results.csv](../../results/2026-12-02/final_tests/f13a_results.csv).

**Method and reproduction:** see §17.3 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part A`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
