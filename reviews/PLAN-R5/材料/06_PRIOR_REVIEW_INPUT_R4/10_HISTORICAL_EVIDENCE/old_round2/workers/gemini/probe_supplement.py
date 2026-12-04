"""Additional narrow checks; no production edits or v2 implementation."""
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime

root = Path(__file__).resolve().parent
state = root/'cases/cp1252_init_committed.json'
command=[sys.executable,str(root/'snapshot/scripts/task_state.py'),'init','--state',str(state),'--plan',str(root/'cases/normal_plan.json')]
env=dict(os.environ,PYTHONUTF8='0',PYTHONIOENCODING='cp1252',PYTHONDONTWRITEBYTECODE='1')
p=subprocess.run(command,env=env,cwd=root,capture_output=True,timeout=15)
(root/'raw/16_cp1252_init.stdout.bin').write_bytes(p.stdout)
(root/'raw/16_cp1252_init.stderr.bin').write_bytes(p.stderr)
schema=json.loads((root/'cases/gemini_schema_example.json').read_text(encoding='utf-8'))
times=[schema['created_at'],schema['plan_history'][0]['at'],schema['batches']['B1']['acceptance']['verified_at'],schema['updated_at']]
parsed=[datetime.fromisoformat(x) for x in times]
chinese='中'*80
observations={
 'G-P10':{'command':command,'returncode':p.returncode,'stderr':p.stderr.decode('cp1252'),
           'state_committed_despite_error':state.exists(),'committed_revision':json.loads(state.read_text(encoding='utf-8'))['revision'] if state.exists() else None},
 'G-SCHEMA-TIME':{'timestamps':times,'monotonic_order':parsed==sorted(parsed),'note':'No reversed dated timestamps in the example; claimed_at/bound_at/finished_at remain ellipsis placeholders.'},
 'G-EXCERPT-UNIT':{'fixture':chinese,'characters':len(chinese),'utf8_bytes':len(chinese.encode('utf-8')),'limit':180,
                    'report_len_formula_would_flag':len(chinese)>180,'existing_byte_excerpt_would_truncate':len(chinese.encode('utf-8'))>180}
}
(root/'probe_supplement_results.json').write_text(json.dumps(observations,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(observations,ensure_ascii=False,indent=2))
