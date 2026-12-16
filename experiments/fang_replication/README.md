# Replication of Fang et al. (2025)

**Original identifier:** 04h / 08 / 09a / 11 / 11b / 12.

**Research question:** Does the published positive AI-renewables coefficient reproduce?.

**Hypothesis:** Published positive association and extended retest.

**Ai measure:** AI postings; jobs; EPRI; commercial-load index.

**Dependent variable:** ln SEDS renewable consumption; wind+solar; gas.

**Dataset and sample period:** 2018–2021 archive/current SEDS; extended 2018–2024.

**Estimator:** State FE; TWFE; timing; DML.

**Specification status:** Mixed: original 04h/11; 11b/12 post hoc; see register.

**Main finding:** +0.0348 archive; −0.0188 current; −0.0479 adjusted; no robust AI-specific transition.

**Methodological limitations:** EPU/GDP differences; SEDS vintage; proxy and timing limits.

**Code:** [fang_extended_retest.R](../../code/fang_replication/fang_extended_retest.R). **Results:** [ff_results.csv](../../results/2026-11-25/fang_focus/tables/ff_results.csv).

**Method and reproduction:** see §9b; §14–16 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--date YYYY-MM-DD; see ordered workflow`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
