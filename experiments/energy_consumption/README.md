# Electricity Consumption

**Original identifier:** 04b / H1 ln_ec.

**Research question:** Does AI activity predict electricity use per person?.

**Hypothesis:** H1 electricity-consumption prediction.

**Ai measure:** Lagged private 518210 jobs per 1000 workers.

**Dependent variable:** ln retail electricity sales per person.

**Dataset and sample period:** State panel 2015–2025; 50 states.

**Estimator:** TWFE; state-clustered SE.

**Specification status:** Originally specified with registered deviations.

**Main finding:** Not significant with clustered SE.

**Methodological limitations:** Proxy measurement; short panel.

**Code:** [baseline_two_way_fixed_effects.R](../../code/state_panel_analysis/baseline_two_way_fixed_effects.R). **Results:** [h1_core.csv](../../results/2026-11-02/h1/h1_core.csv).

**Method and reproduction:** see §1 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--date YYYY-MM-DD; see ordered workflow`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
