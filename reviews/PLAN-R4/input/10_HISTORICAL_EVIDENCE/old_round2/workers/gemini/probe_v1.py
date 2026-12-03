"""Read-only-source, isolated v1 behavior confirmation. No v2 implementation."""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[2]
SOURCE = PROJECT / 'long_task_handoff_20261203/source_snapshots/continue-long-tasks'
SNAP = ROOT / 'snapshot'
CASES = ROOT / 'cases'
LOGS = ROOT / 'raw'
for d in (SNAP, CASES, LOGS):
    d.mkdir(parents=True, exist_ok=True)
identities = []
for relative in ('scripts/task_state.py', 'scripts/experience.py', 'memory/experience.json'):
    source = SOURCE / relative
    dest = SNAP / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)
    identities.append({'relative': relative, 'source': str(source), 'copy': str(dest),
                       'bytes': len(source.read_bytes()), 'sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
                       'copy_matches': source.read_bytes() == dest.read_bytes()})

observations = []
calls = []
def write_json(path, value, bom=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((b'\xef\xbb\xbf' if bom else b'') + json.dumps(value, ensure_ascii=False, indent=2).encode('utf-8'))

def run(label, script, *args, encoding=None):
    env = dict(os.environ)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['PYTHONUTF8'] = '0' if encoding else '1'
    env['PYTHONIOENCODING'] = encoding or 'utf-8'
    command = [sys.executable, str(SNAP / 'scripts' / script), *map(str, args)]
    result = subprocess.run(command, env=env, cwd=ROOT, capture_output=True, timeout=15)
    stdout_path = LOGS / (label + '.stdout.bin')
    stderr_path = LOGS / (label + '.stderr.bin')
    stdout_path.write_bytes(result.stdout)
    stderr_path.write_bytes(result.stderr)
    def valid_utf8(raw):
        try:
            raw.decode('utf-8')
            return True
        except UnicodeDecodeError:
            return False
    decode = encoding or 'utf-8'
    record = {'label': label, 'command': command, 'env_overrides': {'PYTHONUTF8': env['PYTHONUTF8'], 'PYTHONIOENCODING': env['PYTHONIOENCODING']},
              'returncode': result.returncode, 'stdout_utf8': valid_utf8(result.stdout), 'stderr_utf8': valid_utf8(result.stderr),
              'stdout_file': str(stdout_path), 'stderr_file': str(stderr_path),
              'stdout_decoded': result.stdout.decode(decode, errors='replace'),
              'stderr_decoded': result.stderr.decode(decode, errors='replace')}
    calls.append(record)
    return record

base_plan = {'task_id':'G-confirm', 'goal':'中文目标与输出', 'core_version':'1.0',
             'plan_ref':'isolated fixture', 'constraints':['只写隔离目录'], 'authorization':['仅本轮隔离记录测试'],
             'runtime':{'mode':'fixture'}, 'budgets':{'max_attempts_per_batch':3},
             'batches':[{'id':'B1', 'objective':'记录转换测试', 'inputs':[], 'outputs':['fixture.txt'],
                         'depends_on':[], 'criteria':[{'id':'C1','text':'结构检查'}]}]}
plan = CASES / 'normal_plan.json'
state = CASES / 'normal_state.json'
write_json(plan, base_plan)
normal = run('01_normal_init','task_state.py','init','--state',state,'--plan',plan)
observations.append({'id':'G-P01','normal_init_rc':normal['returncode']})

bom_plan = CASES / 'bom_plan.json'
write_json(bom_plan, base_plan, bom=True)
bom = run('02_bom_task_init','task_state.py','init','--state',CASES/'bom_state.json','--plan',bom_plan)
seed = json.loads((SNAP / 'memory/experience.json').read_text(encoding='utf-8'))
bom_store = CASES / 'bom_store.json'
write_json(bom_store, seed, bom=True)
exp_bom = run('03_bom_experience','experience.py','query','--store',bom_store,'--task-kind','skill-development','--environment','chatgpt-collaboration')
observations.append({'id':'G-P02','task_bom_rc':bom['returncode'],'task_bom_error':bom['stderr_decoded'],
                     'experience_bom_rc':exp_bom['returncode']})

dup_plan = CASES / 'duplicate_plan.json'
dup_plan.write_text(json.dumps(base_plan,ensure_ascii=False)[:-1]+',"goal":"后键覆盖"}',encoding='utf-8')
dup_state = CASES / 'duplicate_state.json'
dup = run('04_duplicate_task_key','task_state.py','init','--state',dup_state,'--plan',dup_plan)
dup_store = CASES / 'duplicate_store.json'
dup_store.write_text('{"schema_version":1,"records":[],"records":[]}',encoding='utf-8')
dup_exp = run('05_duplicate_experience_key','experience.py','scopes','--store',dup_store)
observations.append({'id':'G-P03','task_duplicate_rc':dup['returncode'],
                     'stored_goal':json.loads(dup_state.read_text(encoding='utf-8'))['plan']['goal'],
                     'experience_duplicate_rc':dup_exp['returncode'],'experience_error':dup_exp['stderr_decoded']})

for enc in ('cp1252','gbk'):
    for script,args,short in (
        ('task_state.py',('show','--state',state),'task'),
        ('experience.py',('query','--store',SNAP/'memory/experience.json','--task-kind','skill-development','--environment','chatgpt-collaboration'),'experience')):
        entry=run('06_'+short+'_'+enc,script,*args,encoding=enc)
        observations.append({'id':'G-P04-'+short+'-'+enc, 'returncode':entry['returncode'],'stdout_utf8':entry['stdout_utf8'],
                             'stderr':entry['stderr_decoded']})

claim = run('07_claim','task_state.py','claim','--state',state,'--batch','B1')
aid = json.loads(claim['stdout_decoded'])['attempt_id']
running = run('08_normal_running','task_state.py','resolve','--state',state,'--attempt',aid,'--outcome','running','--worker','fixture-worker','--evidence','synthetic observation for transition only')
receipt = CASES/'uncertain_receipt.json'
write_json(receipt,{'task_id':base_plan['task_id'],'batch_id':'B1','attempt_id':aid,'status':'uncertain','summary':'synthetic unknown','artifacts':[],'checks':[],'side_effects':[],'next_action':'inspect'})
uncertain = run('09_finish_uncertain','task_state.py','finish','--state',state,'--receipt',receipt)
resume = run('10_uncertain_running','task_state.py','resolve','--state',state,'--attempt',aid,'--outcome','running','--worker','fixture-worker','--evidence','new synthetic observation')
observations.append({'id':'G-P05','normal_resolve_running_rc':running['returncode'], 'uncertain_receipt_rc':uncertain['returncode'],
                     'uncertain_resolve_running_rc':resume['returncode'],'error':resume['stderr_decoded']})

empty_store = CASES/'empty_store.json'
write_json(empty_store,{'schema_version':1,'records':[]})
empty = run('11_existing_empty_store','experience.py','scopes','--store',empty_store)
missing = run('12_missing_store','experience.py','scopes','--store',CASES/'missing_store.json')
observations.append({'id':'G-P06','existing_empty_rc':empty['returncode'],'missing_rc':missing['returncode'],'missing_error':missing['stderr_decoded']})

nan_plan = copy.deepcopy(base_plan)
nan_plan['runtime']['unused_value'] = float('nan')
nan_path = CASES/'nan_plan.json'
write_json(nan_path,nan_plan)
nan_state = CASES/'nan_state.json'
nan = run('13_nan_task','task_state.py','init','--state',nan_state,'--plan',nan_path)
observations.append({'id':'G-P07','rc':nan['returncode'],'state_created':nan_state.exists(),'error':nan['stderr_decoded'],
                     'interpretation':'read_json permits NaN; atomic_write rejects allow_nan=False before state replacement'})

sys.dont_write_bytecode = True
for script, lock_func in (('task_state.py','write_lock'),('experience.py','locked')):
    spec = importlib.util.spec_from_file_location('probe_'+script[:-3],SNAP/'scripts'/script)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    target = CASES/(script+'.lock_probe_data')
    lock = Path(str(target)+'.lock')
    held = Path(str(target)+'.held_original_lock')
    with getattr(mod,lock_func)(target):
        lock.rename(held)
        lock.write_text('replacement owner',encoding='utf-8')
    observations.append({'id':'G-P08-'+script,'replacement_lock_preserved':lock.exists(),'original_preserved':held.exists()})

v2_store = CASES/'v2_store.json'
write_json(v2_store,{'schema_version':2,'records':[]})
v2 = run('14_v2_refusal','experience.py','scopes','--store',v2_store)
tombstone_store = copy.deepcopy(seed)
tombstone = copy.deepcopy(seed['records'][0])
tombstone.update(record_id='synthetic-retracted', corrects=seed['records'][0]['record_id'],
                 tags=seed['records'][0]['tags']+['retracted'],action='此观察已撤回，勿采用')
tombstone_store['records'].append(tombstone)
tombstone_path = CASES/'tag_tombstone_store.json'
write_json(tombstone_path,tombstone_store)
tagged = run('15_tag_tombstone','experience.py','query','--store',tombstone_path,'--task-kind','skill-development','--environment','chatgpt-collaboration')
observations.append({'id':'G-P09','v2_refused_rc':v2['returncode'],'v2_error':v2['stderr_decoded'],
                     'tag_tombstone_rc':tagged['returncode'],'returned_record_ids':[r['record_id'] for g in json.loads(tagged['stdout_decoded'])['groups'] for r in g['records']]})

report = (PROJECT/'upload/long_task_1.1_independent_design_review.md').read_text(encoding='utf-8')
schema_text = re.search(r'#### 1\. 状态文件 v2 核心结构定义\s+```json\n(.*?)\n```',report,re.S).group(1)
schema = json.loads(schema_text)
write_json(CASES/'gemini_schema_example.json',schema)
cli_names=['init','migrate','show','next','claim','packet','bind','finish','resolve','invalidate','revalidate','amend','control']
observations.append({'id':'G-SCHEMA','cli_names':cli_names,'cli_count':len(cli_names),
    'spec_change_summary':schema['plan_history'][0]['changes_summary'],
    'current_plan_spec_version':schema['plan']['batches'][0]['spec_version'],
    'spec_history_count':len(schema['batches']['B1']['spec_history']),
    'completed_attempt_receipt_count':len(schema['batches']['B1']['attempts'][0]['receipts']),
    'acceptance_change_count':len(schema['batches']['B1']['acceptance_changes']),
    'observation_source':schema['batches']['B1']['attempts'][0]['observation']['source'],
    'runtime_keys':list(schema['plan']['runtime']),
    'normalization_collision':{
       'original':['git -C repository','git -c repository'],
       'normalized':[unicodedata.normalize('NFKC',s).casefold() for s in ['git -C repository','git -c repository']]}})

output={'environment':{'platform':platform.platform(),'python':sys.version,'executable':sys.executable,
                       'scope':'Linux encoding injection; no Windows OS, PATH, Codex loader or worker lifecycle test'},
        'source_identity':identities,'observations':observations,'calls':calls}
write_json(ROOT/'probe_results.json',output)
print(json.dumps({'observations':observations,'call_count':len(calls)},ensure_ascii=False,indent=2))
