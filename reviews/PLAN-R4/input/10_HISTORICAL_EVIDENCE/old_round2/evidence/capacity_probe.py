"""Isolated v1 capacity counterexample; not a v2 implementation or acceptance test.

Prediction recorded before execution: a validated v1 store just below the reader's
32 MiB cap can accept a valid record via update(), write above that cap, and then
be rejected by read_store(). All generated data stays beside this script.
"""
from pathlib import Path
import argparse
import copy
import hashlib
import importlib.util
import json
import platform
import sys
from types import SimpleNamespace

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--source-root', type=Path, required=True)
args = parser.parse_args()
SOURCE = args.source_root / 'scripts/experience.py'
BASELINE = args.source_root / 'memory/experience.json'
OUT = HERE / 'capacity_data'
OUT.mkdir(exist_ok=False)
spec = importlib.util.spec_from_file_location('reviewed_experience_v1', SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
template = json.loads(BASELINE.read_text(encoding='utf-8'))['records'][0]
template = copy.deepcopy(template)
for key in ('symptom', 'action', 'outcome', 'applicability', 'exclusions'):
    template[key] = '测' * 2000
template['issue_key'] = 'isolated-capacity-counterexample'
template['corrects'] = ''
template['tags'] = ['capacity']

def record(i):
    result = copy.deepcopy(template)
    result['record_id'] = f'capacity-{i:06d}'
    module.validate_record(result)
    return result

def serialized(records):
    return (json.dumps({'schema_version': 1, 'records': records},
                       ensure_ascii=False, indent=2) + '\n').encode('utf-8')

limit = 32 * 1024 * 1024
one = len(serialized([record(0)])) - len(serialized([]))
count = limit // one
records = [record(i) for i in range(count)]
payload = serialized(records)
while len(payload) > limit:
    records.pop()
    payload = serialized(records)
while len(serialized(records + [record(len(records))])) <= limit:
    records.append(record(len(records)))
    payload = serialized(records)
store = OUT / 'store.json'
store.write_bytes(payload)
before = {'bytes': len(payload), 'sha256': hashlib.sha256(payload).hexdigest(),
          'records': len(module.read_store(store))}
incoming = OUT / 'incoming.json'
incoming.write_text(json.dumps(record(len(records)), ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
result = module.update(SimpleNamespace(command='record', entry=incoming), store)
after_raw = store.read_bytes()
try:
    module.read_store(store)
    after_read = {'accepted': True}
except ValueError as exc:
    after_read = {'accepted': False, 'exception': type(exc).__name__, 'message': str(exc)}
result_doc = {
    'test_id': 'ROOT-CAPACITY-01',
    'scope': 'current v1 helper with generated data; no installed skill or real memory changed',
    'prediction': 'update succeeds above the reader cap, then the same reader rejects its own saved store',
    'python': platform.python_version(), 'platform': platform.system(),
    'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'reader_limit_bytes': limit, 'before': before, 'update_result': result,
    'after': {'bytes': len(after_raw), 'sha256': hashlib.sha256(after_raw).hexdigest(), 'read_result': after_read},
    'prediction_confirmed': before['bytes'] <= limit < len(after_raw) and not after_read['accepted'],
}
(HERE/'capacity_result.json').write_text(json.dumps(result_doc, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(result_doc, ensure_ascii=False, indent=2))
