# Computational environment

The recorded baseline is Python 3.13 and R 4.6.2. Original Python pins are retained in [requirements.txt](../requirements.txt); R pins and install/check modes are in [packages.R](../../code/utilities/packages.R). No renv lockfile was present; the package list is not a complete lock.

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r replication/requirements.txt
Rscript code/utilities/packages.R check
```

Use `Rscript code/utilities/packages.R` to install missing original packages, or `exact` to request its pins. This file does not install every later experiment dependency. Later drivers additionally use did, fect, synthdid, HonestDiD, quantreg, brms, fwildclusterboot and supporting packages; Python DML uses DoubleML and scikit-learn. These were mentioned in original documentation but lack a complete pinned environment. Consult imports and the original run logs before full replication. Do not interpret a successful baseline package check as full environment validation.

System dependencies: sf requires GDAL, GEOS and PROJ on Linux; workbook finalization uses LibreOffice for recalculating a copy, never for saving the final workbook. Report rendering may require additional browser/LaTeX tooling. Environment availability is recorded in the verification report; no package upgrades were made during reorganization.
