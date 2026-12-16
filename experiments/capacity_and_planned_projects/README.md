# Planned and Cancelled Power Projects

**Original identifier:** F13-C.

**Research question:** Do AI measures predict power-project plans?.

**Hypothesis:** AI-period increase in renewable planning.

**Ai measure:** Lagged A1.

**Dependent variable:** New planned/cancelled MW; December planned stock.

**Dataset and sample period:** EIA-860M 2018–Oct 2026 vintages; model 2019–2024.

**Estimator:** PPML; pre-period placebo; interaction timing.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** Planned wind association present before AI period.

**Methodological limitations:** Queued Up unavailable; timing interaction p 0.237; support limits.

**Code:** [post_hoc_outcome_families.R](../../code/robustness_tests/post_hoc_outcome_families.R). **Results:** [f13c_results.csv](../../results/2026-12-02/final_tests/f13c_results.csv).

**Method and reproduction:** see §17.5; X13-6 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part C; --part C-timing`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
