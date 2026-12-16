# Results and numerical evidence

Reader-facing navigation is by [experiment](../experiments/README.md). Numerical output directories retain their original run dates and identifiers because they are cited inside immutable result rows, reports and the master workbook. No numerical records were renamed or overwritten.

| Material | Canonical location |
|---|---|
| Research reports | [Existing final products](main_results/README.md) |
| Main regression estimates | [Fang retest](2026-11-25/fang_focus/tables/t_primary.csv), [baseline state estimates](2026-11-02/h1/h1_core.csv), [Fang bridge](2026-11-04/fang/fang_results.csv) |
| Main figures | [Presentation figures](../presentation/README.md) |
| Complete numerical source index | [584 indexed rows](2026-12-02/finalize/paper_numbers.md) |
| Final post hoc results | [Summary](2026-12-02/final_tests/13_summary.md), [scorecard](2026-12-02/final_tests/exports/final_tests_scorecard.csv), [global BH counts](2026-12-02/final_tests/f13_global_bh_counts.csv) |
| Review response | [Summary](2026-12-02/finalize/12_summary.md) |
| Failed and sensitivity models | Retained alongside successful models in each run; consult status and note fields |

# Historical run index

`results/<date>/` is **append-only**. Every row carries a method tag and a status (`ok` / `FAILED`). Folders are never moved or edited, because `paper_numbers.md` and later scripts read them by path. This page says which folders hold current results and which are earlier stages. The final deliverables are in [existing final products](main_results/README.md).

| Folder | Stage | Contents | Status |
|---|---|---|---|
| [`2026-11-02/`](2026-11-02/) | Phase 4b | `h1/`: Zhang H1 TWFE (core, extras, nonlinearity, heterogeneity, dynamics); tables, figures | Current for H1 |
| [`2026-11-03/`](2026-11-03/) | Phases 4c–4d | `h2/`: mediation. `h3/` and `h3_mainspec/`: Moran's I, SLX, SDM (main spec). `robustness/` | Current for H2 and H3 |
| [`2026-11-04/`](2026-11-04/) | Phases 4e–4h | `robustness/` (placebos, RPS, Conley, lags), `h3_placebo/` (spillover timing test), `fang/` (Fang replication and bridge), `stretch/` (IV, moderators), `georgia_solar/` | Current. `paper/` is an early figure set, replaced by `final/figures/` |
| [`2026-11-07/`](2026-11-07/) | Prompts 08–09 | `extend/` (by type, impact outcomes, national drivers, relevance), `fang/` (old-basis SEDS rebuild, splits, event study) | Current. `paper/` is an intermediate figure set, replaced by `final/figures/` |
| [`2026-11-09/`](2026-11-09/) | Explainer support | `fang_supp/` (Fang Supplement B), `georgia/`, `h1/`, `explained/` | Current |
| [`2026-11-25/fang_focus/`](2026-11-25/fang_focus/) | Prompt 11 | Fang-focused retest: Step 0, Parts A–H, DML; **`11_summary.md`** | Current |
| [`2026-11-26/fang_focus/`](2026-11-26/fang_focus/) | Prompt 11b (post hoc) | A5 EPRI, leave-one-out, RPS 2005–2025, exports (`map_data.csv`, `national_trends.csv`) | Current |
| [`2026-12-02/finalize/`](2026-12-02/finalize/) | Prompt 12 (post hoc) | EPU and lagged-control checks; **`paper_numbers.md`** (every cited number); **`12_summary.md`** | **Final** |
| [`2026-12-02/final_tests/`](2026-12-02/final_tests/) | Prompt 13 (post hoc) | F13-A to F13-H results, global BH, figures, exports; **`13_summary.md`** | **Final** |
| [`2026-12-02/explained/`](2026-12-02/explained/), [`2026-12-02/paper/`](2026-12-02/paper/) | Explainer build | Number checks and figures for the Dec 2 explainer | Final |

The `paper/` folders of Nov 4 and Nov 7 stay here because the main README embeds two of their figures and `results/` is append-only.
