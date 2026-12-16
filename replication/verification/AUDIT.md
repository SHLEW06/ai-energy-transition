# Repository audit and reorganization decisions

The pre-move recursive local inventory contained 4,622 files (excluding Git internals and cache directories), including 992 tracked files. Local/private inventory metadata is retained outside Git at `/tmp/econ499r-local-inventory.csv`; it is not a distribution manifest. [Tracked baseline inventory](original_tracked_files.csv) records every original path, SHA-256 and size. [Dependency edges](dependency_map.csv) record 1,780 literal path references; [path/date/read/write references](path_and_date_references.csv) record 3,474 lines for review. Dynamic globbing, computed filenames and manual operations require source-specific documentation as well.

## Inventory and purpose

The baseline comprised 545 result files, 117 logs, 71 analysis/reporting code files, 66 data documentation/audit files, 61 dated documents, 39 starter-package files, 30 historical products, 22 final-product files, 20 prompts, 12 notebooks and root metadata. Raw data, analytical tables, licensed literature, saved chats and manuscript drafts are largely local-only. Final versus historical status was checked against the existing final/results indexes, project conventions, run logs and specification register, rather than filenames alone.

## Decisions

378 tracked paths moved; 614 stayed at established locations. [Every original file maps to one canonical location](file_mapping.csv). Final research reports became descriptive names under `results/main_results/`, the workbook moved to `data/processed/`, and graphics moved to `presentation/`. Code moved by research role; high-value driver names became descriptive. Shared F13 drivers remain shared to preserve behavior and avoid duplication. All dated numerical results, raw-data access paths, checksums, variable registries and source receipts retain their established locations. Dates are metadata beneath descriptive reader-facing experiment indexes.

Historical reports/workbooks moved from `history/` into `archive/preliminary_reports/`; prompts, dated docs/logs and original output indexes moved into `archive/development_logs/`; notebooks and starter references moved into `archive/historical_experiments/` or verification references. They are superseded as navigation or presentation products, not deleted as scientific evidence. Original IDs, specification chronology, deviations and failed results remain available.

[99 byte-identical groups](duplicate_files.csv) were identified. No duplicate was deleted: identical CSVs may be deliberately exported reporting views or historical checkpoints. `data/raw_unused.csv` already documents unused downloads; `_to_delete/` is local-only and has not been removed. Untracked manuscript PDFs/ZIPs and `code/python/paper_figures.py` were left untouched, uncommitted and unselected as final manuscript content.

## Dependency and path policy

R `source()` calls and executable/document/notebook paths were mechanically remapped. Python helpers remain colocated with their importers. Immutable numerical files, source receipts, released report binaries/HTML and historical trace records preserve original path strings where those strings are part of provenance. Use the mapping to resolve them. Later models still read historical result snapshots; there is no claim that changing `--date` rewires every input. No data values or statistical specifications were intentionally changed.

See [verification](REPORT.md) for empirical comparisons, [privacy and licensing](PRIVACY_AND_LICENSING.md) for historical issues and [the final tree](DIRECTORY_TREE.md) for navigation.
