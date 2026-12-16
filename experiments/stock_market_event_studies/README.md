# Financial Market Event Studies

**Original identifier:** F13-G events.

**Research question:** How do sector prices react near four AI news dates?.

**Hypothesis:** Descriptive market reaction; not a causal confirmation.

**Ai measure:** Events 2022-11-30; 2023-05-25; 2024-09-20; 2025-01-27.

**Dependent variable:** AR day 0; CAR [0,+1] and [−1,+1].

**Dataset and sample period:** FRED/Nasdaq daily indexes; 250-day estimation ending 30 days before event.

**Estimator:** Market-model abnormal returns; BH by event/window.

**Specification status:** Post hoc (13); registered before family runs; X13-1–7 deviations retained.

**Main finding:** Event-day reproduction 84/84; sector reactions descriptive.

**Methodological limitations:** Copyright inputs; price not total returns; no causal attribution.

**Code:** [post_hoc_outcome_families.R](../../code/robustness_tests/post_hoc_outcome_families.R). **Results:** [f13g_event_study.csv](../../results/2026-12-02/final_tests/f13g_event_study.csv).

**Method and reproduction:** see §17.8; X13-3 in the [original register](../../replication/specifications/original_experiment_register.md) and the [execution guide](../../replication/README.md). Execute in an isolated workspace with a new result date. Driver arguments: `--part G`. The baseline requires the controls update after its first driver; Fang requires source-specific side tables and starting-value verification.

**Figures:** [presentation graphics](../../presentation/README.md); F13 figures and all associated sensitivities are in [the final audit output](../../results/2026-12-02/final_tests). Row-specific samples, status and notes take precedence over family summaries.
