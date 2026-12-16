# Financial Market Co-movement

**Original identifier:** F13-G loadings.

**Research question:** Did sector semiconductor exposure change after Nov 2022?.

**Hypothesis:** Descriptive loading break.

**Ai measure:** Semiconductor returns relative to market.

**Dependent variable:** Sector returns; rolling loadings.

**Dataset and sample period:** FRED/Nasdaq 2018–2026; row-specific.

**Estimator:** Chow interaction; Newey–West 10 lags; rolling 250-day loadings.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** Utilities/Electricity/Alternative Electricity loadings change, q <0.01.

**Methodological limitations:** Audit loading definitions do not match exactly; X13-3 retained.

**Code:** [post_hoc_outcome_families.R](../../code/robustness_tests/post_hoc_outcome_families.R). **Results:** [f13g_chow.csv](../../results/2026-12-02/final_tests/f13g_chow.csv).

**Method and reproduction:** see §17.8; X13-3 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part G`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
