# Staggered Difference-in-Differences

**Original identifier:** F13-E.

**Research question:** Do large-campus openings predict state energy transitions?.

**Hypothesis:** Change after first campus ≥100 MW.

**Ai measure:** Epoch first ≥100 MW campus; cohorts 2023–2025.

**Dependent variable:** Fuel shares and capacity additions.

**Dataset and sample period:** Epoch + EIA; never-treated controls; future-treated excluded.

**Estimator:** Callaway–Sant’Anna; Sun–Abraham.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** No robust transition under sensitivity checks.

**Methodological limitations:** Few post-periods; coarse state treatment; pre-trend sensitivity.

**Code:** [post_hoc_outcome_families.R](../../../code/robustness_tests/post_hoc_outcome_families.R). **Results:** [f13e_results.csv](../../../results/2026-12-02/final_tests/f13e_results.csv).

**Method and reproduction:** see §17.7 in the [original register](../../../replication/specifications/original_experiment_register.md) and the [execution guide](../../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part E`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
