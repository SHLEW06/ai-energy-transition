# Verification report

Baseline: commit `7776475a499c33135ca010415012e58e87d649a9`. Backup branch: `backup-pre-reorganization-2026-12-16`. Cleanup branch: `cleanup/academic-replication-package`. No merge, push, tag update or history rewrite is part of this work.

## Preservation and structure

All 992 original tracked files are accounted for by [the complete mapping](file_mapping.csv), including 378 moved files. Original sizes and SHA-256 values remain in [the baseline inventory](original_tracked_files.csv). Numerical outputs, data registries/manifests, original research report PDFs/HTML, workbook and presentation graphics were preserved byte for byte. Documentation and executable path references changed; data values and specifications were not intentionally changed. [File purposes](file_purposes.csv), [original dependencies](dependency_map.csv), [current dependency locations](current_dependency_map.csv), [duplicates](duplicate_files.csv), [archive decisions](AUDIT.md) and [the directory tree](DIRECTORY_TREE.md) document the reorganization.

The `v1.1-final` tag object remains `dda632f31cfa7dde045707dd0b137b7dfabf81f1`; `v1.0-final` remains `f2069bde44916ca5311d81262e727a8640bf1a24`. The immutable original tag trees remain accessible through Git.

## Checks actually performed

| Check | Result |
|---|---|
| Data manifest | PASS: 341/341 inputs, no missing/size/hash mismatches. 133 additional local files were informational and not covered by the manifest; 1,630 unused raw files also present |
| Original R package pins | PASS: all 16 package versions match recorded pins |
| R syntax, Python syntax, notebook JSON | PASS for all original tracked scripts/notebooks after relocation |
| Links and staging | 185 Markdown pages checked: zero unresolved local link destinations; whitespace check passes; no private/local draft paths selected for staging |
| Baseline H1 rerun | Six rows match; estimates, SEs, p-values and N unchanged |
| Fang starting-number gate | Four rows match: +0.0348 archive, −0.0188 current, −0.0419 trend, +0.298 pet-care placebo |
| Fang published/bridge/finalize drivers | 560 result rows match the committed baseline, including adjusted estimate −0.0478617219 (−0.0479) |
| Published +0.0531 | Preserved published benchmark, not claimed to be reproduced; original replication gap remains |
| EIA accounting contribution | Recalculated from recorded old-basis/current/archive coefficients: 0.6063337606, approximately 61%; this is source arithmetic, not a new econometric analysis |
| Numerical source index | Rebuilt 584 rows. Identical after normalizing five specification-location strings; no numerical/content differences otherwise. Original committed index remains untouched |
| Final panel-cell verification | Fresh 91-row output identical to baseline; all 91 match |
| Market event study and co-movement | Fresh reruns: 252 event-study rows, 40 Chow rows, 150 lead/lag rows, 166 audit comparisons and 2,284 rolling-loading rows match all baseline cells within 1e-9 relative / 1e-10 absolute tolerance |
| Measurement error and quantile bootstrap | Seven attenuation rows, ten gate rows and all 18 quantile rows match all baseline cells; 999 draws per registered bootstrap, no reported non-converged draws. The historical NAICS-step discrepancy remains: expected 0.892 vs recorded/reproduced 0.894 (non-stop item under X13-2) |
| Planned-wind timing | Three fresh timing rows match; interaction −0.227, p 0.237 |
| Global BH | Recomputed from frozen original model rows in a separate workspace; 6/212 before support exclusions and 2/194 after exclusions reproduced. This is multiplicity recalculation, not a fresh estimation of all 299 tests |
| Figure generation | All 14 figures generated in scratch space. The Fang ladder is byte-identical. Thirteen others differ at pixel level despite matching dimensions; the rendering discrepancy is unresolved, so original figures remain canonical and unchanged |
| Historical privacy/credential scan | Historical sensitive filenames confirmed; credential pattern scan found no matches in reachable historical blobs. This is not a certification that no sensitive content exists |

Detailed comparisons are in [full-cell comparison](full_cell_comparison.csv), [numeric comparison](rerun_comparison.csv), [figure comparison](figure_comparison.csv), [historical path scan](historical_sensitive_paths.csv), [credential scan](credential_pattern_scan.csv) and [separate privacy/licensing assessment](PRIVACY_AND_LICENSING.md). Reproduction used the existing local data and installed R environment. Python reporting used `/opt/anaconda3/bin/python3` (the default Python lacked pandas/openpyxl/matplotlib); no packages were installed or upgraded.

## Repeat the checks

From the repository root:

```bash
bash replication/run_all.sh inspect
PYTHON=/path/to/your/python bash replication/run_all.sh verify
PYTHON=/path/to/your/python bash replication/run_all.sh main
python3 replication/verification/compare_results.py replication/work/main-XXXXXXXX/results/YYYY-MM-DD
```

Use the actual workspace/date printed by the main command. Comparison checks available outputs only; absent optional experiments are not considered reproduced. Main replication does not rebuild input data. Scratch outputs and execution logs remain local under `replication/work/` and `/tmp/econ499r-*.txt`; CSV comparison records are committed.

## Limits and retained disagreements

The complete pipeline was not rerun from original downloads, nor were all mediation/spatial/DML/full audit families re-estimated. Full source construction includes manual inputs, licensed data, historical snapshots and a partly unpinned later environment. The initial isolated main invocation refused an existing scratch date; rerunning after separating that scratch output completed successfully. A first BH invocation used the wrong working directory and failed before changing canonical outputs; its isolated rerun succeeded.

Original limitations remain: the published Fang coefficient is not recovered; archived 2012-dollar GDP is unavailable; Queued Up was not obtained; fect P1–P3 lacked pre-period support; some market-audit loading definitions do not match exactly (141/166 audit values match, including 84/84 event-day returns); weak AI measures and future-AI/placebo tests limit identification. Original failed rows and post hoc labels remain intact. Bibliographic metadata were transcribed from existing references; live DOI endpoints were inaccessible during this reorganization.

No final manuscript was designated or fabricated. Existing untracked December manuscript drafts and the untracked paper-figure script were left untouched and excluded from this commit. [Upload instructions](../../paper/README.md) specify final PDF, supplement, LaTeX and figure locations.
