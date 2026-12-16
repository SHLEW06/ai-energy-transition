# Preserved research companion

This is the former detailed landing page, with path references updated. Its historical status statements and claims of previous validation describe the original release; current reorganization checks are in [the verification report](verification/REPORT.md). Use [the replication guide](README.md) for execution safeguards.

# Artificial Intelligence and Renewable Energy in U.S. States, 2015–2025

**ECON 499R · Emory University · Fall 2026**
Shunji Lewandowski (modeling) and Alexander Hendricks (data and finance) · Advisor: Prof. Fohlin

> **Every result here is an association.** Nothing in this repository shows that AI causes a change in energy use or renewable energy. Where the text says "effect", read "estimated association".

**Status: final (release [`v1.1-final`](https://github.com/SHLEW06/econ499r-ai-renewables/releases/tag/v1.1-final), 2026-12-03).** `v1.0-final` (2026-12-02) answers an external replication review (prompt 12; [`12_summary.md`](../results/2026-12-02/finalize/12_summary.md)). `v1.1-final` adds the post hoc tests that answer the Dec 2 audit (prompt 13; [`13_summary.md`](../results/2026-12-02/final_tests/13_summary.md)). Those tests change no conclusion. Every number below is copied from a committed result file. Most are indexed in [`paper_numbers.md`](../results/2026-12-02/finalize/paper_numbers.md) (584 rows, each with its source file and row), and the README cites them as "row *n*".

> **Start here:** the final reports, workbook and figures are in [`final/`](../results/main_results) (index: [`final/README.md`](../archive/development_logs/final_products_original_index.md)). Older drafts are in [`history/`](../archive/preliminary_reports). Model output by run date is in [`results/`](../results), with an index that marks which folders are current: [`results/README.md`](../results/README.md).

---

## Contents

1. [Summary](#1-summary)
2. [The question and the two papers we test](#2-the-question-and-the-two-papers-we-test)
3. [Data](#3-data)
4. [Methods and equations](#4-methods-and-equations)
5. [Results: the Zhang et al. hypotheses (H1–H3)](#5-results-the-zhang-et-al-hypotheses-h1h3)
6. [Results: the Fang et al. replication](#6-results-the-fang-et-al-replication)
7. [Results: the Fang-focused retest (prompts 11 and 11b)](#7-results-the-fang-focused-retest-prompts-11-and-11b)
8. [Results: post hoc checks after review (prompts 12 and 13)](#8-results-post-hoc-checks-after-review-prompts-12-and-13)
9. [Georgia case study and side analyses](#9-georgia-case-study-and-side-analyses)
10. [Interpretation: why we cannot detect an association](#10-interpretation-why-we-cannot-detect-an-association)
11. [Limitations](#11-limitations)
12. [Repository layout](#12-repository-layout)
13. [Getting started](#13-getting-started)
14. [Reproducing the results](#14-reproducing-the-results)
15. [Auditing](#15-auditing)
16. [Pre-registration and deviations](#16-pre-registration-and-deviations)
17. [Data sources](#17-data-sources)
18. [What is not in this repository, and why](#18-what-is-not-in-this-repository-and-why)
19. [References](#19-references)

---

## 1. Summary

**Question.** Do U.S. states where AI-related activity grows faster use more renewable energy?

**Answer.**
- **The Fang et al. replication.** Fang, Lee and Li (2025) report that states with more AI job postings consumed more renewable energy in 2018–2021 (+0.0531). Their positive association needs two things at once: no year effects, and the 2018–2021 window on EIA's June 2023 SEDS release. On that release we get +0.0348 (p 0.057), about two-thirds of their number. On current SEDS the same model gives −0.019 (p 0.317). Extended to 2018–2024 it gives −0.025 (p 0.048), and that lead is as large as the lag.
- **The main result.** We tried five AI measures: job postings, data-center jobs, EPRI's data-center electricity share, a commercial-load index and a tool index. None shows a robust association with wind and solar generation, total renewable energy use or gas generation once year effects and timing are handled. Future AI "predicts" renewables as well as past AI does. Unrelated industries (pet care, distilleries) also "predict" renewables in the same models.
- **The Zhang et al. hypotheses** (H1 direct, H2 mediation, H3 spatial spillover) are not supported on U.S. states.
- **The post hoc tests.** Prompt 13 ran 299 tests across new outcomes and designs. They leave 6 family-level findings, and none of them is a shift toward renewables specific to the AI period.
- **How to read it.** This is a null for 2015–2024 with weak AI proxies and a short window after the boom. It is not proof that AI has no effect. In the paper's words, we "cannot detect a state-level association through 2024".

![Fang et al.'s positive result fades with current data or a longer window](../presentation/figures/04_fang_replication_ladder.png)

![No AI measure passes both checks](../presentation/figures/06_results_scorecard.png)

---

## 2. The question and the two papers we test

| | Fang, Lee and Li (2025) | Zhang, Ji, Dou and Hao (2026) |
|---|---|---|
| Journal | *Renewable Energy* 246, 122969 | *Applied Economics* 58(32), 6495–6513 |
| Units | 50 U.S. states + DC, 2018–2021 (N = 204) | 261 Chinese cities |
| AI measure | ln AI job postings (Stanford AI Index) | City AI index |
| Outcome | ln renewable energy consumption (EIA SEDS) | Energy use, efficiency, energy mix |
| Design | State fixed effects only, conventional SEs, controls in logs | Two-way FE, mediation, spatial Durbin |
| Claim | AI is positively associated with renewable energy use, especially under high policy uncertainty | AI goes with lower energy use, higher efficiency and a cleaner mix ("blessing"), with channels through tech labor and economic density, and spatial spillovers |

The project ran in stages, each pre-registered in [`EXPERIMENTS.md`](specifications/original_experiment_register.md) before its models ran:

```mermaid
timeline
    title Project stages (all dates 2026)
    Nov 1-2 : Data audit, panel build, validation (Phase 2)
            : Methods spec and R environment (Phase 4a)
    Nov 2-4 : Zhang H1 TWFE (4b), H2 mediation (4c), H3 spatial (4d)
            : Robustness, placebos, stretch, Georgia solar (4e-4f)
            : Fang replication (4h)
    Nov 7-9 : Extensions - by fuel type, impact outcomes, national drivers, Fang supplement
    Nov 25-26 : Fang-focused retest (prompt 11) and follow-up (11b)
    Dec 2   : Response to replication review (prompt 12), tag v1.0-final
            : Post hoc audit tests (prompt 13, 13b)
    Dec 3   : Tag v1.1-final
```

---

## 3. Data

### 3.1 The panel

The main panel is `data/out/state_panel_2015_2025.csv`: **561 rows (51 areas × 11 years, 2015–2025) × 80 columns**. It is built by `code/data_preparation/build_panel.py`. The Zhang tests use the 50 states (DC dropped), so N = 550. The Fang-focused panel `data/ff_panel.csv` (51 areas × 2015–2025) adds the prompt 11 variables. The prompt 13 data come from `build_final_tests_data.py` and `build_f13_epoch_treatment.py` (`data/f13_*.csv`). Every variable, with source, formula, coverage, validation rating and limits, is listed in [`data/variable_registry.csv`](../data/variable_registry.csv) and [`data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md).

```mermaid
flowchart LR
    R["data/raw/ (read-only downloads)"] --> P["build_panel.py and side-table builders"]
    P --> S["state_panel_2015_2025.csv (561 x 80)"]
    P --> F["fang_panel.csv, ff_panel.csv, f13_*.csv"]
    P --> W["W_border_binary.csv, W_inverse_distance_rowstd.csv"]
    S --> L["code/utilities/load_panel.R"]
    F --> L
    W --> L
    L --> M["R drivers: 04b-04h, 09, 11, 12, 13"]
    M --> RES["results/DATE/ (append-only CSVs, method tag + status)"]
    RES --> PN["paper_numbers.py -> paper_numbers.md (584 rows)"]
    RES --> FIG["final/ (reports, workbook, figures from code/tables_and_figures/presentation_figures.py)"]
```

**Validation** ([`data/DATA_VALIDATION.md`](../data/DATA_VALIDATION.md)): 0 red, 3 yellow (`co2_per_mwh_t`, `seds_mmbtu_pc` and `hma`, all for 2025 gaps only), 17 green. In prompt 13, all 91 of 91 panel cells checked against the raw QCEW and EIA files match (`verify.csv`).

### 3.2 Outcomes

| Variable | Definition | Source | Used in |
|---|---|---|---|
| `ln_ec` | ln(retail electricity sales per person) | EIA-861, BEA population | H1 |
| `ln_ee` | ln(real GDP per MWh of retail sales), energy efficiency | BEA SAGDP9 (chained 2017 dollars), EIA-861 | H1 |
| `renew_share` | renewable generation / total in-state generation (utility-scale) | EIA net generation by state | H1, H3 |
| `new_renew_mw` | change in renewable nameplate capacity from the prior year | EIA-860 | H1 extras |
| `solar_share`, `wind_share`, `coal_share`, `co2_per_mwh_t`, `fossil_to_renew` | shares and intensity | EIA | H1 extras |
| Y1 `ln ET` | ln total renewable energy consumption (SEDS RETCB, Btu) | EIA SEDS (current; June 2023 archive) | Fang tests, P2 |
| Y2 | ln(wind + solar + geothermal consumption, SEDS) | EIA SEDS | prompt 11 |
| Y3 | ln(wind + solar generation, MWh) | EIA state generation | P1 |
| Y5 | ln(natural gas generation, MWh) | EIA state generation | P3 |
| Y6 | coal capacity retired (MW); delayed coal retirements | EIA-860 (2017–2025 vintages) | prompt 11 side rows |
| By fuel (F13-A) | share, generation MWh, MW added, for wind, solar, hydro, biomass, geothermal; cumulative battery MW and battery MW added | EIA-923 / EIA-860M | prompt 13 |
| Energy as a whole (F13-B) | sales per person, total generation, gas generation, gas and coal shares, retail prices, power-sector CO₂, net imports | EIA-861, EIA, EPA | prompt 13 |
| Leading indicators (F13-C) | newly planned MW, newly cancelled MW, planned stock (December) by fuel | EIA-860M monthly archive, Jan 2018–Oct 2026 (105 files) | prompt 13 |

### 3.3 AI measures

| Code | Measure | Source | What it actually tracks |
|---|---|---|---|
| `ai_dc_per1000` | private data-center jobs per 1,000 workers (NAICS 518210) | BLS QCEW | All data processing and hosting. Used in the Zhang tests |
| **A1** | ln AI job postings | Stanford AI Index (Burning Glass → Lightcast) | AI use and talent (Spearman 0.60 with the Anthropic Usage Index), not power. Editions break in 2019 and 2022 |
| **A2** | ln private data-center jobs | BLS QCEW 518210 | Data-center size (0.62 with EPRI MWh). A2a, A2b and A2c are NAICS-2022 variants (2022 dropped / 2022 jump removed / campus-county jobs) |
| A3 | ln commercial electricity sales | EIA-861 | Commercial load (0.60 with EPRI MWh) |
| A4 | ln commercial − ln residential sales | EIA-861 | Commercial vs residential load |
| **A5** | EPRI 2023 data-center share of state electricity (%) × 1[year ≥ 2023] | EPRI (2024) *Powering Intelligence*, Table A1 | The only measure that tracks data-center power, but it is one snapshot |
| A6 | Tool index: PC1 of z(A1), z(postings per 1,000 workers) | derived | AI use (0.69 with Anthropic usage) |
| **A7** | "Power index": PC1 of z(DC jobs per 1,000), z(commercial sales per person), z(A4) | derived | **Commercial load, not data centers.** It loads −0.079 on DC jobs and +0.707 and +0.703 on the commercial terms, and correlates 0.16 with EPRI MWh (X7). We call it a commercial-load index |

![The AI-measure problem: nothing both tracks data-center power and changes every year](../presentation/figures/13_ai_measure_problem.png)

### 3.4 Controls

| Set | Contents |
|---|---|
| **ctrl4** (Zhang baseline) | ln real GDP per person, manufacturing share of GDP, retail price (¢/kWh), population growth. ctrl5 adds `tech_share` as one sensitivity row |
| **CF** (Fang's controls) | ln EPU (Baker–Davis–Levy composite state index, annual mean), ln energy price (SEDS TETCD), ln real GDP (chained 2017 dollars), ln population, ln EDU (bachelor's degrees per 1,000, NCSES) |
| **DRV** (09d drivers) | LBNL RPS/CES target; solar capacity factor × solar LCOE; wind capacity factor × wind LCOE; solar CF × ITC; wind CF × PTC; 2015 gas share × Henry Hub price |
| **D3** weather | ln HDD, ln CDD, PDSI (NOAA nClimDiv, 48 contiguous states) |
| D4 / `lnGasP_fix` | ln gas price to power plants (EIA; withheld cells filled by census division in prompt 13) |
| D6 / `dc_incentive` | data-center sales-tax exemption in force (hand-coded, `data/hand_coded/dc_incentives_coded.csv`) |
| D7 | restructured (retail choice) state × (year − 2018) |
| **ALL-13** | CF + DRV + D3 + `lnGasP_fix` + D7 (48 areas). Main set in prompt 13 |

### 3.5 Measurement caveats that matter for the results

- **The SEDS accounting change (Oct 2023).** EIA moved wind, solar, hydro and geothermal from fossil-fuel-equivalent heat rates (8,767–9,314 Btu/kWh over 2015–2021) to captured energy (3,412 Btu/kWh). Those components shrank 61–63%, while biomass and biofuels did not change. States differ in fuel mix, so each state's series shrank by a different amount (3% to 58% in 2021). That is why the change moves a slope in a log model; a uniform rescaling would drop out. Notice: https://www.eia.gov/state/seds/seds-change/index.php.

  ![Why Fang et al.'s number moved: EIA changed how it counts wind, solar and hydro](../presentation/figures/05_seds_accounting_change.png)

- **NAICS 518210 counts all data processing and hosting**, not AI compute. Georgia ranks 2nd, above Virginia, which likely reflects colocation and cloud hosting.
- **Government jobs are excluded.** The AI measure counts private jobs only (team decision, `replication/specifications/original_experiment_register.md` §0 item 24). Including government jobs changes no result.
- **AI postings have edition breaks.** Each year from 2022 to 2025 comes from a different AI Index edition. Year effects absorb only shifts that hit all states proportionally ([`data/receipts/ai_index.md`](../data/receipts/ai_index.md)).
- **There is little within-state variation.** The within-state SD of `ai_dc_per1000` is about 0.52 jobs per 1,000 workers, so estimates are imprecise.
- **Data end in 2024.** SEDS, CO₂, EDU and energy price end in 2024. BLS suppresses 518210 for AK, ND, SD and WY in 2025.
- **Renewable share is utility-scale only.** Rooftop solar is not in EIA's state generation file.
- **One artifact in `new_renew_mw`.** Gavins Point (132.3 MW of hydro) moves between NE and SD in EIA's file in 2016 and 2018. Holding it in NE changes nothing (71.0 vs 70.8 MW).

---

## 4. Methods and equations

All models are estimated in R 4.6.2 with `fixest` unless stated, with standard errors clustered by state. Subscripts: *i* is the state, *t* the year, *s* the state and *f* the fuel.

### 4.1 Zhang test

**H1: two-way fixed effects (TWFE)** (`code/R/04b_step1_twfe*.R`):

$$Y_{it} = \alpha_1\,\mathrm{AI}_{i,t-1} + X_{it}'\beta + \mu_i + \lambda_t + \varepsilon_{it}$$

- $Y$ is `ln_ec`, `ln_ee` or `renew_share`; AI is `ai_dc_per1000` at t−1; $X$ is ctrl4.
- The sample is 50 states, 2015–2025 (N = 550). Outcomes and AI are winsorized at the 1st and 99th percentiles.
- Driscoll–Kraay SEs are a sensitivity only (T = 11).

**Nonlinearity** adds $\alpha_2\,\mathrm{AI}^2_{i,t-1}$, with the turning point $-\hat\alpha_1/(2\hat\alpha_2)$. Lind–Mehlum test: the slope $\alpha_1 + 2\alpha_2\,\mathrm{AI}$ must be one-sided significant, with opposite signs, at both $x_{\min} = 0.26$ and $x_{\max} = 5.65$.

**Heterogeneity** adds $\gamma_1(\mathrm{AI}_{i,t-1} \times D_i)$ for $D_i$ ∈ {net exporter, above-median price, South}, with both terms mean-centered.

**Dynamics:** $\sum_{k=1}^{3}\alpha_k\,\mathrm{AI}_{i,t-k}$, with a delta-method SE for the sum, and a long difference $\Delta Y_{i,2015\to2025}$ on $\Delta \mathrm{AI}_{i,2014\to2024}$.

**H2: mediation** (Baron–Kenny, `04c_step2_mediation.R`):

$$Y_{it} = c_1\,\mathrm{AI}_{i,t-1} + X'\beta + \mu_i + \lambda_t, \qquad M_{it} = a_1\,\mathrm{AI}_{i,t-1} + X'\beta + \mu_i + \lambda_t, \qquad Y_{it} = c_1'\,\mathrm{AI}_{i,t-1} + b_1 M_{it} + X'\beta + \mu_i + \lambda_t$$

- The mediators are `tech_share` (NAICS 5415 share of employment; the main version), HMA (the memo version: an AI × tech coupling index; Zhang et al.'s eq. 2 is $HMA=\sqrt{UV}$) and `ln_ea` (H2b, nonfarm GDP per square mile).
- The indirect effect $a_1 b_1$ gets a Sobel test and a 999-draw state-cluster bootstrap (seed 42).

**H3: spatial** (`04d_step3_spatial.R`, `04d2_sdm_mainspec.R`; `SDPDmod`, cross-checked with `splm`).

Moran's I by year:

$$I_t = \frac{n}{\sum_{i}\sum_{j} w_{ij}} \cdot \frac{\sum_{i}\sum_{j} w_{ij}(y_{it}-\bar y_t)(y_{jt}-\bar y_t)}{\sum_i (y_{it}-\bar y_t)^2}$$

SLX:

$$Y_{it} = \alpha_1\,\mathrm{AI}_{i,t-1} + \theta_1 (W\mathrm{AI}_{t-1})_i + X'\beta + \mu_i + \lambda_t + \varepsilon_{it}$$

Spatial Durbin model (main):

$$Y_{it} = \rho (W Y_t)_i + \alpha_1\,\mathrm{AI}_{i,t-1} + \theta_1 (W\mathrm{AI}_{t-1})_i + X'\beta + \mu_i + \lambda_t + \varepsilon_{it}$$

The SDM impacts come from $S(W) = (I_n-\rho W)^{-1}(\alpha_1 I_n + \theta_1 W)$:

- direct = $n^{-1}\,\mathrm{tr}\,S$
- total = $n^{-1}\,\mathbf{1}'S\,\mathbf{1}$
- indirect (spillover) = total − direct

The main specification uses the row-standardized inverse-distance W on all 50 states (invdist-50), with `LYtrans = FALSE`, because `LYtrans = TRUE` with demeaning gives ρ = 1.406 (§0 items 15–16). The border-contiguity W (48 states) is a check.

### 4.2 Fang replication

**Fang et al.'s equation 2** (`04h_fang_test.R`, `11a_step0.R`), with every variable in logs and state FE only:

$$\ln ET_{it} = \beta_0 + \beta_1 \ln AI_{it} + \beta_2 \ln EPU_{it} + \sum_k \beta_k \ln CV_{kit} + \alpha_i + \varepsilon_{it}$$

**The bridge.** One step at a time, we move from Fang et al.'s spec to ours:

1. add a linear trend;
2. replace the trend with year FE;
3. use $\ln AI_{i,t-1}$;
4. cluster by state;
5. extend the sample;
6. drop DC.

**Old-basis rebuild of SEDS (F23).** Only the electricity parts of wind, solar, hydro and geothermal are converted:

$$RE^{old}_{it} = RE^{cur}_{it} + (k_t - 1)\cdot E^{wshg}_{it}, \qquad k_t = \frac{HR_t}{3{,}412} \in [2.57, 2.73]$$

Here $HR_t$ is EIA's fossil-fueled plant heat rate and $E^{wshg}$ is the captured-energy Btu from wind, solar, hydro and geothermal electricity.

**Share of the gap explained by the accounting change:** $(0.0137-(-0.0188))/(0.0348-(-0.0188)) = 61\%$.

### 4.3 Fang-focused retest (prompt 11)

**Main model** (P1–P3, `11b_fang_focus.R`):

$$Y_{it} = \beta\,A_{i,t-1} + X_{it}'\gamma + \mu_i + \lambda_t + \varepsilon_{it}, \qquad t \in 2018\ldots2024$$

The control set is "all controls" (CF + DRV + D3 + D4 + D6 + D7), and SEs are clustered by state.

- P1: A7 → Y3
- P2: A7 → Y1
- P3: A7 → Y5

**Decision rule (used from prompt 09 on).** A **finding** needs both of these:

1. **Benjamini–Hochberg q < 0.10 within its family.** With ordered p-values $p_{(1)}\le\dots\le p_{(m)}$, $q_{(k)} = \min_{j\ge k}\min\{1,\; m\,p_{(j)}/j\}$.
2. **The lead rule.** Re-estimate with $A_{i,t+1}$ in place of $A_{i,t-1}$ on the same sample. The row passes only if $|\hat\beta_{lead}| < 0.5\,|\hat\beta_{lag}|$ **and** $p_{lead} \ge 0.10$. Future AI cannot cause past renewables, so a lead as strong as the lag points to selection or shared trends.

![The timing test: the future can't cause the past](../presentation/figures/07_timing_test_explained.png)

**Double machine learning** (G3; `code/tables_and_figures/11_dml.py`, `DoubleML` 0.11.4). This is a partially linear model on first differences (Clarke and Polselli):

$$\Delta Y_{it} = \theta\,\Delta A_{i,t-1} + g(\Delta X_{it}, \Delta X_{i,t-1}, \tau_t) + \zeta_{it}, \qquad \Delta A_{i,t-1} = m(\Delta X_{it}, \Delta X_{i,t-1}, \tau_t) + v_{it}$$

- Folds: 5, grouped by state (seed 20261125), 5 repetitions with median aggregation.
- Learners: lasso, random forest, gradient boosting, and a stacked ensemble.

**Oster (2019) δ** (G4). $R_{\max} = 1.3\,\tilde R$, with within-R² measured after the state and year FE. The bias-adjusted coefficient is

$$\beta^* \approx \tilde\beta - \delta\,(\dot\beta - \tilde\beta)\,\frac{R_{\max}-\tilde R}{\tilde R - \dot R}$$

**Minimum detectable effect** (X17). With 80% power and 5% two-sided, $\mathrm{MDE} = 2.8 \times SE$, where $SE = (\text{CI width})/3.92$.

**Placebos.** In the same specification, ln pet-care employment (NAICS 812910) and ln distillery employment (NAICS 312140) replace A7.

**RPS positive control.** Regress ln wind and ln(wind + solar) on RPS target lags 0–5, with state and year FE. The benchmark is Deschenes, Malloy and McDonald (2023): renewable portfolio standards raise wind, mostly about five years later.

### 4.4 Post hoc tests (prompt 13)

**Poisson pseudo-maximum likelihood (PPML)** is used for level outcomes with zeros (MW added, generation MWh, planned MW):

$$E[Y_{it}\mid\cdot] = \exp(\beta A_{i,t-1} + X_{it}'\gamma + \mu_i + \lambda_t)$$

Here β is a semi-elasticity. Shares and logs use OLS.

**Triple difference by fuel** (F13-D):

$$Y_{sft} = \theta\,(\mathrm{Exposure}_s \times \mathrm{Post}_t \times \mathrm{Renewable}_f) + \mu_{st} + \lambda_{sf} + \tau_{ft} + \varepsilon_{sft}, \qquad \mathrm{Post}_t = 1[t \ge 2023]$$

The exposure is the EPRI 2023 share; postings growth 2018–2021 is a check.

**Staggered DiD** (F13-E). Callaway–Sant'Anna $ATT(g,t)$ and Sun–Abraham, with cohorts defined by each state's first year with an Epoch AI campus of 100 MW or more. HonestDiD relative-magnitude bounds are added on top.

**Attenuation** (F13-H, Wooldridge eq. 9.36). Let $r^*$ be AI after state FE, year FE and CF, and let *within* be the variance of AI after state FE. With classical noise equal to a share *p* of the within variance,

$$\lambda(p) = \max\!\left(0,\; 1 - \frac{p\cdot \mathrm{Var}_{within}}{\mathrm{Var}(r^*)}\right)$$

$\mathrm{MDE}/\lambda$ is the effect size a test this noisy could miss.

**Also run:**
- quantile regressions on yearly changes (τ = 0.25, 0.5, 0.75; state-cluster bootstrap);
- fect (interactive FE);
- synthetic DiD for GA and VA;
- CCE (Pesaran);
- negative-control industries;
- division × year and RTO × year FE;
- local projections (h = 0…5);
- Bayesian partial pooling (brms);
- Conley SEs (500 and 1,000 km) and a wild cluster bootstrap;
- market event studies and Chow tests on Nasdaq sector indexes (F13-G, descriptive).

**Support rule (X13-5, 13b).** A PPML row with fewer than 10 states or 30 nonzero observations, or one that did not converge, is "insufficient support" and cannot be a finding.

![Prompt 13 methods: which dataset feeds which variable and which test family](../results/2026-12-02/final_tests/figures/f13_methods_diagram.png)

---

## 5. Results: the Zhang et al. hypotheses (H1–H3)

### 5.1 H1: direct association (ctrl4, 50 states, 2015–2025, N = 550, clustered by state)

| Outcome | Coefficient on AI(t−1) | 95% CI | p (cluster) | p (Driscoll–Kraay, sensitivity) | Reading |
|---|---:|---|---:|---:|---|
| `ln_ec` | −0.0016 | [−0.0136, +0.0105] | 0.795 | 0.246 | null |
| `ln_ee` | +0.0022 | [−0.0095, +0.0139] | 0.707 | 0.036 | null under clustering |
| `renew_share` | −0.0101 | [−0.0223, +0.0020] | 0.100 | 0.001 | negative, borderline; fails the lead rule |
| `new_renew_mw` | +70.8 MW | SE 32.3 | 0.033 | — | not robust to scaling; lead also positive |
| `solar_share` | −0.0001 | | 0.984 | | null |
| `wind_share` | −0.0084 | | 0.213 | | null |
| `coal_share` (falsification) | +0.0020 | | 0.793 | | null (passes) |
| `co2_per_mwh_t` | +0.0025 | | 0.689 | | null |
| `fossil_to_renew` | +0.997 | | 0.114 | | wrong sign, null |

**Robustness of `new_renew_mw`.** It is significant per state in raw MW only. Scaled per unit of capacity p is 0.616, and per person p is 0.212. Leave-one-state-out keeps it in [+54, +87].

**The timing test for `renew_share`** (rows 4–6):
- AI(t+1) alone: −0.0197 (p 0.006).
- With both in one model, the lag is +0.0015 (p 0.827) and the lead −0.0210 (p 0.007).
- So the negative association reflects where and when data-center jobs grow (reverse timing or selection), not AI lowering the renewable share.

![H1 estimates per one within-state SD of AI](../results/2026-11-07/paper/figures/fig_h1_coefficients.png)

**Other H1 checks:**
- **Nonlinearity:** all 8 Lind–Mehlum tests fail (the p-values on the squared term range from 0.234 to 0.864).
- **Long difference:** null for every outcome.
- **Heterogeneity** (exploratory, 1 of 9 tests): AI × high price on `renew_share`, γ₁ = +0.032 (p 0.003). The slope is −0.027 (p < 0.001) in low-price states and +0.005 (p 0.54) in high-price states.
- **Robustness:** none of these changes a result: the RPS control, all-ownership AI, dropping 2020, dropping AK/HI, dropping VA, Conley SEs, or the NOAA weather check on `ln_ec` (AI −0.0021, p 0.711).

### 5.2 H2: mediation (ctrl4, clustered)

| Mediator | Outcome | a₁ (AI → M) | p(a₁) | Indirect a₁b₁ | Sobel p | Bootstrap 95% CI |
|---|---|---:|---:|---:|---:|---|
| `tech_share` (main) | `ln_ec` | −0.000157 | 0.454 | +0.000608 | 0.536 | [−0.0020, +0.0032] |
| `tech_share` | `ln_ee` | −0.000157 | 0.454 | −0.000943 | 0.501 | [−0.0044, +0.0025] |
| `tech_share` | `renew_share` | −0.000157 | 0.454 | +0.000185 | 0.823 | [−0.0019, +0.0044] |
| HMA (memo; a₁ mechanical) | `renew_share` | +0.042 | <0.001 | −0.005613 | 0.409 | [−0.0217, +0.0066] |
| `ln_ea` (H2b) | `ln_ec` | −0.003362 | 0.296 | +0.001120 | 0.332 | [−0.0008, +0.0051] |
| `ln_ea` | `ln_ee` | −0.003362 | 0.296 | −0.001355 | 0.322 | [−0.0058, +0.0010] |
| `ln_ea` | `renew_share` | −0.003362 | 0.296 | +0.000855 | 0.430 | [−0.0009, +0.0050] |

All 9 Sobel p-values fall between 0.322 and 0.991, and all 9 bootstrap CIs span zero. There are two structural problems:
- The coupling index is built from AI, so it is collinear with AI by construction.
- Density is absorbed by GDP per person, population and state FE by accounting identity (within-state r = 0.943).

**H2 is not supported and belongs in an appendix line.**

![H2 indirect effects: all CIs span zero](../results/2026-11-03/figures/h2_indirect_summary.png)

### 5.3 H3: spatial spillovers (main spec: SDM, invdist-50, N = 550)

| Quantity, `renew_share` | Estimate | 95% CI | p |
|---|---:|---|---:|
| Moran's I by year, invdist-50 | 0.094 to 0.157 | | ≤ 0.002 in every year |
| Residual Moran's I after two-way FE | 0.02 to 0.11 | | < 0.05 in 10 of 11 years |
| SLX: own AI β | −0.014 | | 0.014 |
| SLX: neighbors' AI θ | −0.055 | | 0.117 |
| SDM ρ | +0.617 | [+0.470, +0.764] | |
| SDM own AI β / neighbors' AI θ | −0.0128 / −0.0549 | [−0.020, −0.006] / [−0.103, −0.007] | <0.001 / 0.025 |
| SDM direct | −0.0155 | [−0.0242, −0.0073] | <0.001 |
| **SDM indirect (spillover)** | **−0.1613** | [−0.3438, −0.0348] | **0.035** |
| SDM total | −0.1768 | [−0.3627, −0.0456] | 0.026 |
| SDM indirect, 2015–2023, W·AI(t−1) (invdist / border) | −0.0822 / −0.0276 | | 0.986 / 0.565 |
| SLX timing, border W: neighbors' past / future AI | +0.0098 / **−0.0406** | | 0.583 / **0.027** |
| SLX timing, invdist W: neighbors' past / future AI | −0.0105 / −0.0063 | | 0.760 / 0.868 |

`ln_ec` and `ln_ee` show no spillover. The splm cross-check matches β and θ to 5 decimal places.

**Reading:** the inverse-distance SDM spillover (−0.161, p 0.035) is not robust across weight matrices and windows, and a clean timing test for it is not available, so we do not interpret it. **H3 is not supported.**

![Moran's I for renewable share by year](../results/2026-11-03/figures/h3_moran_time_renew_share.png)

![The spillover under the timing test](../results/2026-11-07/paper/figures/fig_spillover_placebo.png)

---

## 6. Results: the Fang et al. replication

### 6.1 The replication ladder (ln renewable energy use on ln AI postings)

| Step | Estimate | 95% CI / p | N | Row |
|---|---:|---|---:|---:|
| Fang et al. (2025) Table 2 col. 6, as published | **+0.0531** | p < 0.01 | 204 | 13 |
| Our rerun, June 2023 SEDS (Step 0) | **+0.0348** | [−0.0011, +0.0706]; p 0.057 | 204 | 16 |
| June 2023 SEDS + linear trend | −0.0419 | p 0.121 | 204 | 18 |
| Old accounting rebuilt year by year ($k_t$) | +0.0137 | p 0.500 | 204 | 204 |
| Old accounting, single k = 2.6 | +0.0216 | p 0.287 | 204 | 205 |
| **Current SEDS** | **−0.0188** | [−0.0558, +0.0182]; p 0.317 | 204 | 17 |
| Current SEDS, 2018–2024 | **−0.0252** | [−0.0502, −0.0002]; p 0.048 | 357 | 20 |
| + year FE in place of trend | −0.0595 | p 0.002 | 357 | 21 |
| + AI(t−1), clustered by state | −0.0496 | [−0.1078, +0.0087]; p 0.094 | 306 | 22 |
| Lead in place of lag (fails the lead rule) | −0.0526 | p 0.142 | 306 | 23 |
| **Our final spec**, postings(t−1), 50 states, 2019–2024 | **−0.0479** | [−0.1068, +0.0110]; p 0.109 | 300 | 14 |
| **Our final spec**, data-center jobs(t−1), 2015–2024 | **−0.0567** | [−0.1460, +0.0325]; p 0.208 | 500 | 15 |
| Pet-care employment in place of AI (placebo, June 2023 SEDS) | **+0.298** | p 0.003 | 202 | 19 |

- **The accounting change explains 61% of the gap** between current SEDS and June 2023 SEDS. The other 39% comes from later revisions.
- **Our AI series matches Fang et al.'s Table A1.** Two inputs differ:
  - our ln EPU mean is 5.38 against their 6.09;
  - our GDP is in chained 2017 dollars, theirs in chained 2012 dollars.
- **Columns 1–2 on June 2023 SEDS** come within 0.002–0.008 of the published values. On the archived basis, Fang et al.'s numbers fall inside our 95% CIs in all six columns.

### 6.2 Does EPU explain the remaining 0.0183 gap? (prompt 12; 2018–2021, N = 204)

| Version (June 2023 SEDS) | Estimate | p | Gap closed |
|---|---:|---:|---:|
| As run (composite EPU) | 0.0348 | 0.057 | 0% |
| Without ln EPU | 0.0320 | 0.052 | −15% |
| State EPU in place of composite | 0.0304 | 0.096 | −24% |
| National EPU in place of composite | 0.0370 | 0.038 | +12% |
| State + national EPU | 0.0314 | 0.084 | −18% |
| Composite EPU as annual median / December value / mean of monthly logs (prompt 13) | 0.0360 / 0.0364 / 0.0378 | | |
| GDP in chained 2012 dollars | not run (archived BEA file not provided) | | |

No EPU choice closes the gap, and on current SEDS every version stays negative (−0.020 to −0.039).

**Other Fang items** (exploratory, no multiplicity correction):
- **EPU moderation.** AI × EPU is positive in Fang et al.'s spec (state EPU: 0.0193, p 0.002; Fang 0.0160) and null under two-way FE.
- **Subgroups.** Their subgroup pattern does not reproduce.
- **Net-producer split.** Our rule gives 120 net-producer state-years against Fang et al.'s 76; alternative definitions give 40 and 104.

### 6.3 Fang et al.'s spec extended to 2018–2024, by AI measure (Part A, current SEDS)

| AI measure | Fang col. 6 | + trend | + year FE | t−1 | clustered | lead in place of lag |
|---|---|---|---|---|---|---|
| A1 ln postings | −0.025 (p 0.048) | −0.032 (0.036) | −0.060 (0.002) | −0.050 (0.007) | −0.050 (0.094) | −0.053 (0.14) |
| A2 ln DC jobs | −0.033 (0.35) | −0.032 (0.38) | −0.031 (0.39) | −0.026 (0.44) | −0.026 (0.66) | +0.008 (0.91) |
| A7 commercial-load index | +0.038 (0.011) | +0.038 (0.011) | +0.036 (0.019) | +0.034 (0.076) | +0.034 (0.15) | +0.042 (0.050) |

With seven years, Fang et al.'s own specification gives a *negative* postings coefficient. For A7 the lead is larger than the lag.

![AI and renewables both boomed after 2018](../presentation/figures/01_two_booms.png)

| National totals | 2018 | Latest | Change |
|---|---:|---:|---:|
| AI postings | 189,030 | 994,372 (2025) | ×5.26 (edition break: 795,624 in 2022, 461,225 in 2023) |
| Data-center jobs | 333,499 | 483,805 (2024) | ×1.45 |
| Commercial electricity sales (TWh) | 1,382 | 1,503 (2025) | ×1.09 |
| Wind + solar generation (TWh) | 336 | 762 (2025) | ×2.26 |
| Gas generation (TWh) | 1,472 | 1,811 (2025) | ×1.23 |
| Battery capacity (MW) | 862 | 43,643 (2025) | ×50.65 |

Nationally, AI and renewables rose together after 2018. That shared rise is what a model without year effects picks up.

---

## 7. Results: the Fang-focused retest (prompts 11 and 11b)

### 7.1 Do the AI measures track data-center power? (Spearman rank correlations, 2023 cross-section)

| Measure | EPRI data-center MWh (N 44) | PNNL facility count (N 46) | Anthropic Usage Index (N 51) | Census BTOS AI use (N 49) |
|---|---:|---:|---:|---:|
| A1 ln postings | 0.51 | 0.59 | 0.60 | −0.34 |
| A2 ln DC jobs | 0.62 | 0.66 | 0.49 | −0.39 |
| A3 ln commercial sales | 0.60 | 0.63 | 0.29 | −0.53 |
| A4 commercial − residential | 0.16 | 0.30 | 0.34 | 0.20 |
| A6 tool index | 0.31 | 0.44 | 0.69 | −0.05 |
| A7 "power" index | 0.16 | 0.17 | 0.04 | 0.04 |

![Data-center power is concentrated in a few states; wind and solar grew most in windy, sunny ones](../presentation/figures/02_maps_dc_power_vs_wind_solar.png)

![The biggest data-center state added little wind and solar](../presentation/figures/03_scatter_dc_power_vs_wind_solar_gain.png)

### 7.2 Primary tests P1–P3 (pre-registered family of 3; 2018–2024, AI(t−1), year FE, clustered)

| Test | (a) All controls | 95% CI | q | (b) Fang controls, full sample | Lead rule (lag / lead) | MDE |
|---|---:|---|---:|---:|---|---:|
| P1 A7 → ln wind + solar generation | +0.012 (p 0.92) | [−0.23, +0.25] | 0.92 | −0.036 (0.82, N 356) | +0.23 / +0.04 | 0.35 |
| P2 A7 → ln renewable energy use | +0.011 (p 0.70) | [−0.05, +0.07] | 0.92 | +0.034 (0.15, N 357) | +0.06 / +0.02 | 0.085 |
| P3 A7 → ln gas generation | +0.016 (p 0.74) | [−0.08, +0.11] | 0.92 | +0.079 (0.33, N 350) | −0.04 / −0.02 | 0.14 |
| P1 / P2 / P3 with postings (A1) | −0.12 (0.28) / −0.022 (0.57) / +0.006 (0.89) | | | | | |

The all-controls rows have N = 204 (33 areas). Leave-one-out puts P1 between −0.11 (without VA) and +0.36 (without ND).

**A5 (EPRI share) in place of A7** (11b, post hoc, ALL-11b, N 221; units are log points per percentage point of share):

| Outcome | Estimate | 95% CI | q | Lead rule (lag / lead) |
|---|---:|---|---:|---|
| P1 wind + solar | +0.0096 (p 0.44) | [−0.015, +0.035] | 0.54 | +0.010 / +0.022 (fail) |
| P2 renewable energy use | +0.0024 (p 0.54) | [−0.005, +0.010] | 0.54 | +0.002 / +0.002 (fail) |
| P3 gas | −0.0058 (p 0.35) | [−0.018, +0.007] | 0.54 | −0.006 / −0.009 (fail) |

**How tight is the A5 null?** The MDE for P1 is 0.036 per percentage point. For Virginia (25.6% share) that is about 0.91 log points, so the null is not tight for the largest data-center state. Virginia is also the only state that moves the A5 estimates by more than one SE.

### 7.3 "Why no effect" families (BH within each; exploratory)

| Family | Tests | Smallest q | q < 0.10 | Pass the lead rule |
|---|---:|---:|---:|---:|
| F1 delays (sum of lags t … t−3) | 9 | 0.56 | 0 | — |
| F2 tool index vs power index | 6 | 0.65 | 0 | — |
| F3 saturation (high-renewable states; CA/TX) | 8 | <0.001 | 2 | 0 |
| F4 batteries | 4 | 0.48 | 0 | — |
| F5 policy channel (AI → future RPS) | 4 | 0.19 | 0 | — |
| F5 RPS positive control (2020–2025) | 2 | 0.024 | 1, with the wrong sign | n/a |
| F6 census divisions (out-of-state buying) | 2 | 0.62 | 0 | — |
| F7 tax-break first stage | 2 | 0.30 | 0 | — |

**The two saturation rows that pass BH both fail the lead rule:**
- Postings × CA/TX on renewable use: lag +0.21, lead +0.23.
- Postings × high 2018 renewable share on wind + solar: lag −0.21, lead −0.26.

**The RPS positive control fails** even on 2005–2025 (11b). Sums of the delayed lags 3–5:
- ln wind: −0.022 (p 0.025);
- ln wind + solar: −0.042 (p 0.004).

Our TWFE specification does not recover the known delayed wind effect. That limits what a null on AI can mean.

![RPS positive control, 2005–2025: lags 0–5 of the target](../results/2026-11-26/fang_focus/figures/x13_rps_lags.png)

### 7.4 Robustness of P1–P3

| Check | P1 wind + solar | P2 renewable use | P3 gas |
|---|---|---|---|
| (a) All controls | +0.012 (0.92) | +0.011 (0.70) | +0.016 (0.74) |
| G1 + state-specific trends | −0.041 (0.56) | −0.023 (0.45) | +0.030 (0.57) |
| **G2 pet-care placebo** | **+1.29 (0.006)** | +0.22 (0.29) | −0.14 (0.58) |
| **G2 distillery placebo** (N 136) | −0.06 (0.53) | **+0.17 (<0.001)** | −0.12 (0.012) |
| G3 first-difference OLS (N 336) | −0.085 (0.17) | +0.002 (0.89) | +0.103 (0.25) |
| G3 DML ensemble | −0.021 (0.71) | +0.006 (0.54; CI −0.013, +0.026) | +0.083 (0.37) |
| G3 DML lasso / RF / boosting | −0.046 / +0.003 / +0.000 | +0.006 / +0.010 / +0.004 | +0.097 / +0.076 / +0.084 |
| G4 Oster δ (β = 0); β* at δ = 1 | 0.44; −0.014 | not meaningful (β doesn't move: 0.010 → 0.011) | — |

Two things stand out:
- **The placebos are the main warning.** Industries that only trend with renewables "predict" them in the same specification. That makes shared trends the main threat.
- **DML agrees with OLS** across all four learners.

The one new signal in 11b is post hoc: DML P2 on 32 states gives +0.05 to +0.07 (p 0.01–0.03). First-difference OLS doesn't confirm it (+0.041, p 0.25), so it is a lead to follow up, not a finding.

---

## 8. Results: post hoc checks after review (prompts 12 and 13)

### 8.1 Lagged controls (prompt 12)

We put every control at t−1, or dropped contemporaneous GDP and energy price. Across P1–P3 (A5, A1), the Fang bridge and H1, no row reaches q < 0.10 **and** passes the lead rule. The only q < 0.10 rows are postings → renewable energy use (for example −0.105 with q 0.046), and their leads are larger (−0.123, p 0.011). So over-controlling is not why the results are null.

### 8.2 Prompt 13 scorecard (every row post hoc; finding = BH q < 0.10 within family + lead rule + support rule)

| Family | Tests | q < 0.10 | Pass lead rule | Insufficient support | **Findings** |
|---|---:|---:|---:|---:|---:|
| F13-H2 quantile regressions | 6 | 0 | 5 | 0 | 0 |
| F13-A by fuel, A1 postings (primary) | 17 | 5 | 2 | 4 | **0** |
| F13-A by fuel, A2b DC jobs | 17 | 3 | 4 | 3 | 1 |
| F13-A by fuel, A5 EPRI | 17 | 1 | 5 | 3 | 0 |
| F13-A by fuel, A7 commercial-load | 17 | 3 | 4 | 3 | 1 |
| F13-A re-tests | 5 | 2 | 1 | 0 | 1 |
| F13-B energy as a whole, A1 | 11 | 1 | 4 | 0 | **0** |
| F13-B, A2b / A5 / A7 | 11 each | 3 / 3 / 5 | 2 / 1 / 5 | 0 | 1 / 0 / 1 |
| F13-B relevance check | 4 | 3 | 0 | 0 | 0 |
| F13-C leading indicators, A1 | 12 | 3 | 3 | 1 | 1 |
| F13-C pre-2022 placebo window | 12 | 3 | 3 | 4 | 0 (never a finding) |
| F13-D triple difference (EPRI / postings exposure) | 4 / 4 | 1 / 0 | 0 / 0 | 0 | 0 |
| F13-E staggered DiD (CS / Sun–Abraham) | 7 / 7 | 0 / 0 | 4 / 4 | 0 | 0 |
| F13-F advanced robustness (3 FAILED: fect P1–P3, too few pre-periods) | 42 | 0 | 4 | 0 | 0 |
| F13-F local projections | 36 | 0 | — | — | 0 |
| F13-G market signals (descriptive) | 272 | 48 | n/a | n/a | never a finding |

**The 6 findings, and why none is an AI-period shift toward renewables:**

| Family | Row | Estimate | q | Lead (p) | Reading |
|---|---|---:|---:|---|---|
| F13-C | A1 → new planned wind MW (PPML) | +1.09 | 0.085 | +0.42 (0.436) | Predates the AI period: the pre-2022 placebo is +0.99, and AI(t−1) × post-2021 is −0.227 (p 0.237) |
| F13-A-A2b | DC jobs → solar generation | +1.11 | 0.004 | −0.47 (0.283) | The solar *share* doesn't move (+0.0023, p 0.712) |
| F13-B-A2b | DC jobs → ln total generation | +0.111 | 0.083 | +0.040 (0.524) | More generation, no mix shift |
| F13-A-retest | DC jobs (2022 dropped) → ln wind + solar, Fang's controls only | +0.516 | 0.062 | +0.238 (0.181) | Weakest-controlled of the six |
| F13-A-A7 | Commercial-load index → wind generation | −0.084 | <0.001 | −0.042 (0.110) | Not an AI measure |
| F13-B-A7 | Commercial-load index → gas generation | −0.090 | 0.093 | −0.036 (0.331) | Not an AI measure |

In the global view (X13-7, display only), one BH runs over all 194 eligible rows. Only 2 rows pass: A2b solar generation (q 0.009) and A7 wind generation (q 0.002). The Nov 7 postings → ln wind row (−0.0477, q 0.086) does not survive state trends (−0.018, p 0.135).

![F13-A: by fuel, postings](../results/2026-12-02/final_tests/figures/f13a_by_fuel.png)

![F13-C: leading indicators](../results/2026-12-02/final_tests/figures/f13c_leading.png)

### 8.3 How much does measurement noise hide? (F13-H attenuation)

| AI measure | N | Within variance | Var(r*) | Share left after FE + CF | λ(10%) | λ(25%) | λ(50%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| A1 postings | 306 | 0.4287 | 0.0573 | **0.134** | **0.251** | 0 | 0 |
| A2 DC jobs | 357 | 0.0405 | 0.0206 | 0.510 | 0.804 | 0.510 | 0.019 |
| A2b DC jobs, NAICS-adjusted | 357 | 0.0393 | 0.0161 | 0.410 | 0.756 | 0.390 | 0 |
| A5 EPRI share | 350 | 4.4726 | 2.6973 | 0.603 | 0.834 | 0.585 | 0.171 |
| A7 commercial-load | 357 | 0.0898 | 0.0616 | 0.686 | 0.854 | 0.636 | 0.271 |

**Postings keep only 13% of their within-state variation** after year FE and Fang et al.'s controls. With 10% classical noise, estimates shrink to a quarter of their true size, and with 25% noise nothing is identified. Data-center jobs keep 51% (λ 0.80).

### 8.4 Other prompt 13 results

- **Quantile regressions:** no finding at τ = 0.25, 0.5 or 0.75.
- **Triple difference:** EPRI × post × wind gives −0.231 (q 0.063), but it fails the lead rule. HonestDiD bounds at M̄ = 0.5 include zero for every event study.
- **Staggered DiD on Epoch ≥100 MW cohorts:** no finding. The wind share is −0.0078 (q 0.150) and fails the lead rule.
- **Advanced robustness:** none of these is a finding: synthetic DiD for GA and VA, CCE, negative controls, division × year FE, RTO × year FE, brms, Conley SEs and the wild bootstrap.
- **Relevance:** data-center jobs don't predict commercial electricity use, pooled (−0.0037, p 0.764). Only state-specific slopes for VA (+0.233), TX and GA are positive, and all of them fail the lead rule.
- **Markets (descriptive).** All 84 of 84 event days reproduce. After Dec 2022 the semiconductor loading of the following indexes changes (Chow q < 0.01):
  - Utilities: −0.417 → −0.288;
  - Electricity: −0.405 → −0.243;
  - Alternative Electricity: +0.269 → −0.120.

  Event-window abnormal returns are not significant after BH.

---

## 9. Georgia case study and side analyses

**Georgia.** Data-center jobs rose from 2.01 to 5.04 per 1,000 workers between 2015 and 2024 (22nd to 3rd among states). Georgia Power's large-load pipeline reached 84.8 GW, with 15.6 GW signed, by Q2 2026 (PSC Docket 55378).

**What the models allow AI to explain:**

| Window and measure | Implied by the model (95% CI) | Actual change |
|---|---|---|
| Jobs, 2015 → 2025, solar share | −1.9 to +1.8 points | +7.6 points |
| A7, 2018–2024, ln wind + solar | +0.0004 log points (−0.008, +0.009) | +1.53 |
| A5, 2018–2024, ln wind + solar | +0.04 log points | +1.53 |

At the most AI-favorable end of the interval that is about a quarter of solar's rise, and the point estimate has the opposite sign. **We cannot attribute Georgia's solar build-out to AI in either direction.**

![Georgia's data-center demand is real and mostly still ahead](../presentation/figures/10_georgia_demand.png)

![In Georgia, AI explains at most about a quarter of solar's rise](../presentation/figures/11_georgia_attribution.png)

**Georgia solar cost, 2035** (arithmetic from LBNL project costs and IEA WEO 2025 capacity paths; not a forecast of ours):
- The base is USD 63.81/MWh (Georgia projects with commercial operation dates 2023–2025).
- A 24% learning rate on IEA's Stated Policies path gives **USD 37.06/MWh** in 2035.
- Across all 12 combinations (4 learning rates × 3 paths) the range is USD 14.51–50.40/MWh.

![Solar keeps getting cheaper: about USD 37/MWh by 2035 in our central case](../presentation/figures/12_solar_cost_2035.png)

**Stretch analyses** (Nov 4):
- **Shift-share IV:** uninformative. The instrument is leave-one-out and in levels; the Kleibergen–Paap cluster-robust F is 2.81.
- **Moderators:** no broadband (ACS S2801) or R&D (NSF) interaction is significant.
- **Hansen threshold:** dropped (§0 item 30).

**Nov 7–9 extensions** (`code/R/09*.R`, `results/2026-11-07/`):
- by renewable type (BH m = 36);
- what AI is associated with (m = 30, across 15 outcomes);
- index versions (m = 136);
- national drivers of the renewable boom (R² 0.91);
- Fang Supplement B.

None produces a finding under BH plus the lead rule.

---

## 10. Interpretation: why we cannot detect an association

**Estimator choice is unlikely to be the reason.** These all agree: TWFE, first differences, state trends, divisions, SDM, DML with four learners, distributed lags, local projections, CCE, synthetic DiD and staggered DiD. The candidates that remain are listed below and are **not ranked**:

1. **Timing.** The AI power build-out is mostly from 2023 on, renewable projects take five or more years to connect, and our outcomes end in 2024. Leads match lags, which points to selection or shared trends.
2. **Measurement.** No AI measure both tracks data-center power and varies within states over time. Postings keep 13% of their within-state variation, A7 measures commercial load, and A5 is one snapshot identified mostly by Virginia. Clean-power contracts also cross state lines, which in-state outcomes miss.
3. **A national effect absorbed by year effects.** If AI demand raised renewables everywhere at once, year FE remove it by design.

![Timing: renewables triggered by the AI boom would mostly arrive after our data end](../presentation/figures/08_timeline_too_early.png)

**What the nulls can rule out** (minimum detectable effects, 80% power):

| Test | MDE |
|---|---|
| P2 (renewable energy use) | 0.085 log points per A7 unit |
| P3 (gas generation) | 0.14 |
| P1 (wind + solar generation) | 0.35 |
| A5 P1 | 0.036 per percentage point of EPRI share (about 0.91 log points for Virginia) |

Moderate effects on wind and solar are not ruled out.

---

## 11. Limitations

- **Outcomes end in 2024**, before most AI-era generation would connect.
- **NAICS 518210 is not AI compute.** The NAICS 2022 revision adds a break in 2022 (variants A2a–A2c).
- **Postings have edition and vendor breaks** (2019, 2022, and each year 2022–2025).
- **Only one data-center power measure exists:** EPRI 2023, a single year, missing for 7 areas.
- **Renewable outcomes are in-state and utility-scale.** Out-of-state procurement and rooftop solar are not captured.
- **Placebo industries trend with renewables**, and the RPS positive control fails. Our specification would also miss slow effects.
- **Sample losses.** The gas-price control is withheld for 13–27 areas a year. NOAA has no AK or HI, and the drivers have no DC.
- **Simultaneity.** Data centers may locate where cheap clean power already is, which matches the lead pattern.
- **Data not obtained:** LBNL *Queued Up* interconnection-queue data (403) and the 2012-dollar GDP file. Party control (D5) was not run.
- **Mostly post hoc.** Prompt 11b, 12 and 13 rows are post hoc and labeled as such. The 13b support rule and global BH view were written after seeing the results (X13-5 to X13-7).

---

## 12. Repository layout

```
replication/research_companion.md            this file: question, data, methods, all results, sources
final/               ← FINAL RESULTS: reports, workbook, presentation figures (see archive/development_logs/final_products_original_index.md)
results/             model output by run date, append-only (see results/replication/research_companion.md for which folders are current)
replication/specifications/original_experiment_register.md       pre-registered specifications and every deviation
data/sources/download_receipts.md           URL, date, size and SHA-256 of every raw download (prompt 11 on)
code/                R model drivers (code/R/) and Python tables, reports, DML, checks (code/python/)
econ499r_starter/    download and panel-build scripts
data/                variable registry, dictionary, validation, receipts, manifest (raw data come separately)
notebooks/           one notebook per phase, plus ECON499R_explained.ipynb
history/             ← superseded drafts: older reports, workbooks, meeting notes (see archive/preliminary_reports/README.md)
docs/<date>/         dated handoffs and run logs
logs/<date>/         build, validation and move logs
prompts/             the task prompts each phase ran from
outputs/             build folder that report and workbook scripts write to
```

| Where | What to open |
|---|---|
| [`final/reports/ECON499R_Explained_2026-12-02.pdf`](../results/main_results/research_explained.pdf) | Plain-English walkthrough of every model; 969 numbers traced to result files, 0 failed |
| [`final/reports/ECON499R_FangFocus_Report_2026-12-02.pdf`](../results/main_results/fang_replication_report.pdf) | The Fang-focused retest (prompts 11 and 11b) |
| [`final/reports/ECON499R_Master_Data_2026-12-02.xlsx`](../data/processed/master_data.xlsx) | Master workbook with Variable Finder and Receipts tab |
| [`final/figures/`](../presentation/figures) | The 14 presentation figures; `code/tables_and_figures/presentation_figures.py` draws them from `paper_numbers.md` only |
| [`results/2026-12-02/finalize/paper_numbers.md`](../results/2026-12-02/finalize/paper_numbers.md) | Every estimate the paper cites, with source file and row (584 rows) |
| [`results/2026-11-25/fang_focus/11_summary.md`](../results/2026-11-25/fang_focus/11_summary.md) | Summary of the Fang-focused retest, with corrections |
| [`results/2026-12-02/finalize/12_summary.md`](../results/2026-12-02/finalize/12_summary.md) | Response to the replication review |
| [`results/2026-12-02/final_tests/13_summary.md`](../results/2026-12-02/final_tests/13_summary.md) | Post hoc tests answering the Dec 2 audit (every row, with CI, q, lead, MDE) |
| `code/R/` | Model drivers; each takes `--date YYYY-MM-DD` and writes to `results/<date>/`. `load_panel.R` is the single loader |
| `data/audit_2026-12-02/` | Files from the Dec 2 audit that prompt 13 answers |

**Method tags** follow the grammar in `replication/specifications/original_experiment_register.md` §12, for example `h1_twfe_ai518210_lag1_ctrl4_w9901_cl-state_renew_share_50s2015_2025` (hypothesis, estimator, AI measure, lag, controls, winsorizing, SE type, outcome, sample).

---

## 13. Getting started

1. **Clone** (public repository; release [`v1.1-final`](https://github.com/SHLEW06/econ499r-ai-renewables/releases/tag/v1.1-final)).
   ```bash
   git clone https://github.com/SHLEW06/econ499r-ai-renewables.git && cd econ499r-ai-renewables
   ```
2. **Add the data.** Download `data_bundle_2026-12-02.zip` from the team's Google Drive folder and unzip it in the repository root, then check it against [`data/MANIFEST.csv`](../data/MANIFEST.csv):
   ```bash
   unzip ~/Downloads/data_bundle_2026-12-02.zip -d . && python3 -I code/tables_and_figures/verify_data.py   # ends with RESULT: PASS
   ```
3. **Install packages** for Python 3.13 and R 4.6.2:
   ```bash
   python3 -m pip install -r replication/requirements.txt
   Rscript code/utilities/packages.R
   ```
   The main R packages are fixest, modelsummary, spdep, splm, SDPDmod, spatialreg, did, fect, synthdid, HonestDiD, quantreg, brms, fwildclusterboot, sf and data.table. The main Python packages are pandas, numpy, DoubleML and scikit-learn.
4. **Census key (optional)**, needed only to re-download the ACS broadband table: copy `.env.example` to `.env` and add your own key. Never commit `.env`.

## 14. Reproducing the results

Each driver appends to `results/<date>/`, so use a new date. Run from the repository root, in this order.

```bash
D=$(date +%F)
# 1. Panel and side tables
python3 -I code/data_preparation/build_panel.py data/raw data/out
# 2. Zhang test (H1-H3) and robustness
Rscript code/state_panel_analysis/baseline_two_way_fixed_effects.R --date $D && Rscript code/state_panel_analysis/baseline_controls_update.R --date $D   # H1; ctrl4 is the baseline and needs the first script's h1_core.csv
Rscript code/state_panel_analysis/mediation_and_mechanisms.R --date $D
Rscript code/state_panel_analysis/spatial_spillover_analysis.R --date $D && Rscript code/state_panel_analysis/spatial_durbin_main_specification.R --date $D
Rscript code/robustness_tests/04e_robustness.R --date $D && Rscript code/robustness_tests/04e2_spillover_placebo.R --date $D
# 3. Fang test, first stage
Rscript code/fang_replication/fang_published_specification.R --date $D && Rscript code/fang_replication/04h2_fang_net_producer.R --date $D && Rscript code/fang_replication/04h3_fang_finalize.R --date $D
Rscript code/fang_replication/09a_fang_crosscheck.R --date $D && Rscript code/fang_replication/09h_fang_supplement.R --date $D && Rscript code/fang_replication/09i_fang_supplement_b.R --date $D
# 4. Fang-focused retest (prompt 11 and 11b)
python3 -I code/data_preparation/build_fang_focus_tables.py data/raw data logs/$D
Rscript code/fang_replication/verify_fang_starting_estimates.R --date $D && Rscript code/fang_replication/fang_extended_retest.R --date $D
python3 code/tables_and_figures/11_dml.py $D && python3 code/tables_and_figures/11_fang_focus_tables.py $D
Rscript code/fang_replication/fang_post_hoc_followup.R --date $D
# 5. Finalize (prompt 12): post hoc checks, reporting tables, paper numbers
Rscript code/robustness_tests/review_response_checks.R --date $D
python3 code/tables_and_figures/12_part3_tables.py $D
# 6. Post hoc tests (prompt 13 and 13b); run 13d first: it must reproduce the audit's numbers
python3 -I code/data_preparation/build_final_tests_data.py data/raw data
python3 -I code/data_preparation/build_f13_epoch_treatment.py data/raw data
Rscript code/robustness_tests/verify_inputs_and_epu.R --date $D                       # verify.csv: stop on any mismatch
Rscript code/robustness_tests/measurement_error_and_quantiles.R --date $D
for P in A B C D E G; do Rscript code/robustness_tests/post_hoc_outcome_families.R --date $D --part $P; done
Rscript code/robustness_tests/post_hoc_outcome_families.R --date $D --part C-timing
for P in base F1 F2 F3 F4 F56 F7 F8 F9 F10 collect; do Rscript code/robustness_tests/advanced_robustness_estimators.R --date $D --part $P; done
python3 code/tables_and_figures/13b_global_bh.py $D && python3 code/tables_and_figures/13_report.py $D
python3 code/tables_and_figures/paper_numbers.py results/$D/finalize/paper_numbers.md
python3 code/tables_and_figures/presentation_figures.py . final/figures
# 7. Notebooks and reports
python3 code/tables_and_figures/build_explained_notebook.py $D
python3 code/tables_and_figures/11_build_notebook.py <date_11> <date_11b>
python3 code/tables_and_figures/11b_pdf_report.py <date_11> <date_11b> $D
```

Some later scripts read earlier results by their original dates (for example `results/2026-11-07/`); the dates are set at the top of each script. The full side-table order and the master workbook build are in [`data/receipts/README.md`](../data/receipts/README.md) and [`data/receipts/master_workbook.md`](../data/receipts/master_workbook.md).

## 15. Auditing

Each check below reads only files in this repository plus the data bundle. All were rerun on 2026-12-03.

| Check | Command | Expected |
|---|---|---|
| Data bundle matches the manifest (size and SHA-256) | `python3 -I code/tables_and_figures/verify_data.py` | `RESULT: PASS` (341 of 341 files) |
| Fang's column 6 and our three starting numbers reproduce | `Rscript code/fang_replication/verify_fang_starting_estimates.R --date <scratch date>` | `STEP0 OK` (+0.0348, −0.0188, −0.0419, +0.298) |
| Every number the paper cites comes from a committed result file | `python3 code/tables_and_figures/paper_numbers.py /tmp/pn.md && diff /tmp/pn.md results/2026-12-02/finalize/paper_numbers.md` | no difference (584 rows) |
| Panel cells match the raw QCEW and EIA files | `results/2026-12-02/final_tests/verify.csv` (from `13a_fixes.R`) | 91 of 91 `match` |
| H1 reruns exactly | `04b_step1_twfe.R` then `04b_step1_twfe_ctrl4.R` with a scratch date; compare `h1/h1_core.csv` | identical estimates, SEs and p-values |

The 67 rows with `status = FAILED` are models that did not converge or lacked support, in the SDM impacts, the PPML families and the prompt 13 F-family. Each is listed with its reason in the summary for its date. A scratch date writes to `results/<scratch date>/`; delete that folder afterwards, since `results/` is append-only.

## 16. Pre-registration and deviations

[`EXPERIMENTS.md`](specifications/original_experiment_register.md) holds every specification, written before its models ran (§1–§17), and a divergence register.

| Register | What it covers |
|---|---|
| §0 | Departures from the Methods Memo |
| F1–F27 | Departures from Fang et al. |
| X1–X17 | Prompts 09–11b |
| X13-1 to X13-7 | Prompt 13 and 13b |

Rows decided after seeing results are labeled **post hoc**. The registers include:
- the A7 sign flip (X7);
- the RPS window (X6);
- the 11b control sets (X10–X16);
- the MDE convention (X17);
- the support rule and global BH view (X13-5 to X13-7).

## 17. Data sources

Provenance is in [`data/receipts/`](../data/receipts), one file per source with URL, vintage and notes. From prompt 11 on, [`SOURCES.md`](../data/sources/download_receipts.md) adds the URL, download date, bytes and SHA-256 for every raw file.

| Source | Variables | Receipt |
|---|---|---|
| Stanford HAI, *AI Index* (Burning Glass / Lightcast state AI job postings), 2019–2026 editions | A1, A6 | [`ai_index.md`](../data/receipts/ai_index.md) |
| BLS Quarterly Census of Employment and Wages: NAICS 518210, 5415, 812910, 312140, all industries (2014–2025) | AI measure, A2, tech share, placebos | [`bls_qcew.md`](../data/receipts/bls_qcew.md), [`qcew_placebo.md`](../data/receipts/qcew_placebo.md) |
| EIA State Energy Data System (current release and June 2023 archive) | renewable energy use, energy price, fossil use | [`eia_seds.md`](../data/receipts/eia_seds.md), [`seds_fang.md`](../data/receipts/seds_fang.md), [`seds_old_basis.md`](../data/receipts/seds_old_basis.md) |
| EIA electricity data: state generation, Form EIA-860 (annual), EIA-860M (monthly, Jan 2018–Oct 2026), EIA-861 sales and prices, natural gas prices | generation, capacity, sales, prices, planned and cancelled MW, batteries | [`eia_state.md`](../data/receipts/eia_state.md), [`eia_forms.md`](../data/receipts/eia_forms.md), [`f13_eia860m.md`](../data/receipts/f13_eia860m.md) |
| EPRI (2024), *Powering Intelligence*, Table A1 | A5 | [`SOURCES.md`](../data/sources/download_receipts.md) |
| BEA regional accounts (SAGDP2, SAGDP9, SAINC1) | GDP, manufacturing share, population | [`bea.md`](../data/receipts/bea.md) |
| Census Bureau (population, Gazetteer, ACS S2801 broadband, BTOS AI use) | population, land area, broadband, validation | [`census.md`](../data/receipts/census.md), [`census_pop.md`](../data/receipts/census_pop.md), [`acs.md`](../data/receipts/acs.md) |
| NCSES / NSF (bachelor's degrees; R&D by state) | EDU, R&D moderator | [`ncses.md`](../data/receipts/ncses.md), [`nsf.md`](../data/receipts/nsf.md) |
| Baker, Davis and Levy state EPU; Baker, Bloom and Davis national EPU | EPU | [`epu.md`](../data/receipts/epu.md) |
| LBNL RPS/CES targets; LBNL Utility-Scale Solar and Land-Based Wind data | RPS control, LCOE drivers, Georgia solar | [`lbnl_rps.md`](../data/receipts/lbnl_rps.md), [`lbnl_solar.md`](../data/receipts/lbnl_solar.md), [`lbnl_wind.md`](../data/receipts/lbnl_wind.md) |
| CRS reports and statutes (PTC/ITC schedules) | tax-credit drivers | [`crs_reports.md`](../data/receipts/crs_reports.md), [`drivers_sources.md`](../data/receipts/drivers_sources.md) |
| NOAA (degree days, nClimDiv PDSI, Storm Events) | weather controls, extreme-weather split | [`noaa.md`](../data/receipts/noaa.md), [`noaa_storm_events.md`](../data/receipts/noaa_storm_events.md) |
| Epoch AI data-center campuses (77 U.S. sites in 28 states) | context; F13-E cohorts | [`epoch.md`](../data/receipts/epoch.md), [`f13_epoch_treatment.md`](../data/receipts/f13_epoch_treatment.md) |
| PNNL IM3 data-center atlas (commit 74ab37d); Anthropic Economic Index (CC BY 4.0) | validation only | [`SOURCES.md`](../data/sources/download_receipts.md) |
| JLARC (2024) and Good Jobs First (2025) on data-center tax breaks | D6 tax-break coding | [`SOURCES.md`](../data/sources/download_receipts.md) |
| FRED / Nasdaq sector indexes | F13-G market signals | [`markets_fred.md`](../data/receipts/markets_fred.md) |
| Georgia PSC Docket 55378 (Georgia Power large-load reports) | Georgia case | [`georgia_psc.md`](../data/receipts/georgia_psc.md) |
| IEA *World Energy Outlook 2025*, Annex A; IRENA / OWID solar capacity | Georgia solar cost paths | [`owid.md`](../data/receipts/owid.md), [`georgia_solar/RECEIPT.md`](../results/2026-11-04/georgia_solar/RECEIPT.md) |

## 18. What is not in this repository, and why

| Item | Why | Where it is |
|---|---|---|
| Raw data (`data/raw/`, `data/out/`) and derived side tables | Size; rebuilt by script | `data_bundle_2026-12-02.zip` on the team Drive |
| Journal articles and publisher supplements (including Fang et al.'s supplement, accessed through Emory Libraries) | Copyright and library license | `literature/` on the team's machines; see [`docs/DATA_ACCESS.md`](../data/documentation/data_access_details.md) |
| The interview transcript and recordings | Private; consent to quote not yet confirmed | Team only |
| Licensed data (Bloomberg) and SEC caches | License terms | Not distributed |
| `.env` (Census API key) | Secret | Each user's own key |
| Saved chats (`archive/`), packages (`release/`) | Private or rebuilt by script | Local only |

Not run, by design: GDP in chained 2012 dollars for Fang et al.'s column 6 (the archived BEA file was not provided), and LBNL *Queued Up* interconnection-queue data (not obtained; listed under limitations and future work).

## 19. References

**Papers tested**

- Fang, Y., Lee, C.-C., and Li, X. (2025). Assessing the impact of artificial intelligence on the transition to renewable energy? Analysis of U.S. states under policy uncertainty. *Renewable Energy* 246, 122969. https://doi.org/10.1016/j.renene.2025.122969
- Zhang, S., Ji, R., Dou, W., and Hao, Y. (2026). Blessing or peril? The impact of artificial intelligence on the energy transition: evidence from China. *Applied Economics* 58(32), 6495–6513. https://doi.org/10.1080/00036846.2025.2521038

**Related work**

- Iqbal, Moharrak, Ahmed and Khurshaid (2026). Beyond the AI energy hype? Data-center-related establishment growth, electricity demand, and emissions across U.S. states. *Frontiers in Environmental Science* 14.
- Deschenes, O., Malloy, C., and McDonald, G. (2023). Causal effects of Renewable Portfolio Standards on renewable investments and generation: the role of heterogeneity and dynamics. NBER Working Paper 31568.
- EPRI (2024). *Powering Intelligence: Analyzing Artificial Intelligence and Data Center Energy Consumption*. Report 3002028905.
- Baker, S. R., Bloom, N., and Davis, S. J. (2016). Measuring economic policy uncertainty. *Quarterly Journal of Economics* 131(4), 1593–1636.

**Methods**

- Arkhangelsky, D., Athey, S., Hirshberg, D. A., Imbens, G. W., and Wager, S. (2021). Synthetic difference-in-differences. *American Economic Review* 111(12), 4088–4118.
- Baron, R. M., and Kenny, D. A. (1986). The moderator–mediator variable distinction in social psychological research. *Journal of Personality and Social Psychology* 51(6), 1173–1182.
- Benjamini, Y., and Hochberg, Y. (1995). Controlling the false discovery rate. *Journal of the Royal Statistical Society B* 57(1), 289–300.
- Callaway, B., and Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics* 225(2), 200–230.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W., and Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *Econometrics Journal* 21(1), C1–C68.
- Clarke, P. S., and Polselli, A. Double machine learning for static panel models with fixed effects.
- Conley, T. G. (1999). GMM estimation with cross sectional dependence. *Journal of Econometrics* 92(1), 1–45.
- Driscoll, J. C., and Kraay, A. C. (1998). Consistent covariance matrix estimation with spatially dependent panel data. *Review of Economics and Statistics* 80(4), 549–560.
- Lee, L.-F., and Yu, J. (2010). Estimation of spatial autoregressive panel data models with fixed effects. *Journal of Econometrics* 154(2), 165–185.
- LeSage, J., and Pace, R. K. (2009). *Introduction to Spatial Econometrics*. CRC Press.
- Lind, J. T., and Mehlum, H. (2010). With or without U? The appropriate test for a U-shaped relationship. *Oxford Bulletin of Economics and Statistics* 72(1), 109–118.
- Liu, L., Wang, Y., and Xu, Y. (2024). A practical guide to counterfactual estimators for causal inference with time-series cross-sectional data. *American Journal of Political Science* 68(1), 160–176.
- Oster, E. (2019). Unobservable selection and coefficient stability. *Journal of Business & Economic Statistics* 37(2), 187–204.
- Pesaran, M. H. (2006). Estimation and inference in large heterogeneous panels with a multifactor error structure. *Econometrica* 74(4), 967–1012.
- Rambachan, A., and Roth, J. (2023). A more credible approach to parallel trends. *Review of Economic Studies* 90(5), 2555–2591.
- Santos Silva, J. M. C., and Tenreyro, S. (2006). The log of gravity. *Review of Economics and Statistics* 88(4), 641–658.
- Sobel, M. E. (1982). Asymptotic confidence intervals for indirect effects in structural equation models. *Sociological Methodology* 13, 290–312.
- Sun, L., and Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. *Journal of Econometrics* 225(2), 175–199.
- Wooldridge, J. M. (2010). *Econometric Analysis of Cross Section and Panel Data*, 2nd ed. MIT Press.
