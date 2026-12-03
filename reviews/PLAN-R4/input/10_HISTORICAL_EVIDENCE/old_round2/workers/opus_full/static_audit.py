#!/usr/bin/env python3
"""Read-only source/attachment identity checks; output stays beside this file.

Does not execute the attached probes or either reviewed helper.
"""
import ast
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = Path('/workspace/scratch/3d7661f5293b/long_task_handoff_20261203')
REPORT = Path('/workspace/scratch/3d7661f5293b/upload/09_Claude第二轮独立设计审查报告_完整版.md')

def sha(data):
    return hashlib.sha256(data).hexdigest()

report_bytes = REPORT.read_bytes()
report = report_bytes.decode('utf-8')
rows = re.findall(r'^\| ([^|]+?) \| ([\d,]+) \| `([0-9a-f]{64})` \|$', report, re.M)
identities = []
for name, size, expected in rows:
    if '/' in name:
        path = BASE / 'source_snapshots' / name
    elif name.startswith('00_'):
        path = BASE / 'review_materials' / name
    else:
        path = BASE / 'review_materials' / '审查材料' / name
    raw = path.read_bytes()
    identities.append({'path': str(path), 'bytes': len(raw), 'expected_bytes': int(size.replace(',', '')),
                       'sha256': sha(raw), 'expected_sha256': expected,
                       'match': len(raw) == int(size.replace(',', '')) and sha(raw) == expected})

blocks = re.findall(r'^~~~~python\n(.*?)\n~~~~$', report, re.S | re.M)
code_blocks = []
for index, body in enumerate(blocks, 1):
    ast.parse(body)
    code_blocks.append({'index': index, 'syntax_parsed': True, 'sha256_without_final_newline': sha(body.encode()),
                        'sha256_with_final_newline': sha((body + '\n').encode()), 'executed': False})

issues = sorted(set(re.findall(r'\bF(\d+)\b', report)), key=int)
patches = sorted(set(re.findall(r'\bDP-(\d+)\b', report)), key=int)
optimizations = sorted(set(re.findall(r'\bX(\d+)\b', report)), key=int)
result = {
    'report': {'path': str(REPORT), 'bytes': len(report_bytes), 'lines': len(report.splitlines()), 'sha256': sha(report_bytes)},
    'identity_rows': identities, 'all_identity_rows_match': all(r['match'] for r in identities),
    'identity_row_count': len(identities), 'attachment_code_blocks': code_blocks,
    'coverage_ids': {'F': issues, 'DP': patches, 'X': optimizations},
    'scope': 'Only hashing, JSON reading and Python AST parsing. No reviewed code/probe executed; no host capability tested.'
}
(ROOT / 'static_results.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'report': result['report'], 'identity_row_count': len(identities),
                  'all_identity_rows_match': result['all_identity_rows_match'],
                  'attachment_code_blocks': code_blocks, 'coverage_ids': result['coverage_ids']},
                 ensure_ascii=False, indent=2))
