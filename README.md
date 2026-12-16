# Artificial Intelligence and the Energy Transition

*Evidence from Stock Markets and U.S. States*

**Shunji Lewandowski** · Economics student, Emory University · Working paper, December 2026; revisions ongoing.

The research originated in ECON 499R, Fall 2026, with faculty advisor Professor Caroline Fohlin. Original project contributors: Shunji Lewandowski (modeling) and Alexander Hendricks (data and finance). The final working paper and supplement have not been uploaded to this package; see [manuscript status](paper/README.md). Existing research reports accompany the preserved [v1.1-final release](https://github.com/SHLEW06/econ499r-ai-renewables/releases/tag/v1.1-final).

This project combines financial market event studies across 21 sector indexes with state-level panel analysis of whether AI-related activity is associated with renewable energy use and generation across U.S. states. It replicates Fang, Lee and Li (2025), tests Zhang et al. (2026), and evaluates alternative measures, timing, spatial dependence and post hoc robustness checks.

The archived-data Fang coefficient is +0.0348, compared with the published +0.0531. The same specification on current SEDS gives −0.0188; the adjusted state-and-year-effects specification gives −0.0479. No AI measure establishes a robust renewable transition specific to the AI period after timing and multiple-testing checks. These are associations: weak proxies, short post-boom coverage and failed diagnostics limit interpretation. Null, contradictory and failed specifications remain available. See the [complete numerical source index](results/2026-12-02/finalize/paper_numbers.md) and [research companion](replication/research_companion.md).

![Fang replication ladder](presentation/figures/04_fang_replication_ladder.png)

| Start here | Material |
|---|---|
| Research reports | [Explanatory report](results/main_results/research_explained.pdf) ([HTML](results/main_results/research_explained.html)); [Fang report](results/main_results/fang_replication_report.pdf) ([HTML](results/main_results/fang_replication_report.html)) |
| Data | [Master workbook](data/processed/master_data.xlsx); [sources and access](data/README.md) |
| Presentation | [Graphics and caveats](presentation/README.md); no tracked slide deck was found |
| Experiments | [Catalog](experiments/README.md) ([CSV](experiments/experiment_catalog.csv)); [specifications and deviations](replication/specifications/original_experiment_register.md) |
| Results | [Principal and complete outputs](results/README.md); [post hoc summary](results/2026-12-02/final_tests/13_summary.md) |
| Replication | [Execution guide](replication/README.md); [verification report](replication/verification/REPORT.md) |
| Literature | [Topic guide and principal studies](literature/README.md); [bibliography](literature/references.bib) |

Quick inspection requires no software: open the reports, workbook and numerical index. To check the repository after cloning:

```bash
git clone https://github.com/SHLEW06/econ499r-ai-renewables.git
cd econ499r-ai-renewables
bash replication/run_all.sh inspect
```

For estimation, obtain the team's data bundle (no public download URL is recorded), install the [documented environment](replication/environment/README.md), then follow the replication guide. The public repository alone does not contain all inputs. Full automatic reproduction has not been established.

Repository map: `paper/` manuscript upload instructions; `presentation/` graphics; `data/` provenance and workbook; `code/` preparation, estimation and reporting; `experiments/` substantive indexes; `results/` immutable numerical records and reports; `literature/` references; `replication/` workflow, specifications and checks; `archive/` development history.

Cite this repository using [CITATION.cff](CITATION.cff), identifying the commit or release used. Data access and licensing restrictions are documented in [data documentation](data/documentation/data_access_details.md); known historical concerns are in the [separate audit](replication/verification/PRIVACY_AND_LICENSING.md).
