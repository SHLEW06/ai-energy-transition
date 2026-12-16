# Spatial Spillover Analysis

**Original identifier:** 04d / H3.

**Research question:** Do neighboring AI activities correlate with energy outcomes?.

**Hypothesis:** H3 spatial spillovers.

**Ai measure:** AI and spatially lagged AI.

**Dependent variable:** Renewable share; ln_ec; ln_ee.

**Dataset and sample period:** 2015–2025; invdist 50 states and border 48.

**Estimator:** Moran I; SLX; spatial Durbin ML.

**Specification status:** Originally specified; main-spec divergence recorded.

**Main finding:** Negative indirect estimate not interpreted as robust.

**Methodological limitations:** Weight/window sensitivity; no clean main-model timing test.

**Code:** [spatial_durbin_main_specification.R](../../code/state_panel_analysis/spatial_durbin_main_specification.R). **Results:** [sdm_impacts.csv](../../results/2026-11-03/h3_mainspec/sdm_impacts.csv).

**Method and reproduction:** see §8–9 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--date YYYY-MM-DD; see ordered workflow`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
