# Electricity Demand, Generation and Emissions

**Original identifier:** F13-B.

**Research question:** Does AI activity predict aggregate electricity outcomes?.

**Hypothesis:** Demand and emissions response.

**Ai measure:** A1; A2b/A5/A7 secondary.

**Dependent variable:** Sales; generation; prices; CO2; imports.

**Dataset and sample period:** EIA; state panel 2018–2024; row-specific.

**Estimator:** TWFE OLS and PPML.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** Some secondary level associations; no AI-specific transition.

**Methodological limitations:** Not causal; gas-price missingness; leads.

**Code:** [post_hoc_outcome_families.R](../../code/robustness_tests/post_hoc_outcome_families.R). **Results:** [f13b_results.csv](../../results/2026-12-02/final_tests/f13b_results.csv).

**Method and reproduction:** see §17.4 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part B`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
