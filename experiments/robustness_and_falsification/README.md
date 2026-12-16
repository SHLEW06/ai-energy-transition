# Timing, Negative Controls and Multiple Testing

**Original identifier:** 04e / 11 F1–F7 / 12 / 13b.

**Research question:** Are associations robust to timing and unrelated industries?.

**Hypothesis:** A credible association should pass lead and multiplicity rules.

**Ai measure:** Multiple AI measures; pet care/distillery placebos.

**Dependent variable:** Energy outcomes and test families.

**Dataset and sample period:** State panels; row-specific samples.

**Estimator:** TWFE; leads/lags; BH; sensitivity estimators.

**Specification status:** Mixed; support rule X13-5 and global BH X13-7 post hoc.

**Main finding:** Leads and placebos undermine a specific AI reading.

**Methodological limitations:** RPS positive control fails; global BH is post hoc display.

**Code:** [04e_robustness.R](../../code/robustness_tests/04e_robustness.R). **Results:** [robustness.csv](../../results/2026-11-04/robustness/robustness.csv).

**Method and reproduction:** see §9; §15–17 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--date YYYY-MM-DD; see ordered workflow`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
