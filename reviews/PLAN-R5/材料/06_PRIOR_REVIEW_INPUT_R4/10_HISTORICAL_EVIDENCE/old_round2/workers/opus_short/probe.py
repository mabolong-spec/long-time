#!/usr/bin/env python3
"""Small existing-v1 probes only; no v2 implementation."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = Path('/workspace/scratch/3d7661f5293b/long_task_handoff_20261203/source_snapshots/continue-long-tasks/scripts')
RUN = ROOT / 'probe_run'
RUN.mkdir(exist_ok=True)
for name in ('experience.py', 'task_state.py'):
    shutil.copyfile(SOURCE / name, RUN / name)

logs = []
def call(script, *args):
    command = [sys.executable, str(RUN / script), *map(str, args)]
    result = subprocess.run(command, cwd=RUN, capture_output=True, text=True, timeout=10)
    item = {'command': command, 'returncode': result.returncode,
            'stdout': result.stdout, 'stderr': result.stderr}
    logs.append(item)
    return item

def save(name, data):
    path = RUN / name
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return path

v1 = save('experience_v1.json', {'schema_version': 1, 'records': []})
v2 = save('experience_v2.json', {'schema_version': 2, 'records': []})
normal = call('experience.py', 'scopes', '--store', v1)
incompatible = call('experience.py', 'scopes', '--store', v2)
plan = {
    'task_id': 'OB-01-empty-ready-not-done', 'goal': 'Isolated source check',
    'core_version': '1.0', 'plan_ref': str(RUN / 'plan.json'),
    'constraints': ['No real work or external effects'],
    'authorization': ['Only write the OB-01 worker probe directory'],
    'runtime': {'mode': 'synthetic'}, 'budgets': {'max_attempts_per_batch': 1},
    'batches': [{'id': 'B1', 'objective': 'Synthetic check', 'inputs': [],
                 'outputs': ['synthetic.txt'], 'depends_on': [],
                 'criteria': [{'id': 'C1', 'text': 'Synthetic output exists'}]}]
}
plan_path = save('plan.json', plan)
state_path = RUN / 'state.json'
if state_path.exists():
    raise SystemExit('Refusing to overwrite a prior probe run')
init = call('task_state.py', 'init', '--state', state_path, '--plan', plan_path)
claimed = call('task_state.py', 'claim', '--state', state_path, '--batch', 'B1')
aid = json.loads(claimed['stdout'])['attempt_id']
failed = call('task_state.py', 'resolve', '--state', state_path, '--attempt', aid,
              '--outcome', 'failed', '--evidence', 'Synthetic terminal failure; no worker was launched')
shown = call('task_state.py', 'show', '--state', state_path, '--brief')
brief = json.loads(shown['stdout'])
summary = {
    'python': sys.version,
    'source_sha256': {name: hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
                      for name in ('experience.py', 'task_state.py')},
    'cli_calls': len(logs),
    'v1_normal_read_exit': normal['returncode'],
    'v2_refused_exit': incompatible['returncode'],
    'v2_refused_message': incompatible['stderr'].strip(),
    'empty_ready': brief['next_eligible'] == [],
    'unfinished_status': brief['batches'][0]['status'],
    'all_expected_observations': normal['returncode'] == 0 and incompatible['returncode'] == 2
        and 'unsupported schema_version' in incompatible['stderr']
        and brief['next_eligible'] == [] and brief['batches'][0]['status'] == 'failed'
        and all(log['returncode'] == 0 for log in (init, claimed, failed, shown)),
    'limits': ['Only existing v1 source behavior', 'No host or v2 implementation tested']
}
save('command_log.json', logs)
save('summary.json', summary)
print(json.dumps(summary, ensure_ascii=False, indent=2))
