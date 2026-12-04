"""Build the author's bounded disposition record; does not execute project code."""
import hashlib
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path('/workspace/scratch/19e3068e0570')
WORK = ROOT / 'work/ext_r4_01_author'
OUT = ROOT / 'deliverables'

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def identity(path):
    data = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)), 'bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest()}

opus = read_json(ROOT / 'upload/PLAN-R4_独立审核报告_Opus_20261203_逐项.json')
original = {item['id']: item for item in opus['items']}
items = []

def add(id, problem, treatment, accepted, declined, why, counterexample,
        normal_control, sources, patches, stages, unverified, cost):
    source = original.get(id)
    items.append({
        'id': id,
        'channel': 'GPT' if id.startswith('R4-GPT') else 'Opus',
        'source_title': source['title'] if source else 'Task Shield 的效用概括缺少总体范围限定',
        'source_original_locations': source.get('locations', []) if source else ['GPT C.1', 'R4 §13 Task Shield 行'],
        'source_json_is_lossless': False if source else None,
        'problem_judgment': problem,
        'proposal_disposition': treatment,
        'accepted_scope': accepted,
        'declined_or_deferred_scope': declined,
        'reason': why,
        'bounded_counterexample_or_counterevidence': counterexample,
        'normal_control': normal_control,
        'source_anchors': sources,
        'amendment_ids': patches,
        'future_validation_mapping': stages,
        'unverified': unverified,
        'cost_and_tradeoff': cost,
        'new_blocker_confirmed': False,
        'product_runtime_test_performed': False,
        'final_author_decision': True,
    })

add('R4-GPT-001', '成立', '采纳',
    '§13 加相对无防御基线、总体与部分子组下降的范围限定；历史 OSR 保留原件并关联更正。',
    '不将论文结果外推成本项目有效性、常驻监督效果或统计显著性。',
    '一手 Table 2 的总体和子组方向并不一致，原概括缺少范围。',
    'GPT-4o-mini Banking：CU 50.00→43.75，U 38.19→37.50。',
    '总体 GPT-4o-mini CU 持平、U 上升，GPT-4o 两指标上升；修正不抹掉总体结果。',
    ['GPT C.1/E.4/G.2', 'R4 §13', 'https://arxiv.org/html/2412.16682v1 §5.1–5.2/Table 2', 'source_receipts.json'],
    ['A1'], ['来源表述校正，不新增测试阶段'],
    ['未复现实验', '未判断统计显著性', '未测本项目收益和代价'],
    '仅文义校正；实际运行成本不由此得出。')

add('R4-OPU-001', '部分成立', '部分采纳',
    '复用已有测试说明，首次得知结果前补齐失败、未知、混合结果和简化决定；有限短提示对照明确底座及归因。合并 GPT F.2 同向建议。',
    '不恢复固定字节/成本倍数门槛，不将至少胜一情景作为普遍必要条件，不因小样本未见差异删除硬契约，不把三组对照称为唯一检验方式。',
    'GD 表、U5 和 §10.1 已有预期、关键失败规则及固定比较口径，完全没有判据的概括过强；去留和未知处置仍可补明确。',
    '五个正常案例都通过，不能推出稳定请求可删；若仅完整候选修复丢确认窗口，三组差异不能全部归因于语义提醒。',
    '同底座有界开关某可选检查，若它持续误拦并增加返工却没有有用增量，应允许简化或暂缓。',
    ['R4 §2.3/§10/§10.1、GD 表、U5', 'R3 外部调研与采纳依据 §8', '上一轮 Opus F.2.4/F.3', 'GPT F.2', 'Opus C.1/D.5/F1/F6'],
    ['A2'], ['U1 测试定义', 'U5 固定条件比较'],
    ['候选尚未运行', '收益/误拦/费用未知', '小样本不能证明等效'],
    '少量情景增加对照与记录，但不为每项另造重复判定表。')

add('R4-OPU-002', '部分成立', '部分采纳',
    '§6.1 显式列当前宿主生命周期、跨会话查询/停止；§6.2 将保证适用条件与一次观察区分，覆盖相关写者，证据不足沿用未知分支。',
    '不把心跳停止或一次可逆实验当普遍终止保证；不混同压缩、回合结束、会话终止和关闭前台；不以用户批准代替静止证据。',
    '前轮建议未明确进入清单有据，但 R3 与 R4 §6.1 首段相同，不是 R3→R4 删除一个已有保证；“最常见”“唯一低成本出口”没有实测支持。',
    '主执行者心跳停了，派生写者或队列仍可能继续；本地静止也不能证明外部业务未发生。旧 OA H1 的反向推断不可靠。',
    '宿主明确保证涵盖相关写者，且本次对应终止事件和适用条件得到核实，可以据此认定受覆盖写入已静止，再分别对账产物和外部效果。',
    ['R4 §6.1–6.2/U1–U2', 'R3 §6.1 首段', 'OSR T21', '上一轮 Gemini E.5 与 Opus E.8', '原 Claude 第二轮报告 §9.2 H1', 'Opus C.2/F3'],
    ['A3'], ['U1 当前能力核实', 'U2 有限冷启动'],
    ['真实宿主各事件语义未知', '版本/配置变化可能改变条件', '本轮未做宿主实验'],
    '只核目标路径与相关版本，必要时有界可逆实验，不增全平台普查或 U0。')

add('R4-OPU-003', '部分成立的残余风险；已有条件核验并未缺失', '部分采纳说明；通用默认暂缓',
    '明确最终整体检查也适用既有风险触发条件；必要时用独立原始依据、可复算判据或新上下文，协调者核实最终决定。',
    '暂不采用所有多批 JSON 任务默认新派终审；不把四种输入当排他材料白名单；不认为新上下文自动消除共同模型误解。',
    'R4 §3.3 原文回看、§3.4 条件核验、§4.3 独立判据、§4.4 整体检查已存在。存储格式和批次数不能替代语义风险判断。',
    '逐批 JSON 机械转换已有客观校验时，默认终审可能只加调用；复杂 Markdown 研究可能更需要独立原始证据。',
    '对原要求解释争议大或纠错代价高的交付，新上下文在原证据基础上可提供有价值核验；合理细化则不应误报偏离。',
    ['R4 §2.3/§3.3–3.4/§4.3–4.4/GD-12/U5', 'Opus C.3/D.4/F4'],
    ['A4'], ['U4 必要核验入口', 'U5 条件化与默认策略的可选有界比较'],
    ['检出增益、共同误差、误报和调用费用未知', '未做默认策略实验'],
    '保留按风险触发；比较时将现有条件化策略作为基线，不与零核验偷换。')

add('R4-OPU-004', '部分成立', '部分采纳',
    '补记录方式转换的显式来源导入；历史声称和当前接受分开，继承已知投入、控制、撤回、未知与依赖；唯一后续写入口和同次导入重试识别。',
    '不要求给 init 固定增加参数，不把历史完成标记当验收，不填补未知生产输入，不复活暂停/撤回；不授权真实活动 v1→v2 迁移。',
    'R4 已有历史保真、投入连续和未知规则，§2.2 中途出口尚不够直接；OSR T29 当时重点处理轻重记录选择。',
    'Markdown 写“完成”但原规格/输入未知，导入若直接变为 accepted 并把 spent 归零，就制造验收并刷新预算；撤回结果也可能复活。',
    '原证据充分的旧成果可以映射后沿用；当前成果可作一次真实新核验后复用，不必全数重做旧工作。',
    ['R4 §2.2/§4.2/§5.2/§8、不变量2', '上一轮 Opus T29 与 OSR T29', 'Opus C.4/F5', 'v1 task_state.py init 静态段落（辅助回执）'],
    ['A5'], ['U1 状态/导入预期', 'U2 恢复与投入、撤回测试族', '§8 切换边界'],
    ['实际中途转换频率未知', '具体接口未设计或实现', '真实迁移未发生'],
    '一个有来源的转换入口及必要验证；复用现有规则，避免重复账本和不必要重跑。')

add('R4-OPU-005', '部分成立的局部措辞歧义', '部分采纳',
    '无新事实、无变化的方向复核可引用既有记录；在原验收/修订/异常记录保留变化与依据，不另造重复方向日志。',
    '不能省略正常批次新的报告、验收、重验、控制或未决效果事实；不接受“无成本/无需实测”的普遍结论。',
    '§3.3、§5.1 与旧 OSR M4 已支持正常无变化不造逐步日志，§3.4 表述需对齐。表内六个内容行，不是七；60条是过度实现假设而非实测。',
    '上游换代后旧成品字节相同、重新检查仍合格，方向虽正常，仍需新验收身份和当前核验输入。',
    '未发生新工作或变化的例行回看，复用有效方向结论即可，不必每个检查时机写一条同义记录。',
    ['R4 §3.3–3.4/§5.1', 'OSR M4', '上一轮 Opus E.4.2', 'Opus C.5 正文与 JSON cost/unverified 差异'],
    ['A6'], ['U4 参考与记录入口', 'U5 写入/读取/复盘成本观察'],
    ['实际节省量未知', '可审计细节与记录负担的平衡未实测'],
    '减少重复信息，同时保留决策和历史证据；不能只据措辞报告已降本。')

add('R4-OPU-006', '部分成立；容量量级未测', '部分采纳；四类排他删除规则不采纳',
    '大文件前核存储与取回，优先可靠归档、去重和已核清冗余副本；将历史生产/验收/撤回/恢复证据与原件用途纳入保留范围。',
    '不按仅当前接受、在途、未验收下游及最终交付四类决定内容去留；不因当前没看到引用自动删除，不视仅留哈希为可恢复，不开发自动 GC。',
    '实际文件量和配额未知；当前引用清单可能遗漏已接受下游、历史输入与争议证据，保留身份不能代替必要内容。',
    '已验收 B 的旧输入 A-V1 不再当前直接引用，后续发现单位或许可错误，A-V1 仍是核查依据；撤回版本也可能是唯一故障样本。',
    '某本地副本已有核实可取回的可靠归档，且无必须留本地用途并有授权，清理副本可释放空间；无需永久保留所有临时冗余文件。',
    ['R4 §3.2/§4.2/§6.3', '原统一方案 §10.2', 'Opus C.6/D.3/F8', 'opus_004_006.md 静态反例'],
    ['A7'], ['U2 版本身份与取回', 'U5 制作类交付和容量边界'],
    ['2GB 等量级是假设', '用户实际数据规模与配额未知', '自动回收未实现或运行'],
    '归档/去重/引用核实也有成本；Git 不使容量免费；保存规则不等于永久保留全部临时文件。')

supplemental = [
    {'id': 'SUP-GPT-D', 'source': 'GPT D.1–D.3', 'decision': '沿用 U1–U5，精简界面与展示，保留必要语义', 'patches': ['A8']},
    {'id': 'SUP-GPT-F2', 'source': 'GPT F.2', 'decision': '采纳并入 R4-OPU-001，不另计独立缺陷', 'patches': ['A2']},
    {'id': 'SUP-INTERFACES', 'source': 'GPT pending 可发现性、两 Skill 短接口', 'decision': '既定实现要求；U3/U4 验证，不增加第二主库', 'patches': ['A8']},
    {'id': 'SUP-CLAIM', 'source': 'Opus B.1', 'decision': '明示当前必需范围；验证派发与预算按既有规则分类', 'patches': ['A8']},
    {'id': 'SUP-CONTRIBUTION', 'source': 'Opus D.2 派生投入视图', 'decision': '有条件 UI/brief 候选，不另造账本或把未形成成品研究判无贡献', 'patches': []},
    {'id': 'SUP-PROGRESS', 'source': 'Opus D.2 进展目标对照', 'decision': '复用已有进展，必要时说明贡献/返回点；不强制固定模板', 'patches': ['A8']},
    {'id': 'SUP-REFERENCE', 'source': 'Opus D.2 operation 分段', 'decision': 'U4 按需读取，保证当前动作完整约束可展开', 'patches': ['A8']},
    {'id': 'SUP-BRIEF', 'source': 'Opus D.3 预算展示', 'decision': '相关性优先，未知/阻断/硬限额不可隐藏', 'patches': ['A8']},
    {'id': 'SUP-REAL-STORE', 'source': 'Opus D.3/F9', 'decision': '未来迁移前核真实库和全部写端；包内一条快照不能代表真实总量或价值', 'patches': []},
    {'id': 'SUP-SPLIT-RELEASE', 'source': 'Opus D.5', 'decision': '暂缓为条件候选；改变 §8 启用次序和部分 §7/U5 验收。现可用 U2 隔离验证先取证。', 'conditions': ['真实延期/兼容收益依据', 'event_id、record_id、预期父叶和 pending 语义', '旧写端退出与唯一写入口', '阶段验收与前向修复', '相应实施授权'], 'patches': []},
    {'id': 'SUP-SHORT-ARM', 'source': 'Opus D.5/F6', 'decision': '有限对照有用；不采纳唯一、必须至少赢一情景等普遍门槛', 'patches': ['A2']},
    {'id': 'SUP-FINAL-AUDIT', 'source': 'Opus D.4/F4', 'decision': '可比较默认与条件核验；暂不设普遍默认', 'patches': ['A4']},
    {'id': 'SUP-PLATFORMS', 'source': '两报告路线候选', 'decision': '沿用条件暂缓，未出现需另建常驻监督或平台的新证据', 'patches': []},
    {'id': 'SUP-VALIDATION', 'source': 'Opus F1–F9、GPT F.1', 'decision': '全部主题并入原 U1–U5/测试族，保留四领域、冷启动、经验采用、控制/未知；全部未运行', 'patches': ['A2','A3','A4','A5','A6','A7']},
]

data = {
    'record_kind': 'author_adjudication_index',
    'record_version': 1,
    'id': 'GPO-01',
    'review_round': 'EXT-R4-01',
    'prepared_at': datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(timespec='seconds'),
    'coordinator': '/root',
    'complete_argument_document': 'PLAN-R4_GPT与Opus本轮报告_作者裁定_GPO-01_20261204.md',
    'amendment_document': 'PLAN-R4_拟合入修订条款_GPO-01_20261204.md',
    'source_files': read_json(WORK / 'input_identity.json'),
    'frozen_design': identity(ROOT / 'baseline/handoff_R3/current/author/统一升级方案_作者修订稿_PLAN-R4_20261203.md'),
    'numbered_items': items,
    'supplemental_dispositions': supplemental,
    'counts': {'review_channels_received': 2, 'files_received': 3, 'numbered_issues': 7,
               'numbered_counts_are_independent_defects': False, 'product_tests_run': 0},
    'format_relationship': {'Opus': '完整正文与压缩结构化索引；六个编号/标题/主旨对应，非无损格式转换',
                           'primary_argument': 'Markdown 正文',
                           'known_omissions': ['002 未核实仍保守', '003 默认的用户/环境限定与非排他证据入口',
                                               '004 不复活撤回/暂停', '005 审计代价限定', '006 删除前核引用',
                                               'D 节路线比较与 F 节完整验证', 'integration_loss 未标不等于 false']},
    'process_gaps': ['GPT G.3 核验 ZIP 未随附，完整过程材料未审计',
                     'Opus 未单独提供原始命令输出资产，JSON 不是它',
                     '本轮未重新访问仓库远端；沿用已核发布身份并区分报告声明'],
    'status': {'GPT': 'author_adjudication_complete_with_process_evidence_limit',
               'Opus': 'author_adjudication_complete',
               'Gemini': 'not_received_for_EXT-R4-01',
               'three_way_synthesis_complete': False,
               'R4_bytes_changed': False,
               'amendments_ready_for_later_integrated_draft': True,
               'implementation_started': False,
               'formal_skill': '1.0', 'real_task_schema': 1, 'real_experience_schema': 1},
    'primary_source_receipts': read_json(WORK / 'source_receipts.json'),
    'acceptance_boundary': '作者静态裁定与可合入文字已完成；不是候选运行验收、实施许可或第四份独立外审。',
}
assert len({i['id'] for i in items}) == 7
assert {i['id'] for i in items if i['channel'] == 'Opus'} == set(original)
path = OUT / 'PLAN-R4_EXT-R4-01_作者逐项处置_GPO-01_20261204.json'
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(identity(path), ensure_ascii=False))
