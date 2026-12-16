# Georgia Energy Mix and Attribution Arithmetic

**Original identifier:** 04f / 09 / 11 H.

**Research question:** How does Georgia contextualize state results?.

**Hypothesis:** Descriptive case and arithmetic bounds.

**Ai measure:** Jobs; load filings; AI exposure.

**Dependent variable:** Generation mix; demand; solar cost arithmetic.

**Dataset and sample period:** Georgia PSC; EIA; LBNL; row-specific years.

**Estimator:** Descriptive calculations; no new causal model.

**Specification status:** Mixed original module and subsequent registered/post hoc extensions.

**Main finding:** Cannot attribute generation change to AI in either direction.

**Methodological limitations:** Manual PSC inputs; arithmetic not forecast; attribution unavailable.

**Code:** [04f_georgia_solar.py](../../code/tables_and_figures/04f_georgia_solar.py). **Results:** [s2_georgia_implied_vs_actual.csv](../../results/2026-11-07/extend/tables/s2_georgia_implied_vs_actual.csv).

**Method and reproduction:** see §11; §14.2; §15.7 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--date YYYY-MM-DD; see ordered workflow`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
