#!/usr/bin/env python3
"""Compare one isolated rerun's result date with the committed numerical baseline."""
import csv,math,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
PAIRS={
 'h1/h1_core.csv':'2026-11-02/h1/h1_core.csv',
 'fang/fang_results.csv':'2026-11-04/fang/fang_results.csv',
 'fang_focus/tables/step0_checks.csv':'2026-11-25/fang_focus/tables/step0_checks.csv',
 'final_tests/verify.csv':'2026-12-02/final_tests/verify.csv',
 'final_tests/f13g_chow.csv':'2026-12-02/final_tests/f13g_chow.csv',
 'final_tests/f13g_event_study.csv':'2026-12-02/final_tests/f13g_event_study.csv',
 'final_tests/f13g_leadlag.csv':'2026-12-02/final_tests/f13g_leadlag.csv',
 'final_tests/f13g_reproduce_audit.csv':'2026-12-02/final_tests/f13g_reproduce_audit.csv',
 'final_tests/f13g_rolling_loadings.csv':'2026-12-02/final_tests/f13g_rolling_loadings.csv',
 'final_tests/f13h_attenuation.csv':'2026-12-02/final_tests/f13h_attenuation.csv',
 'final_tests/f13h_gate.csv':'2026-12-02/final_tests/f13h_gate.csv',
 'final_tests/f13h_quantile.csv':'2026-12-02/final_tests/f13h_quantile.csv',
 'final_tests/f13c_timing_wind.csv':'2026-12-02/final_tests/f13c_timing_wind.csv',
}
def compare(directory):
 records=[]
 for relative,baseline in PAIRS.items():
  path=directory/relative
  if not path.exists():continue
  a=list(csv.DictReader(path.open()));b=list(csv.DictReader((ROOT/'results'/baseline).open()))
  diff=0;n=0
  if len(a)!=len(b):diff+=1
  # Drivers retain row order. Compare every original column; relative tolerance permits platform rounding only.
  for x,y in zip(a,b):
   for field in y:
    n+=1
    if x.get(field)==y[field]:continue
    try:
     u=float(x[field]);v=float(y[field])
     equal=(math.isnan(u) and math.isnan(v)) or math.isclose(u,v,rel_tol=1e-9,abs_tol=1e-10)
    except (ValueError,TypeError,KeyError):equal=False
    if not equal:diff+=1
  records.append([relative,len(a),len(b),n,diff])
 w=csv.writer(sys.stdout);w.writerow(['output','rerun_rows','baseline_rows','compared_cells','differences']);w.writerows(records)
 return 1 if not records or any(r[-1] for r in records) else 0
if __name__=='__main__':sys.exit(compare(Path(sys.argv[1])))
