# Measurement Error and Quantile Analysis

**Original identifier:** F13-H.

**Research question:** How much identifying variation survives controls and noise?.

**Hypothesis:** Measurement attenuation; heterogeneous outcome changes.

**Ai measure:** A1 postings; A2 jobs; classification-step variants.

**Dependent variable:** Residualized AI variance; Δ ln wind+solar.

**Dataset and sample period:** 2018–2024 core; sample-specific first differences.

**Estimator:** Attenuation arithmetic; quantile regression; 999 state-bootstrap draws.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** Postings retain 13%; jobs 51%; quantile rows yield no finding.

**Methodological limitations:** One quantile seen before registration; step-noise discrepancy X13-2.

**Code:** [measurement_error_and_quantiles.R](../../code/robustness_tests/measurement_error_and_quantiles.R). **Results:** [f13h_attenuation.csv](../../results/2026-12-02/final_tests/f13h_attenuation.csv).

**Method and reproduction:** see §17.2 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--date YYYY-MM-DD; see ordered workflow`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
