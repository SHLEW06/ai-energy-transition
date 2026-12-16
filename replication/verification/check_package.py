#!/usr/bin/env python3
"""Read-only, standard-library checks for preserved research artifacts and new indexes."""
from pathlib import Path
import csv,hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[2]
def check():
 failures=[];changed=[];immutable=0
 with (ROOT/'replication/verification/file_mapping.csv').open() as f: mapping=list(csv.DictReader(f))
 for r in mapping:
  p=ROOT/r['new_path']
  if not p.is_file():failures.append('Missing original file: '+r['new_path']);continue
  actual=hashlib.sha256(p.read_bytes()).hexdigest()
  protected=(r['old_path'].startswith(('results/','data/','final/reports/','final/figures/','final/figure_data/')) and r['old_path'] not in ['results/README.md'])
  # Data access details and source receipts relocated as documentation may change links only.
  if r['old_path']=='SOURCES.md' or (r['old_path'].startswith('data/') and p.suffix=='.md'):protected=False
  if protected:
   immutable+=1
   if actual!=r['original_sha256']:failures.append('Immutable artifact changed: '+r['new_path'])
  elif actual!=r['original_sha256']:changed.append(r['new_path'])
 with (ROOT/'experiments/experiment_catalog.csv').open() as f:exps=list(csv.DictReader(f))
 for e in exps:
  for k in ['main_code_file','main_result_file']:
   if not (ROOT/e[k]).is_file():failures.append(e['experiment_name']+': missing '+e[k])
  if not (ROOT/'experiments'/e['directory']/'README.md').exists():failures.append('Missing experiment README: '+e['directory'])
 # Current entry pages must have valid local link destinations. Historical text has a separate audit.
 pages=[ROOT/'README.md',ROOT/'paper/README.md',ROOT/'presentation/README.md',ROOT/'data/README.md',ROOT/'code/README.md',ROOT/'experiments/README.md',ROOT/'results/README.md',ROOT/'results/main_results/README.md',ROOT/'literature/README.md',ROOT/'replication/README.md',ROOT/'replication/verification/REPORT.md',ROOT/'archive/README.md']
 pages+=list((ROOT/'experiments').rglob('README.md'))
 for p in pages:
  if not p.exists():failures.append('Missing entry page: '+str(p.relative_to(ROOT)));continue
  for raw in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)\)',p.read_text()):
   if re.match(r'[a-zA-Z]+:|#',raw):continue
   target=raw.split('#')[0]
   if not (p.parent/target).exists():failures.append('Broken entry link: '+str(p.relative_to(ROOT))+' -> '+raw)
 # Verify tag objects have not moved without inspecting or changing working-tree files.
 import subprocess
 baseline=json.loads((ROOT/'replication/verification/baseline.json').read_text())
 for tag,obj in baseline['tags'].items():
  if subprocess.check_output(['git','rev-parse',tag],cwd=ROOT,text=True).strip()!=obj:failures.append('Tag changed: '+tag)
 print(f'{len(mapping)} original files accounted for; {immutable} protected artifacts checked; {len(exps)} experiment entries checked; {len(changed)} documentation/code files mechanically updated.')
 for x in failures:print('FAIL:',x)
 print('RESULT: '+('FAIL' if failures else 'PASS'))
 return bool(failures)
if __name__=='__main__':sys.exit(check())
