# Replication guide

## Quick inspection

Read the [research reports](../results/main_results/README.md), [master workbook](../data/processed/master_data.xlsx), [experiment catalog](../experiments/README.md), [numerical sources](../results/2026-12-02/finalize/paper_numbers.md) and [post hoc summary](../results/2026-12-02/final_tests/13_summary.md). Run `bash replication/run_all.sh inspect` for integrity checks without estimation or private data.

## Main replication

1. Clone the repository and install the [recorded environment](environment/README.md).
2. Obtain the team data bundle as described in [data access](../data/README.md). No public bundle URL is recorded. Extract into the root, preserving `data/raw/`, `data/out/` and side-table paths. Market inputs and licensed/manual materials may require separate access.
3. Run `bash replication/run_all.sh verify` to verify input checksums and package availability. Extra local downloads are informational and not hash-verified by the manifest.
4. Run `bash replication/run_all.sh main`. This creates a new isolated workspace under `replication/work/`, links existing data for read-only estimation, copies the canonical code/results and executes the baseline, controls update and Fang checks. The original numerical directories remain untouched. Existing historical-date inputs remain available within the workspace. It does not acquire or rebuild data.
5. Use the [comparison instructions](verification/REPORT.md) to compare the rerun coefficients and numerical index against the committed baseline. New estimates are never silently promoted to canonical results.

## Full replication and construction

A completely automatic from-source workflow has not been verified. Start from a separate checkout or independent copy of the data; do not run data-building commands against the canonical local bundle. Data-building drivers write derived inputs and some utilities contain historical-date dependencies. Exact source vintages and manual files matter.

Execution order is documented in the preserved [research companion, replication section](research_companion.md#14-reproducing-the-results), [source-specific receipts](../data/receipts/README.md), [workbook receipt](../data/receipts/master_workbook.md) and [method register](specifications/original_experiment_register.md). The audit's [dependency map](verification/dependency_map.csv) records pre-move literal references; [file mapping](verification/file_mapping.csv) translates them to current paths. This is a static reference audit, not proof that all dynamic dependencies were discovered.

The ordered stages are: source-specific acquisition → panel/weights (`code/data_preparation/build_panel.py data/raw data/out`) → Fang/extension/driver side tables → baseline TWFE and controls update → mediation and both spatial drivers → robustness and spillover timing → Fang published test and its net-producer/finalize checks → by-type/national-driver/index extensions → Fang-focused tables and Step 0, main retest, DML, reporting, 11b tables/follow-up → review-response checks → final-test data and Epoch treatment → input/EPU verification → measurement-error gate → F13 A/B/C/D/E/G and C-timing → advanced base/F1/F2/F3/F4/F56/F7/F8/F9/F10/collect → global BH and final report → numerical index → figures, workbook and reports.

Use the substantive [experiment READMEs](../experiments/README.md) to select code and result records. Consult original logs for exact arguments and manual intermediate steps; historical `--date` values in code identify fixed input snapshots, not permission to overwrite them. The numerical-index builder reads multiple frozen result dates, so rebuilding the index verifies provenance rather than an entirely new rerun.

Known limits: incomplete full environment lock; unavailable original GDP base-year input; Queued Up unavailable; licensing restrictions on Nasdaq/Bloomberg and publisher files; manual source coding; historical-date dependencies; a known fect insufficient-preperiod failure; and documented market-audit loading mismatches. Preserve failed rows and diagnostic disagreements. See [verification](verification/REPORT.md) for checks actually performed in this reorganization.
