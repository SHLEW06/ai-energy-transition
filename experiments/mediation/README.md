# Mediation and Economic Mechanisms

**Original identifier:** 04c / H2.

**Research question:** Do technology labor and density mediate associations?.

**Hypothesis:** H2 technology and economic-density channels.

**Ai measure:** Lagged data-center jobs per 1000.

**Dependent variable:** Tech share; density; energy outcomes.

**Dataset and sample period:** State panel 2015–2025; 50 states.

**Estimator:** TWFE mediation; Sobel and bootstrap.

**Specification status:** Originally specified with registered deviations.

**Main finding:** Channels not supported.

**Methodological limitations:** Mechanical collinearity of coupling/density; mediation not causal.

**Code:** [mediation_and_mechanisms.R](../../code/state_panel_analysis/mediation_and_mechanisms.R). **Results:** [mediation.csv](../../results/2026-11-03/h2/h2_results.csv).

**Method and reproduction:** see §6–7 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--date YYYY-MM-DD; see ordered workflow`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
