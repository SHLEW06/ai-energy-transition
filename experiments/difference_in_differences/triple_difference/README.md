# Triple-Difference Analysis

**Original identifier:** F13-D.

**Research question:** Do exposed states shift additions toward renewables vs gas?.

**Hypothesis:** Exposure × renewable × post association.

**Ai measure:** EPRI exposure; postings growth check.

**Dependent variable:** Capacity additions by fuel.

**Dataset and sample period:** EIA-860M; 2015–2025 event times; 2022 reference.

**Estimator:** PPML triple difference and event study.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** No robust AI-specific transition.

**Methodological limitations:** Exposure missingness; leads; HonestDiD sensitivity.

**Code:** [post_hoc_outcome_families.R](../../../code/robustness_tests/post_hoc_outcome_families.R). **Results:** [f13d_results.csv](../../../results/2026-12-02/final_tests/f13d_results.csv).

**Method and reproduction:** see §17.6 in the [original register](../../../replication/specifications/original_experiment_register.md) and the [execution guide](../../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part D`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
