# Advanced Robustness and Alternative Estimators

**Original identifier:** F13-F.

**Research question:** Does estimator choice explain the main null?.

**Hypothesis:** Robustness across alternative estimators.

**Ai measure:** Multiple AI measures; Epoch treatment.

**Dependent variable:** Primary energy outcomes and H1.

**Dataset and sample period:** Row-specific panels 2015–2025 / 2018–2024.

**Estimator:** fect; synthdid; distributed lags; trends; HonestDiD; LP; bootstrap.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** Estimator changes do not establish robust AI transition.

**Methodological limitations:** fect P1–P3 FAILED for insufficient pre-periods; wild bootstrap fallback.

**Code:** [advanced_robustness_estimators.R](../../code/robustness_tests/advanced_robustness_estimators.R). **Results:** [f13f_results.csv](../../results/2026-12-02/final_tests/f13f_results.csv).

**Method and reproduction:** see §17.9 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part base/F1/F2/F3/F4/F56/F7/F8/F9/F10/collect (separate invocations)`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
