#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHON=${PYTHON:-python3}
mode=${1:-inspect}
case "$mode" in
 inspect) exec "$PYTHON" replication/verification/check_package.py ;;
 verify)
  "$PYTHON" code/tables_and_figures/verify_data.py
  Rscript code/utilities/packages.R check
  ;;
 main)
  "$PYTHON" code/tables_and_figures/verify_data.py
  Rscript code/utilities/packages.R check
  mkdir -p replication/work
  work=$(mktemp -d "$PWD/replication/work/main-XXXXXXXX")
  "$PYTHON" - "$PWD" "$work" <<'PY'
import sys,shutil
from pathlib import Path
root,work=map(Path,sys.argv[1:])
for name in ['code','results','replication/verification/early_reference']:
 shutil.copytree(root/name,work/name)
(work/'data').symlink_to(root/'data',target_is_directory=True)
PY
  cd "$work"
  day=$(date +%F)
  test ! -e "results/$day" || { echo 'Choose a date not already present in the copied baseline.'; exit 1; }
  Rscript code/state_panel_analysis/baseline_two_way_fixed_effects.R --date "$day"
  Rscript code/state_panel_analysis/baseline_controls_update.R --date "$day"
  Rscript code/fang_replication/verify_fang_starting_estimates.R --date "$day"
  Rscript code/fang_replication/fang_published_specification.R --date "$day"
  Rscript code/fang_replication/04h2_fang_net_producer.R --date "$day"
  Rscript code/fang_replication/04h3_fang_finalize.R --date "$day"
  printf 'Rerun outputs retained in %s/results/%s\n' "$work" "$day"
  ;;
 full) echo 'Full replication requires source-specific and manual stages. See replication/README.md; no automatic success is claimed.'; exit 2 ;;
 *) echo 'Usage: bash replication/run_all.sh inspect|verify|main|full'; exit 2 ;;
esac
