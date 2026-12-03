# 1.1 状态辅助的最小可实施契约（设计，未实现）

范围：补验收失效、滚动计划、停止派发、恢复视图与计数口径。继续使用一个 JSON 状态、单协调者和现有宿主。不是新增调度服务，不宣称恰好执行一次。

## 1. 状态分层与函数

保留 `schema_version`、文件写入 `revision`、`plan.core_version`，新增独立 `plan_revision`。不要复用一个数字表示四种版本。

| 最小结构 | 含义与边界 |
| --- | --- |
| `task_control: active / paused / cancelled` | 是否允许新派发；不描述远端执行者是否已停止。完成由验收记录判定，避免 cancelled 被误当成功。 |
| `plan_history` | 修订号、理由、依据、旧/新计划哈希及可恢复的变更内容。保留已尝试批次的旧规格。 |
| 每个 attempt 的 `plan_revision`、`spec_digest`、`input_acceptances` | 记录当时按什么标准、用了哪些上游验收身份启动。输入身份引用历史 acceptance，不要求那份旧 acceptance 今天仍有效。 |
| 每批 `acceptance` 与 `acceptance_changes` | 当前有效性 `valid / needs-review / revoked`、关联 attempt/receipt、规格身份、产物身份、证据、理由。旧回执不覆盖。没有完成过的批次 acceptance 可为空。 |
| attempt 的执行观察 | `running / unknown / quiescent / not-started` 及依据、观察时间。与 outcome 分开；“结果 unknown”不自动等于“仍运行”，也不自动等于“已停止”。 |
| `plan_state: active / cancelled / superseded`（按需） | 计划中的某项是否仍属必需范围；取消不是完成，历史状态保留。可以由修订记录派生，不要求冗余双写字段。 |
| `budget_group`（默认 batch id） | 相同逻辑工作/修正的投入归属，防用 repair/replacement 新名字清零。 |
| `core_manifest`、`runtime_contract` | 已固定核心的哈希/入口；真实宿主关联字段、查询范围、等待与持久入口。经验数据不进入核心指纹。 |

建议提取四个小函数，所有读写入口复用：

```python
def is_accepted(state, bid):
    # 当前计划仍需要该工作；当前验收 valid；规格和产物身份相符；
    # 实际使用的上游 acceptance 仍有效且身份未被替换。
    ...

def claim_blockers(state, bid, isolation=None):
    # task control / plan state / dependencies / budget / possible writers /
    # unresolved effects / approval boundary；返回结构化理由，供 claim 和 next 共用。
    ...

def invalidate_acceptance(state, bid, reason, evidence):
    # 追加撤回记录；沿 input_acceptances 标记已消费者 needs-review；
    # 没有输入身份的旧状态保守沿 DAG 标记后代；无关分支保留。
    ...

def recovery_view(state, batch=None, limit=5):
    # 只读、有界；由同一状态生成恢复/交接/预算/查询提示。
    ...
```

`is_accepted()` 是语义判断入口的名称，不表示脚本能读懂真实产物。版本匹配由结构检查，领域真实性仍须协调者实际核验。可哈希文件用 hash，可用远端版本号时用版本号；仅有可变路径的产物身份记为未知，不能因此自动承继验收。

### load_state 必须同步修正的两点

1. 不再使用“任何有 attempts 的批次，其上游当前 status 必须 completed”作为全局读取条件。那会让合法撤回验收变成文件损坏。改校验历史 input_acceptances 引用存在、当时规格匹配、当前 claim 时另行要求上游有效。
2. 以前 attempts[:-1] 只允许 failed/needs_fix/not-started。为原批次修复允许历史 completed 留存，但下一次 claim 前必须有明确的验收撤回/修正依据。保留每个 attempt 的 completed 回执终态规则。

## 2. 完成后发现错误

增加 `invalidate --batch B1 --evidence E --reason R`。这不改原 completed receipt，也不假称原执行没发生；只撤回该产物作为当前依据的资格。

同一目标、相同条件的修复用原 batch 再 `claim --evidence E2`，沿原 budget_group 计数。新 attempt 会冻结原规格；在修正成功前 B1 不满足依赖。不把 B1 自己加到 depends_on，不要求被撤回结果先有效才能修复。

已完成的下游分两种：未消费被纠正输入者不变；曾消费者变 needs-review。上游修复完成不自动恢复下游。用 `revalidate --batch B2 --receipt R` 明确记录对当前输入身份和原条件重新核验；需要重做则撤回并在原批次建立新 attempt。重验同一历史产物不算新派发；实际修复工作仍受投入边界控制。

若原修正已改变目标/条件，则由 `amend` 创建替代批次，保留 `replaces` 关系；不允许通过新 id 隐去同一问题的累计投入。先实现原批次修复即可，repair_for 不必成为所有修复的必填新层级。

最终整体验收可用一个普通 final 批次，沿用 receipt/checks 规则。它必须依赖本次计划仍必需的工作。新增工作或撤回相关验收后，原 final 也待复核；如果 final 已开始且其输入/范围必须改变，保留旧 final，用显式替代 final 承接。这样无需再建一套评分系统。

## 3. amend 与取消

`amend --plan P --evidence E` 的变更集须先计算、校验，全部通过才原子提交：

- 可追加批次；可细化没有 attempt 的批次；可调整预算；可取消尚未开始的工作，并同步修正未开始的依赖者。不能出现未知依赖、环、还指向取消项的必需工作。
- 已有 attempt 的目标、criteria、输入输出和 depends_on 不原地替换。采用重验、原批次修复或显式替代关系；其历史规格继续可读。
- 取消工作保留记录，不计 completed。已启动工作若被取消，停止新增派发、记录需处理的真实执行者；迟到报告可以留档，不自动成为新计划的完成证据。
- 全局约束/授权修改必须保留来源和旧快照。收紧约束可能影响正在运行的工作，需要真实协调；脚本收到一段 authorization 字符串不等于用户真的扩大授权。
- 新限额低于已消耗量时，允许保留历史并禁止后续消耗；不要用新限额把历史状态判坏。上调限额记录原因和授权来源，不默默给失败任务续命。
- 追加/取消/替代使 final 所覆盖的计划改变时，更新未启动 final 或创建关联的新 final，不能沿用旧的“全任务完成”。

`control --status paused|cancelled --evidence E` 只阻止新 claim。finish、真实状态查询、确认停止、保存已有成果仍允许。恢复 active 必须有与用户原指令一致的依据；用户取消的任务不能自动重启。`next` 在暂停/取消时返回 `stop-dispatch`，同时列出仍在运行或效果未核清的项，避免隐藏善后。

用户要求某一阶段审阅时，可在未启动批次加入 `gate=user` 和相应授权记录；已有清楚授权直接复用，不制造每批确认。若采用 gate，不仅凭任意非空 `--approval` 当成真实用户决定。此功能可随 amend 一起实现，也可先靠持久 paused 状态满足当前需求。

## 4. 未知结果、安全续做与超时

默认仍只允许一个实际正在执行或可能仍在写的批次。不要放开正常多批并行来掩盖 unknown 问题。

允许候选 B 在 A 结果未知时续做，必须同时满足：

1. A 已有可靠的停止/静止证据，或宿主真正提供隔离输出与写入排斥；当前最小实现优先只支持前者。
2. B 不依赖 A 的未验收结果，所有输入验收均有效。
3. A 仍待核清的本地写入和外部效果，对 B 的读取、输出、外部动作范围无影响；协调者留下针对 A/B 的隔离依据。不能仅凭 depends_on 为空或不同文件名推断。

可以用 `claim --isolation <证据文件>` 表达这个有限例外，结构化记录相关 attempt ids、候选 batch、已核查范围和证据。`claim_blockers()` 只在记录仍适用于当前计划/尝试时放行；缺材料则继续阻断。脚本不会替代真实隔离核验。

`stale_minutes` 最多影响 `next` 给出 reconcile 提示，不能改状态、退还预算或判失败。`worker 不可达`、缺 started、旧 timestamp 都不能证明操作没发生。started/report 可作为辅助线索；report 仍需实际验收。local 并不意味着可盲重放。

## 5. 派发拒绝与工作投入

明确在文档写出这是 **计数政策变更**。若本轮采用拆分：

- `work_attempts_used` 计所有已领取且尚不能证实未启动的尝试，包括 dispatching、unknown、blocked、running、failed、needs_fix、completed。
- 只有有可靠依据确认未启动的 attempt，才从工作次数扣除并计入 `dispatch_rejections_used`。unknown 不退款，失败工作不冒充未启动。
- 两个上限均在 claim 时检查；例如工作上限 3、拒绝上限 5。第 5 次明确拒绝后，第 6 次 claim 拒绝；不是无限重试。具体数字为默认工作约定。
- 全部按 budget_group 累计，取消/替代/修正不清空。新依据和资源恢复后仍可能需要有记录的预算修订。
- 同一执行者内补证/修复不会自动增加派发次数。沿用真实宿主已有的时间/调用/费用限制；连续无实质新证据就停止重复路线。只增加非空字符串检查不能证明新进展。
- v1 迁移要记录旧计数政策，不默默把历史 rejected 次数全退款。可以保持旧任务原派发政策直到明确修订，新任务采用新政策。

若需要脚本覆盖“同 attempt 真正返工”，最小可加一个区分，而不是把所有重开都算修复：`resolve --outcome awaiting-evidence --purpose inspect-existing|repair --evidence E`。inspect-existing 只补验已有产物；repair 表示又让执行者做一轮实质改动，先登记一条工作轮次并共用 budget_group。派发次数、实质工作轮次、补验次数分别保留，不能互相冒充。对纯补证不机械设三次上限，但同一问题无新证据不得原地空转。

任务全局预算只记录已有真实限制：可选 `max_work_rounds_total`，或宿主提供的时间/调用/费用 usage snapshot（来源、实测时间、已用量、上限）；每次开始新工作或修复前用同一 `budget_blockers()` 判断。没有宿主持续计量/终止能力时，脚本只能在命令边界阻止下一轮，不能保证运行中的执行者绝不超额。未知用量保留未知，不填假数、不暗示已经存在全局硬上限。若不引入工作轮次计数，也须明确当前实现仅限制派发，抗空转仍由进展规则与真实宿主限额承担。

## 6. next、packet 与宿主协议

`next` 只读返回一个建议动作及其理由：`dispatch / wait / verify / reconcile / await-user / stop-dispatch / final-acceptance / blocked`。当前就绪项和待处理项有数量上限；历史完成项只给计数和 `show --batch` 入口。必须包括相关 worker、claim/bind/最后观察时间、证据与 next_action、实际预算余额和阻碍原因。claim 和 next 使用同一 blockers 函数，不能出现视图说可派发而命令拒绝的两套规则。

`packet --attempt A` 从该 attempt 的规格快照和已保存状态生成 JSON，包含目标、全局约束、授权、允许输出范围、输入验收身份、全部条件、IDs、前置交接及报告路径。协调角色限制写为“本批执行者不修改唯一任务状态、不另立总协调者”。如果需要落文件，按 attempt_id 幂等重建即可；不要让派发安全依赖 claim 对 state+packet 的非原子双写。

宿主协议至少明示：

1. **派发前**：claim 及预先确定的可查关联字段先持久到恢复真源；记录保存成功版本。此步失败就不调用派发。
2. **派发时**：将稳定关联字段实际传入宿主支持的 name/tag/idempotency 字段，具体接口已核实才使用。只在本地有 dispatch_key 不够。
3. **派发后**：保存真实 worker id 与宿主回执；绑定前中断按真实关联查询。查无结果只有在宿主保证完整查询且语义明确时才证明未启动。
4. **验收后**：产物、证据和验收状态均到恢复入口才放行依赖批次。保存失败暂停推进。
5. **新会话**：核对核心指纹、状态版本、宿主查询范围与旧协调者是否仍派发。无法确认跨会话能力就明示界限，不靠提醒或定时登记推断能运行。

## 7. 迁移、锁与必要验收

v1 转换先保留原文件及哈希；只生成结构上的 acceptance/历史输入关联，不宣称新做领域核验。缺产物身份的旧验收标为 identity-unknown，不自动恢复其下游。旧文件只读保留，不能与 v2 同时作为可写真源。活动任务先核对实际运行再迁移；核心不悄悄切换。

锁仍不按年龄自动删除。可补主机、PID、进程启动身份和锁拥有者标识以供判断；确认无写者后才清理。`.prev` 可作最后有效快照，但必须正确原子写入且清楚说明不是业务回滚，不得自动恢复后重放。已有版本化持久存储时可直接复用，避免两份备份机制。

实现后的必要验收只覆盖新的实际风险：

1. 上游已验收、下游已运行后撤回：文件仍可读，历史不变，相关结果待复核；无关分支继续有效。
2. 原批修复能认领且沿原预算；修正完成不自动恢复旧下游；显式重验绑定新输入身份。
3. amend 合法追加/未启动细化/取消；拒绝原地改已启动条件；取消后迟到结果不推进新目标。
4. 暂停取消阻止 claim，仍可保存实际结果和处理活动执行者。
5. unknown 且执行者可能运行、共享输出或外部影响不明时均拒绝；已静止、隔离依据充分的独立项可继续；超时本身不放行。
6. 工作与拒绝两种预算的边界、unknown 不退款、预算下调仍能读取历史、换名字不能清零。
7. 冷启动只给恢复入口时能看出 worker/查询字段/阻碍/下一步；next 与 claim 判断一致，packet 可幂等重建。
8. 模拟派发前持久保存失败：没有真实 dispatch；模拟派发成功绑定前中断：按宿主关联查回或保持 unknown。

第 8 项的真实跨会话宿主验证应另做一次受控环境试验；本地模拟不能代替。无需把旧复核程序中“确认旧缺陷”的断言原样当新版通过标准。
