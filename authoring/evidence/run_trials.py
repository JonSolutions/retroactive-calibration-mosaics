"""Root-only local verifier runner; requires /tests mapped to bundled tests and /app writable."""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[2]
TRIALS = ROOT / 'authoring/evidence/trials.json'
sol = ROOT / 'solution/rebuilder.py'
source = pathlib.Path('/app/rebuilder.py')
attacks = ROOT / 'authoring/evidence/attacks'
shallow = ROOT / 'authoring/evidence/shallow'
files = ([('oracle_1', sol), ('oracle_2', sol), ('oracle_3', sol)]
         + [('nop_1',ROOT/'environment/rebuilder.py'),('nop_2',ROOT/'environment/rebuilder.py'),
            ('nop_3',ROOT/'environment/rebuilder.py')]
         + [('cheat_'+p.stem,p) for p in sorted(attacks.glob('*.py'))]
         + [('shallow_'+p.stem,p) for p in sorted(shallow.glob('*.py'))]
         + [('oracle_after',sol)])
existing=[]
if TRIALS.exists():
 existing=json.loads(TRIALS.read_text())
completed={x['name'] for x in existing}
max_new=int(os.environ.get('MAX_TRIALS', '999'))
ran=0
for name, candidate in files:
 if name in completed:continue
 if ran >= max_new: break
 ran += 1
 shutil.copyfile(candidate,source)
 os.chmod(source,0o644)
 start=time.monotonic()
 try:
  p=subprocess.run(['bash',str(ROOT/'tests/test.sh')],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                   timeout=68,check=False)
  summary=json.loads(pathlib.Path('/logs/verifier/ctrf.json').read_text())['results']['summary']
  row={'name':name,'reward':pathlib.Path('/logs/verifier/reward.txt').read_text().strip(),
       'passed':summary['passed'],'failed':summary['failed'],'tests':summary['tests'],
       'entrypoint_returncode':p.returncode,'time_s':round(time.monotonic()-start,2)}
 except subprocess.TimeoutExpired:
  row={'name':name,'timeout':68,'time_s':round(time.monotonic()-start,2)}
 existing.append(row)
 TRIALS.write_text(json.dumps(existing,indent=2))
 print(json.dumps(row),flush=True)
