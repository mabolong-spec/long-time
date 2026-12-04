# 「长任务持续推进」1.1 实施前第三方独立设计审查报告

- **审查日期**：2026-12-03（Asia/Shanghai）
- **核心审查对象**：`01_统一升级方案_核心审查对象.md`（《长任务持续推进：双审查综合复核与统一升级方案》）
- **基线源码范围**：`continue-long-tasks` 1.0（8 个文件）+ `advance-with-evidence` 0.9-S4-c1（9 个文件），合计 17 个源码快照文件（126,552 字节）
- **本轮执行边界**：仅开展独立设计审查、隔离副本实测与方案修订设计；**未修改、未安装、未替换任何已安装 Skill 或真实经验库**。
- **设计拍板状态**：用户已于 2026-12-03 正式确认全部 3 项核心修订取舍（详见第十二章 12.2 节），本报告第九章与第十一章已升格为**可直接交接执行的 1.1 实施定稿约束**。

> [!IMPORTANT]
> **核心裁定结论：不建议按当前《统一升级方案》原样直接进入 1.1 制作；建议先按本报告第 9 章完成「去重减负与死锁修复修订」（预计仅需一次轻量规格收敛），再一次性进入 1.1 实施。**
> 当前《统一升级方案》大方向正确（保留单协调者与局部升级路线、分离历史回执与当前验收有效性、拒绝“超时即判失败”），但在吸收合并 GPT 与 Claude 两份报告时**新引入了 3 处结构性死锁/自爆机制**（替代批次导致已启动下游级联作废死锁、同路径原地修改产物触发 `is_accepted` 哈希误锁、容量拒绝耗尽预算叠加原批修复锁死），且存在明显的**“第二系统复杂度膨胀”**倾向，同时遗漏了 Windows 实机编码/BOM 与 Codex `openai.yaml` 元数据兼容性等真实工程问题。

---

## 一、ZIP 材料清单、读取完整性与验证边界

### 1.1 压缩包与 9 份顶层文件完整性核验

附件 `long_task_review_20261202.zip` 已在隔离目录完整解压，内部包含 `00_README` 及 8 份审查材料。全部 9 个文件均已全文读取（无未补读截断），实测字节数与 SHA-256 校验值与 `00_README` 声明 **100% 逐字节一致**：

| 序号 | 包内路径 | 字节数 | 行数 | 实测 SHA-256（前 16 位） | 读取与核验状态 |
| :--- | :--- | ---: | ---: | :--- | :--- |
| 00 | [00_README_材料说明与校验清单.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/00_README_材料说明与校验清单.md) | 2,733 | 36 | `0438c3a6156e19eb` | 全文读取 |
| 01 | [01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md) | 52,404 | 497 | `a135e437c04fa5e2` | 全文读取，与 README 哈希一致 |
| 02 | [02_统一方案复核证据_可复跑.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/02_统一方案复核证据_可复跑.md) | 192,440 | 3,514 | `0d8e43e1febfa7e2` | 全文及内嵌 17 个证据块全部提取校验一致 |
| 03 | [03_原始需求与1.0源码审查材料.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/03_原始需求与1.0源码审查材料.md) | 81,415 | 1,291 | `a1e052eb67bf5826` | 全文读取，与 README 哈希一致 |
| 04 | [04_两套Skill完整17文件源码快照.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/04_两套Skill完整17文件源码快照.md) | 154,802 | 2,047 | `52d26e7172d28fc1` | 全文及内嵌 17 个源码文件全部提取校验一致 |
| 05 | [05_同类方案调研报告.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/05_同类方案调研报告.md) | 37,542 | 322 | `75205d8fd3958ccc` | 全文读取，与 README 哈希一致 |
| 06 | [06_Claude第一轮审查报告_历史参考.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/06_Claude第一轮审查报告_历史参考.md) | 40,248 | 379 | `32f4df0a553688ef` | 全文读取，与 README 哈希一致 |
| 07 | [07_GPT第一轮审查报告_历史参考.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/07_GPT第一轮审查报告_历史参考.md) | 42,435 | 389 | `95c12ae0cc986d93` | 全文读取，与 README 哈希一致 |
| 08 | [08_GPT第一轮核查证据_历史参考.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/08_GPT第一轮核查证据_历史参考.md) | 72,044 | 1,195 | `3cde32ce75fb0298` | 全文读取，与 README 哈希一致 |

### 1.2 两套 Skill 全部 17 个源码文件还原与逐文件核验清单

从 `04_两套Skill完整17文件源码快照.md` 中将 17 个文件完整还原至隔离目录 `scratch/snapshot_extracted/` 并完成全文逐行审阅（合计 **126,552 字节**，17/17 文件字节数与 SHA-256 全部匹配）：

- **`continue-long-tasks`（8 个文件，59,573 字节）**：
  1. [SKILL.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/SKILL.md)（8,786 B，`d3a050c1d8ba...`）
  2. [agents/openai.yaml](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/agents/openai.yaml)（464 B，`df2707aaec92...`）
  3. [assets/icon.svg](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/assets/icon.svg)（2,922 B，`fbb6c7314886...`）
  4. [memory/experience.json](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/memory/experience.json)（2,089 B，`20d4b0f1173e...`）
  5. [references/learning.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/references/learning.md)（6,175 B，`828ad3c10473...`）
  6. [references/operation.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/references/operation.md)（6,821 B，`baed029574ee...`）
  7. [scripts/experience.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/experience.py)（13,085 B，`790919f4f1be...`）
  8. [scripts/task_state.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/task_state.py)（19,231 B，`4df596e54c1f...`）
- **`advance-with-evidence`（9 个文件，66,979 字节）**：
  9. [SKILL.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/SKILL.md)（23,210 B，`52a6ea248887...`）
  10. [agents/openai.yaml](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/agents/openai.yaml)（490 B，`f8fdbeafa5a3...`）
  11. [assets/icon.svg](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/assets/icon.svg)（667 B，`9be88f8dd4c5...`）
  12. [references/codex-compatibility.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/codex-compatibility.md)（3,491 B，`517bce60e4a0...`）
  13. [references/codex-openai.yaml](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/codex-openai.yaml)（452 B，`4bc878ddfef8...`）
  14. [references/cross-domain.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/cross-domain.md)（6,572 B，`e66e4f7219d8...`）
  15. [references/examples.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/examples.md)（12,345 B，`98572b3fc0c2...`）
  16. [references/goal-execution.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/goal-execution.md)（11,827 B，`324ace9f4274...`）
  17. [references/method-catalog.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/method-catalog.md)（7,925 B，`b7a11d964fc5...`）

### 1.3 历史测试与本轮实际测试的严格区分

| 证据类别 | 实际状态与执行环境 | 能证明的边界 | 不能证明的内容 |
| :--- | :--- | :--- | :--- |
| 1.0 制作期历史测试（14 + 17 项） | 原测试脚本已遗失，仅存名称与摘要 | 1.0 作者制作时的自检范围线索 | 不能复核断言质量，不作为本轮通过依据 |
| Claude 首轮 29 项检查 | 历史报告文字叙述，原始脚本与回执未随附 | 提供审查线索（经核实大部分可复现，个别定性有偏差） | 不计入本轮已执行测试 |
| GPT 首轮 10 组（49 次调用）与统一方案复核 18 组（82 次调用） | 原环境为 Linux Python 3.12；**本轮已在本地 Windows（Python 3.14.2）隔离目录完整复跑 `state/probe.py`（7 组 47 次）与 `experience/run_reproduction.py`（11 组 35 次）** | 确认 1.0 快照在 Windows Python 3.14 下对这 18 组用例的行为与 Linux 完全一致（含已知拒绝与缺口） | 断言针对旧版 1.0 缺口设计，绝不等同于 1.1 新版验收通过 |
| **本轮新增独立探针 P01—P07** | 本轮在 Windows（Python 3.14.2 & Python 3.12）针对隔离快照独立编写并实测（[independent_probes.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/independent_probes.py)） | **实锤复现了 Windows 非 UTF-8 管道输出非标准字节流/崩溃、UTF-8 BOM 拒绝、重复 JSON 键静默覆盖、`uncertain` 无法回切 `running`、空库无法初始化等三方遗漏缺陷** | 仅测本地 CLI 行为；未测试跨会话宿主唤醒、整夜运行、休眠恢复或云端个人 Skill 保存服务 |
| 外部文档与仓库核查 | 本轮于 2026-12-03 联网复核官方文档与开源仓库摘要 | 确认各宿主与框架声明的架构机制边界 | 不代表在用户当前机器上已完成部署与端到端联调 |

---

## 二、对《统一升级方案》的总体评价

### 2.1 值得肯定的核心判断

1. **架构定力正确**：拒绝推倒重来或盲目部署重型常驻平台（OpenClaw / Gas Town / Temporal），保留了 1.0 最有价值的基石——单协调者写状态、唯一 `attempt_id`、不可变回执历史、经验作为非指令数据隔离、不虚构后台守护能力。
2. **安全底线清醒**：准确识破并拒绝了 Claude 报告中最危险的两项建议——**拒绝“超时或不可达即自动判定旧执行者失败并重派”**（防止旧执行者仍在后台共享写入引发双写破坏），**拒绝“用 `retracted` 普通标签偷渡经验撤回以维持 v1 兼容”**（已用 E06 实测证明旧读取器会把撤回墓碑当作有效经验返回）。
3. **关键缺口抓得准**：将“历史完成记录（receipt）”与“当前验收有效性（acceptance）”解耦，补齐了 `amend`（滚动修订）与 `control`（暂停/取消），方向直指 1.0 最痛的实战阻断点。

### 2.2 核心问题：为什么当前统一方案还不能直接施工？

从用户的七项最终目标（尤其是**“可靠地推进工作，并且越用越完善，而不是越来越复杂”**）审视，当前《统一升级方案》存在三大结构性隐患：

1. **整合引入了新的形式逻辑死锁与真实场景自爆（详见第四章 F-01、F-02、F-03）**：
   - 方案规定“不能原地改已启动批次的标准，改变标准需 `amend` 新建 `replaces` 替代批次”，同时又规定“不能原地改已启动下游的依赖，且拒绝未处理的取消依赖”。这导致在整体验收阶段一旦需要微调上游 `B1` 的验收标准，所有已启动下游 `B2 -> B3 -> B4` 既不能改 `depends_on` 指向 `B1_v2`，也无法基于已取消的 `B1` 执行 `revalidate`，**被迫把整条已完成的 DAG 连根克隆作废**！
   - 方案规定 `is_accepted` 要求“已核定产物身份相符”，但未处理软件开发与文稿打磨中最常见的**“同路径原地演进（In-place Mutation）”**（如 `B1` 创建 `src/app.py`，`B2` 原地修改 `src/app.py`）。一旦 `B2` 改了同一文件，`B1` 验收时的文件哈希不再匹配磁盘现状，直接触发 `B1` 假性失效并锁死后续批次与整体验收！
2. **明显的“第二系统效应（Second-System Effect）”**：
   - 为了回应 GPT 和 Claude 的每一条审查意见，方案把 `task_state.py` 从 6 个命令扩张到 12+ 个命令，新增 9 大状态子结构，甚至设计了“先把经验写进 `state.json` 的 `pending` 队列 → 检查点写入 `experience.json` → 调平台保存器 → 再回 `state.json` 销项”的跨脚本两阶段提交（2PC）。
   - **状态机是给协调者 LLM 调用的，不是给人写论文看的。** 每批增加 4~6 次繁琐的 CLI 状态维护调用，只会加速消耗协调者上下文预算、提高参数拼装报错率，背离 R3 和 R9。
3. **真实跨平台（Windows）与双 Skill 落地细节失察**：
   - 三方历史核查均在 Linux 沙箱进行，全部漏掉了 Windows 下 Python 管道编码、PowerShell UTF-8 BOM、`python3` Microsoft Store 空壳别名，以及 `continue-long-tasks/agents/openai.yaml` 包含 `- api` 导致本地 Codex 元数据加载失败（而 `advance-with-evidence` 早已证实并修复了同一问题！）等实际落地障碍。

---

## 三、原始需求 R1—R10 覆盖矩阵

下表独立评估「1.0 快照现状」与「当前《统一升级方案》设计」对 R1—R10 的真实覆盖度：

| 需求编号 | 1.0 现状评估 | 统一升级方案覆盖评估 | 仍存缺口与风险（需在修订后闭环） |
| :--- | :--- | :--- | :--- |
| **R1** 复用已有目标计划与拆批 | 部分体现（仅支持静态一次性 `init`） | **基本覆盖，有级联死锁缺陷** | 补了 `amend`，但“改标准必须新建 `replaces` 批次”在已启动下游链上引发级联克隆死锁（见 F-01）；Markdown 计划与 `plan.json` 仍有双份翻译摩擦（见 F-06） |
| **R2** 验收后自动继续不靠催促 | 仅提示词约束，易中途停顿 | **部分覆盖，机制接线偏弱** | 虽提及有条件复用 `/goal`，但批评 Claude 完成语义后未给出清晰的**“外层循环退出条件 vs 业务完成状态”**标准接线模板（见第八章候选 1） |
| **R3** 新批次新上下文、协调者精简 | 规则具备，`brief` 信息残缺 | **存在反向退化风险** | 虽增加了 `next` 与 `packet`，但新增命令和状态维护步骤过多，协调者工具调用轮次可能不降反升（见 F-04） |
| **R4** 可恢复、区分状态、不重不漏、有界推进 | 缺少撤回、取消与孤儿出口 | **主体覆盖，存 3 处边界漏洞** | ① 3 次 `not-started` 耗尽预算叠加原批修复会锁死（F-03）；② `bind` 前中断缺确定性文件回执扫描锚点（F-07）；③ `uncertain` 查明仍在运行无法回切 `running`（F-08） |
| **R5** 用户只做关键决定，四领域适用 | 规则具备 | **存在领域失配致命点** | 软件开发与内容制作大量采用“同一文件路径多批次原地迭代”，当前 `is_accepted` 产物身份校验会在正常原地修改后误判上游失效（见 F-02） |
| **R6** 验收实际行为和产物 | 结构强制，缺撤回机制 | **较好覆盖** | 分离了 `worker_report` 与协调者 `acceptance`；但对 v1 迁移的 `identity-unknown` 要求逐级补核过严，易阻塞在途任务（见 F-10） |
| **R7** 主动发现问题、持久保存与跨任务检索 | 字母序截断、摘要丢尾部条件 | **部分覆盖，跨类型检索仍漏** | 补了 `--issue` / `--text` 与截断标记，但因维持 `--task-kind` 硬拦截，环境级通用故障（如 `thread limit`）在其他任务类型下即使搜精确报错词仍返回 0 条（见 F-09） |
| **R8** 自动记录去重纠正，受控改进核心 | 跨范围纠正被拒，无正规失效 | **覆盖核心语义，缺乏效果反馈** | `event_id` + `record_status` 解决了去重与撤回，但缺乏追踪“某条经验被后续任务采用后是否真起效”的轻量回写闭环（见 F-09） |
| **R9** 常驻规则与维护负担可控 | 三份文档存在重复 | **负担不降反增风险高** | 双 Skill 同时隐式触发时主文合计近 39 KB；`pending experience` 跨脚本二阶段同步显著增加维护复杂度（见 F-04、F-06） |
| **R10** 如实区分流程规则与运行环境能力 | 完全达标 | **完全达标** | 始终保持克制诚实，未把本地脚本或定时任务登记包装成可靠离线守护进程 |

---

## 四、实质问题及其证据（按严重程度排序）

本章严格区分：**【已证实代码/配置缺陷】**（1.0 源码实测复现且统一方案漏修）、**【已证实设计逻辑缺陷】**（统一方案第 7/9 章条款经形式推演必然触发的死锁或自相矛盾）、**【推断工程风险】**（依赖运行环境与模型行为交互的风险）。

### F-01【P0 · 已证实设计逻辑缺陷】`amend` 替代批次（`replaces`）与“禁止改已启动下游依赖”形成级联报废死锁

- **具体位置**：[01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md#L253-L285) 第 7.2 节（L253）、第 7.3 节第 4—5 条（L260-L261）、第 7.4 节（L282-L284）。
- **触发条件**：流水线 `B1 -> B2 -> B3 -> B4(final)` 执行到 `B3` 或 `B4` 时，发现 `B1` 的某项验收标准遗漏了一个边界条件（目标或标准需修订，而非单纯原标准返工），且下游 `B2`、`B3` 均已启动并产生过 `attempt`。
- **证据与形式推演**：
  1. 按第 7.3 节 L260：“目标或标准改变：`amend` 新建 `replaces` 关联的替代批次（设为 `B1_v2`）”，原 `B1` 退出当前有效范围（取消/被替代）。
  2. 按第 7.4 节 L282：“`amend` 不能原地更改已有 attempt 的目标、条件、输入输出和依赖。”因此已启动过的 `B2` 不能将其 `depends_on: ["B1"]` 原地改为 `["B1_v2"]`。
  3. 按第 7.4 节 L284：“提交前校验……未处理的取消依赖；已启动下游如需改变依赖，保留旧规格并由显式替代承接。”且按 L253，`revalidate` 要求上游 `input_acceptances` 仍属于当前有效范围且未被替换。
  4. **必然结果**：为了替换 `B1`，协调者被迫同时取消 `B2` 新建 `B2_v2`、取消 `B3` 新建 `B3_v2`、取消 `B4` 新建 `B4_v2`！哪怕 `B2`、`B3` 的产物实际上完全兼容 `B1_v2`（本可通过轻量 `revalidate` 放行），也会因为拓扑边绑死在旧 `batch_id` 上而**整条后缀图连坐报废**，且共享 `budget_group` 后所有下游白白损失已用预算。
- **影响**：使方案承诺的“增量失效传播与下游轻量 `revalidate`（O06）”在任何涉及标准微调的场景下彻底失效，造成状态图爆炸与预算误杀。
- **最小必要修正**：
  将**“逻辑批次身份（`batch_id`）”**与**“规格版本（`spec_version`）”**解耦。允许 `amend` 对已启动的同一 `batch_id` 发布递增的 `spec_version`（旧规格存入只读 ` batch.spec_history`，旧 `attempt` 永久绑定其认领时的 `spec_version`，旧 `receipt` 校验分毫不改），同时自动将原批次当前 `acceptance` 置为 `revoked`、下游置为 `needs-review`。这样拓扑边 `B1 -> B2 -> B3` 完全无需克隆 `_v2` 节点，同时**直接省去 `replaces`、`repair_for`、`budget_group` 三个跨节点复杂字段**！

### F-02【P0 · 已证实设计逻辑缺陷】`is_accepted` 产物身份校验未处理“同路径原地演进”，导致开发与改稿流水线自锁

- **具体位置**：[01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md#L249-L254) 第 7.2 节 L249、L253。
- **触发条件**：软件开发或文稿制作中，`B1` 创建并验收 `src/core.py`（记录哈希 `H1`）；下游 `B2`（依赖 `B1`）按计划在 `src/core.py` 上增加新功能（磁盘哈希变为 `H2 != H1`）；随后 `B3` 或整体验收 `B_final`（依赖 `B1, B2`）检查 `is_accepted`。
- **证据与推演**：
  1. 历史测试探针（`T01`、`S01`）全部采用每批写入独立新文件名（`A.txt`、`B.txt`）的合成夹具，掩盖了真实工作流中的原地编辑（In-place Edit）。
  2. 按 L253：“`is_accepted` 只有在该工作仍属于当前有效范围、当前 `acceptance` 为 `valid`、**规格和已核定产物身份相符**，且其 `input_acceptances` 仍有效、未被替换时才返回真。”
  3. 若脚本核对磁盘当前文件哈希与 `B1.acceptance` 记录的 `H1` 是否一致，因 `B2` 已合法覆写 `src/core.py` 为 `H2`，`is_accepted(B1)` 立即判假，导致整个项目在 `B2` 完成后自锁！反之若完全不核对磁盘文件哈希，则磁盘产物被外部误删或旧孤儿进程写坏时脚本毫无察觉。
- **影响**：直接阻断软件开发（多批次修改同一源码文件）和长文/表格处理（初稿 → 校对 → 润色同一文档）这两大核心应用场景。
- **最小必要修正**：
  在 `acceptance` 中记录**验收时刻快照** `artifact_snapshots: [{path, sha256, bytes}]`。`is_accepted(B)` 仅校验台账内 `acceptance.status == "valid"` 且 `spec_version` 匹配且 `input_acceptances` 未被 `invalidate`。另在 `next` 与 `claim` 中执行**路径所有权感知的磁盘漂移检查**：对于某路径 `P`，以其**最后一次在拓扑序中合法验收并声明输出 `P` 的批次快照哈希**为准；若磁盘当前文件与最新合法所有者快照一致，则视为正常演进，绝不误判早期上游 `B1` 失效！

### F-03【P0 · 已证实代码+设计复合缺陷】保留“3 次 `not-started` 耗尽预算”与“原批同预算组修复”叠加，造成容量波动与返工必死局

- **具体位置**：[task_state.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/task_state.py#L1143) L1143、L1263；[01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md#L288-L292) 第 7.4 节 L288-L292。
- **触发条件**：
  - 场景 A：宿主并发槽位满（如 [experience.json](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/memory/experience.json#L4-L10) 真实记录的 `agent thread limit reached`）或接口瞬时限流，连续 3 次明确未受理（`not-started`）。
  - 场景 B：`B1` 经历 1 次 `not-started` + 1 次 `needs_fix` + 1 次 `completed`（共 3 个 `attempt`）通过；后续整体验收撤回 `B1` 准备执行原批修复（验收门槛 A02）。
- **证据**：历史探针 `S03` 及本轮 Windows 复跑均证实第 4 次 `claim` 直接报 `attempt budget exhausted`。统一方案 L288 仍坚持将 `not-started` 计入默认上限为 3 的预算，且规定原批修复继续受同一预算上限约束（L292）。一旦触顶，协调者必须走重型 `amend` 改预算（且 v1 `budgets` 仅有全局 `max_attempts_per_batch`，调高会连带放宽所有批次）。
- **影响**：0 实际工作量的宿主流控拒绝会锁死批次；正常经历过修复的批次一旦后期被 `invalidate` 将立即失去原批修复空间，迫使协调者滥用 `amend` 调额。
- **最小必要修正**：
  将预算拆分为两个正交计数器：① **`max_work_attempts`（默认 3）**：仅统计实际进入执行或状态未知的尝试（排除有明确未受理证据的 `not-started`）；② **`max_dispatch_rejections`（默认 5）**：单独限制 `not-started` 空转重试；同时允许单批次覆盖 `batch.max_work_attempts`，且在执行有据可查的 `invalidate` 时可可选附带 `+1` 修复配额或按单批 `amend` 扩容。

### F-04【P1 · 推断工程风险】状态模型与经验同步流程过度膨胀（“第二系统效应”），威胁协调上下文与执行稳定性

- **具体位置**：[01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md#L224-L281) 第 7.1—7.4 节、第 7.9 节 L363。
- **触发条件**：按统一方案全量实现 12+ 个 CLI 命令、9 组新增状态对象，并在运行中执行 `state.json` 内 `pending experience` 入队 → `experience.py` 入库 → 平台保存 → `state.json` 销项。
- **证据与推演**：1.0 两脚本共 680 行、11 个子命令；全量落地统一方案预计膨胀至 1,800~2,500 行、近 20 个子命令。每推进一个批次，协调者 LLM 需执行 `next` → `claim` → `packet` → 派发 → `bind` → 读报告核验 → `finish`（若有经验还需入队、批量合并、远端保存、销项），仅状态机记账就占去 5~8 次工具调用。
- **影响**：显著增加单批延迟、Token 消耗及 LLM 拼错 CLI 参数的概率；两个原本正交的脚本（任务状态 vs 经验库）因 `pending experience` 产生强耦合。
- **最小必要修正**：
  1. 合并 `claim --emit-packet`（一次调用原子完成认领并返回/写出交接包，同时保留只读 `packet --attempt` 供重建）；
  2. 取消 `state.json` 内的 `pending experience` 二阶段提交队列，改为支持外置持久经验库路径（本地环境直接原子写用户级持久库 `~/.agents/memory/continue-long-tasks/experience.json`；云端沙箱写项目侧 `experience.pending.json` 收尾一次 `merge`）；
  3. 用动态计算 `core_digest` 替代手工维护核心清单，精简 `runtime_contract` 为 3 个枚举字段。

### F-05【P1 · 已证实代码缺陷】Windows 平台兼容性三大漏洞：非 UTF-8 管道输出乱码/崩溃、UTF-8 BOM 拒绝、`python3` 命令空壳陷阱

- **具体位置**：
  - [experience.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/experience.py#L981-L1019) L908、L1016；
  - [task_state.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/task_state.py#L1080-L1082) L51 (`read_json`)、L357 (`print`)；
  - [operation.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/references/operation.md#L53-L59) L53-L59 与 [learning.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/references/learning.md#L47-L48) L47-L48。
- **触发条件**：在未显式设置全局 `PYTHONUTF8=1` 的标准 Windows 环境运行脚本，或使用 Windows PowerShell 5.1 / 记事本生成带 UTF-8 BOM 的 `plan.json` / `receipt.json`，或直接执行文档示例中的 `python3` 命令。
- **本轮实测证据（探针 P01、P03 及环境实测）**：
  1. **P01（管道编码）**：当 `PYTHONUTF8=0` 时，在 `cp1252` 下运行 `experience.py query` 直接崩溃退出 `rc=2`（`'charmap' codec can't encode characters`）；在中文 Windows 默认 `gbk`（CP936）下，`experience.py` 向 stdout 输出的是 **GBK 字节流而非合法 UTF-8 JSON**（`gbk_stdout_is_valid_utf8: false`），导致按 RFC 8259 UTF-8 解析 stdout 的宿主工具解码失败。
  2. **P03（UTF-8 BOM）**：`task_state.py` 的 `open(path, encoding="utf-8")` 遇到带 BOM（`\xef\xbb\xbf`）的合法 JSON 直接崩溃退出 `rc=2`：`{"error": "Unexpected UTF-8 BOM (decode using utf-8-sig): line 1 column 1 (char 0)"}`（而 `experience.py` 因传入 `bytes` 给 `json.loads` 恰好不报错，两脚本行为割裂）。
  3. **命令入口实测**：本机 Windows 默认 `PATH` 中 `python3.exe` 指向 `Microsoft\WindowsApps\python3.exe` 空壳跳转器（调用直接退出码 1 且无输出），而官方 Python 安装目录仅提供 `python.exe`。
- **影响**：用户真实系统正是 Windows，上述任一情况都会导致脚本在实机首次调用即莫名失败或输出损坏。
- **最小必要修正**：
  1. 两脚本入口统一调用 `sys.stdout.reconfigure(encoding="utf-8")` 与 `sys.stderr.reconfigure(encoding="utf-8")`；
  2. 两脚本共用同一严格 JSON 读取逻辑：按二进制读取后剥离可选 UTF-8 BOM（或解码 `utf-8-sig`），同时在 `task_state.py` 补齐 `experience.py` 已有的重复键拦截（`unique_keys`）、文件体积上限与 `NaN/Infinity` 拦截（本轮探针 **P04** 已证实 `task_state.py` 会静默覆盖重复 JSON 键）；
  3. 文档说明按当前环境实际可用 Python 解释器调用（Windows 优先核实 `python` / `py -3`，POSIX 用 `python3`）。

### F-06【P1 · 已证实配置与接口缺陷】`continue-long-tasks/agents/openai.yaml` 含 `api` 触发本地 Codex 元数据加载失败，且双 Skill 存在规则与台账重叠

- **具体位置**：
  - [continue-long-tasks/agents/openai.yaml](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/agents/openai.yaml#L8-L13) L8-L13；
  - 对照证据：[advance-with-evidence/references/codex-compatibility.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/codex-compatibility.md#L7-L11) L7-L11；
  - [advance-with-evidence/references/goal-execution.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/advance-with-evidence/references/goal-execution.md#L80-L92) L80-L92。
- **触发条件**：将 `continue-long-tasks` 原样迁移或安装到本地 Codex 环境；或在同一复杂任务中两套 Skill 同时隐式触发。
- **证据**：
  1. `advance-with-evidence/references/codex-compatibility.md` 已明确记载经源码与 Windows `app-server` 实证的事实：Codex 本地加载器解析 `products` 枚举时不接受 `api`，会使整个 `agents/openai.yaml` 解析失败并回退为空元数据。为此配合技能专门配备了 `references/codex-openai.yaml`，但主技能 `continue-long-tasks` 写了完全相同的 `products: [chatgpt, codex, api, atlas]` 却没有任何兼容文件或迁移提示，《统一方案》第 7.1 节也漏掉了这一点。
  2. 两套 Skill 均设 `allow_implicit_invocation: true` 且触发域重叠，同时激活时主文及必读参考合计超 38 KB；且 `goal-execution.md` 的 Markdown 六态表与 `task_state.py` 的 JSON 九态机并存，修改 JSON 后原 `plan_ref` Markdown 计划即失步。
- **影响**：本地 Codex 环境下主技能界面配置与调用策略静默失效；双技能并用时产生双重台账翻译税与子代理递归激活风险。
- **最小必要修正**：为主技能补齐同款 Codex 兼容说明/配置；明确交接边界（一旦启用 `continue-long-tasks` Tier 2 JSON 状态，它就是唯一计划与状态真源，可按需只读导出 Markdown 进度，不再手写维护双份计划）；在 `packet` 中明确禁止普通批次执行者重跑路线探索或递归启动协调器。

### F-07【P1 · 已证实设计缺口】`claim` 后 `bind` 前中断且宿主无跨会话查询接口时，缺少确定性文件系统回执锚点

- **具体位置**：[01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md#L308-L320) 第 7.6 节 L308-L320。
- **触发条件**：协调者在 `claim` 后已发出子代理调用，但在收到返回 `worker_id` 执行 `bind` 前会话断开/崩溃；且宿主不支持在新会话中按自定义 UUID 搜索旧会话的子代理树（这是 Claude Code `Task`、Antigravity `invoke_subagent` 等主流工具的常见现实限制）。
- **证据与推演**：统一方案第 3.3 节正确指出“没有 started/report 文件不能证明没有运行”，但未强制建立反方向的**正向恢复锚点**：若规定所有执行者统一将结构化执行报告原子写入 `<state_dir>/runs/<attempt_id>/worker_report.json`，即使 `bind` 未发生、旧会话子代理不可查，只要执行者实际跑完并写下了该文件，新协调者运行 `next` 扫描该固定路径即可 **100% 确定性找回成果并进入核验**，把原本永久卡死在 `dispatching/unknown` 的大概率场景直接转化为零重做安全恢复。
- **最小必要修正**：标准化 `<state_dir>/runs/<attempt_id>/packet.json` 与 `worker_report.json`（及可选 `started.json`）路径约定，由 `next` 自动只读探测 `worker_report.json` 是否已就绪；保留“文件不存在 ≠ 未启动”的安全底线。

### F-08【P2 · 已证实代码缺陷】`uncertain` 回执落盘后发现执行者其实仍在运行，无法通过 `resolve` 切回 `running`；锁清理亦存在不一致

- **具体位置**：[task_state.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/task_state.py#L1180-L1194) L154-L168 (`write_lock`)、L280-L282 (`resolve`)；[experience.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/experience.py#L841-L857) L133-L148 (`locked`)、[L292](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/experience.py#L1000-L1001)。
- **触发条件与本轮实测证据（探针 P05、P06）**：
  1. **P05**：某次尝试因观察超时先记录了 `uncertain` 回执，随后协调者在宿主查明 `worker-found-alive-99` 仍在正常运行，调用 `resolve --outcome running --worker worker-found-alive-99` 被 L281 直接拒绝（`receipt already exists; use resolve awaiting-evidence`），迫使把“仍在运行”伪装成“等待核验”。
  2. **P06**：`experience.py` 因 `store.resolve(strict=True)` 无法初始化新经验库文件（报 `[WinError 2]`），外置持久经验库时无法通过 CLI 自举。
  3. **锁安全差异**：`task_state.py` 的 `write_lock` 在 `finally` 中直接 `lock.unlink()`，未像 `experience.py` 那样校验 `samestat`（若挂起期间人工删锁并由新进程建锁，旧进程退出会误删新锁）；且若在 `with os.fdopen(fd)` 接管前异常退出，Windows 下未关闭的 `fd` 会导致 `unlink()` 抛 `PermissionError (WinError 32)`。
- **最小必要修正**：若上一次回执状态为 `uncertain`（非终态结论），允许带真实 `--worker` 和新观察证据 `resolve --outcome running`；为 `experience.py` 增加 `init` 子命令；两脚本共用带句柄确保关闭与 `samestat` 校验的统一锁模块，并在锁内容中记录 `{pid, hostname, created_at, command}`。

### F-09【P1 · 已证实设计缺口】经验检索对同环境跨 `task_kind` 的精确报错仍返回空，且缺乏“采用后是否真有效”的验证闭环

- **具体位置**：[01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md#L343-L368) 第 7.8—7.9 节；[experience.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/snapshot_extracted/continue-long-tasks/scripts/experience.py#L933-L936) L225-L228。
- **触发条件**：在 `skill-development` 任务中按保守原则记录了 `chatgpt-collaboration` 环境的 `agent thread limit reached` 故障；下次在同一环境的 `research` 任务遇到一模一样的报错，运行 `query --task-kind research --environment chatgpt-collaboration --text "agent thread limit"`。
- **证据**：探针 `E11` 已证实跨 `task_kind` 返回 0 组；统一方案 7.8 节仍规定 `query` 保持严格 `task_kind` 过滤且将跨范围发现推迟到“以后确有需求再加”。同时，后续任务采用某条经验后，既无回执字段记录本次采用结果，也无统计区分“从未被用过的僵尸经验”与“跨任务反复验证有效的经验”。
- **最小必要修正**：
  1. 当调用 `query` 显式提供了 `--issue` 或 `--text` 时，若当前 `(task_kind, environment)` 精确范围结果不足 `--limit`，自动在**同一 `environment` 的其他 `task_kind`** 中检索精确文本/问题键命中，并在返回中显式标记 `"scope_warning": "cross_task_kind_check_applicability"`（默认无 `--issue/--text` 的常规范围参考仍严格隔离，绝不泛滥）；
  2. 明确组内代表确定性选择算法：每组最多 2 条代表时，第 1 槽选最佳匹配 `supported/untried` 叶节点，若组内存在活跃 `contradicted` 叶节点则**第 2 槽强制选入 `contradicted` 反证**；
  3. 在任务验收记录中增加可选 `applied_experiences: [{record_id, outcome: helpful|unhelpful|inapplicable, evidence}]`，仅在产生新跨任务验证证据或新反例时更新经验库。

### F-10【P2 · 推断工程风险】`task_control: cancelled` 缺乏用户授意重开出口，且 v1 迁移 `identity-unknown` 阻塞面过大

- **具体位置**：[01_统一升级方案_核心审查对象.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/1c52c102-76ea-4d1e-a2c1-a33d60f57ecd/scratch/review_bundle/审查材料/01_统一升级方案_核心审查对象.md#L253-L275) 第 7.2 节 L253、第 7.4 节 L274、第 9.2 节 L408。
- **触发条件**：用户先指令取消任务，次日希望保留已完成的前三批继续剩余工作；或将已完成前四批的 v1 任务迁移至 v2 后准备执行第五批。
- **影响**：L274 写“取消不能自动恢复”却未定义“用户明确撤回取消”时的受控 `reopen` 参数，易导致整个历史状态报废重建；L253 要求迁移后的 `identity-unknown` 作为新工作依据前全部补核，若早期中间文件已被后续批次覆盖清理，会导致在途迁移任务卡死。
- **最小必要修正**：区分“禁止 AI 自行恢复 `cancelled`”与允许 `control --status active --user-instruction <用户明确恢复指令出处>` 受控重开；v1 迁移的已完成批次标记 `acceptance.origin = "migrated_v1"`，仅对其**直接被未完成批次读取的输入文件**检查存在性，不强制回溯校验已被覆盖的早期中间批次哈希。

---

## 五、两套 Skill 的职责和接口专项审查

本节基于对 `continue-long-tasks`（8 文件）与 `advance-with-evidence`（9 文件）全部 17 份源码的完整核对给出结论。

### 5.1 职责矩阵：当前现状 vs 建议定型分工

| 核心治理维度 | 当前两套 Skill 文本现状 | 是否存在冲突/重叠 | 建议定型的唯一职责边界（1.1 规范） |
| :--- | :--- | :--- | :--- |
| **1. 目标澄清与方法选择** | `advance-with-evidence` 主管（澄清模糊意图、比较实质不同路线、查专业方法与外域结构映射） | 无冲突，优势互补 | **归属 `advance-with-evidence`**：仅在路线未定、需求模糊或连续失败需换路线时调用；已有明确可行计划时直接跳过，不机械走三项探索 |
| **2. 计划拆解与滚动修订** | `advance-with-evidence/goal-execution.md` 定义 Markdown 滚动计划；`continue-long-tasks` 定义 `plan.json` 静态批次 | **存在双份计划失步摩擦** | **按规模单轨化**：Tier 1（<=3 步短任务）仅用 Markdown 计划；一旦进入 Tier 2（启用 `task_state.py`），`state.json` 内的版本化计划即为**唯一计划真源**，`amend` 直接在其上修订并可随时导出 Markdown 视图，废止手改两份计划 |
| **3. 长任务调度、接续与恢复** | 两边均写了中断恢复、未知结果核查与多执行者交接表 | **规则高度同义重复（约 40% 重叠）** | **归属 `continue-long-tasks`**：执行期的 `claim -> packet -> bind -> finish/resolve/next` 由主技能及 `task_state.py` 独家承担；配合技能的 `goal-execution.md` 仅服务于未启用状态脚本的纯对话交接 |
| **4. 唯一任务状态所有权** | 两边均声明“只维护一份记录”，但状态枚举不同（中文六态 vs 英文九态） | **概念映射未显式定义** | **`continue-long-tasks` 协调者拥有唯一写权限**：需要向用户展示中文进度时，由九态确定性映射为配合技能的中文状态（`pending`→待做，`dispatching/running`→执行中，`blocked/paused`→等待，`awaiting-evidence/uncertain/needs-review`→待核验，`completed+valid`→已完成，`cancelled`→已停止） |
| **5. 批次验收与最终整体验收** | 两边均要求按真实产物和原定条件核验，拒绝口头完成 | 原则完全一致 | **执行者自检并提交 `worker_report.json`，协调者独立核验产物后写入 `acceptance`**；最终整体验收作为显式尾批次 `final` 纳入同一 DAG 验收 |
| **6. 经验积累与跨任务复用** | `advance-with-evidence` 管单任务内“事前可推翻预期 vs 实际结果”；`continue-long-tasks` 管跨任务 `experience.json` | 层次互补，但需防重复记录 | 任务内方法试验记录留在项目交接摘要；只有**具有跨任务警示或复用价值的实质故障、反例与已验证解法**才在检查点写入 `experience.py` |

### 5.2 是否存在重复派发或规则冲突？

1. **子执行者递归触发风险（实际存在，需机械护栏）**：两套 Skill 的 `agents/openai.yaml` 均开启 `allow_implicit_invocation: true`。当采用“小步骤合批（O02）”后，单个批次本身就是包含多步的复杂子任务，子执行者极易再次隐式匹配这两套 Skill——要么在子代理内部私自建第二个 `state.json` 拆批，要么私自开启跨领域方法探索偏离原定验收标准。**必须在 `packet.json` 顶部注入明确的角色契约**：`role: batch_executor`、`forbid_coordinator_recursion: true`、`route_locked: true`（除非批次目标显式要求做方案探索）。
2. **反空转规则衔接**：配合技能“连续 2 轮无新证据停止同路线”与主技能“默认最多 3 次工作尝试”需显式对齐：**第 1 次尝试失败后允许带新证据修复 1~2 次；若连续 2 次尝试均未产生能定位根因的新证据，协调者不得用换措辞凑第 3 次重试，应直接转入路线重评（调用 `advance-with-evidence` 并 `amend`）或标记 `blocked`。**
3. **`advance-with-evidence` 是否需要大改？** **不需要。** 配合技能内部逻辑严密、方法论成熟；仅需在主技能 `continue-long-tasks` 侧补齐上述映射、角色护栏以及与配合技能同款的 `codex-openai.yaml` 兼容配置即可实现无缝咬合。

---

## 六、状态模型、恢复、数据迁移及回退专项审查

### 6.1 任务状态与恢复七大关键场景逐项核验

```mermaid
stateDiagram-v2
    [*] --> pending: init / amend(新增)
    pending --> dispatching: claim (先持久化意图与 attempt_id)
    dispatching --> running: bind (记录真实 worker_id)
    dispatching --> pending: resolve(not-started, 明确未受理, 不扣工作预算)
    dispatching --> uncertain: 派发超时/绑定前中断且暂未查清
    running --> completed_valid: finish(completed) + 建立 valid acceptance
    running --> needs_fix: finish(needs_fix)
    running --> failed: finish(failed) / resolve(failed, 确证已终止)
    running --> blocked: finish(blocked) / resolve(blocked)
    running --> uncertain: finish(uncertain) / 会话中断状态未知
    uncertain --> running: resolve(running, 查明旧 worker 仍存活)
    uncertain --> awaiting_evidence: resolve(awaiting-evidence, 发现 worker_report 或产物)
    uncertain --> pending: resolve(not-started, 宿主完整日志确证从未启动)
    uncertain --> blocked: resolve(blocked, 外部副作用待人工核实)
    awaiting_evidence --> completed_valid: finish(completed)
    awaiting_evidence --> needs_fix: finish(needs_fix)
    completed_valid --> revoked_needs_fix: invalidate (保留原 receipt, 下游转 needs-review)
    revoked_needs_fix --> dispatching: claim (原批次新 attempt，或 amend 递增 spec_version 后 claim)
```

针对审查要求的七个核心恢复拷问，逐一核查结论如下：

1. **已完成任务后来发现错误，怎样撤回当前验收有效性？**
   - 原 `completed` 回执永久保留在 `attempt.receipts` 中不可篡改；调用 `invalidate --batch B1 --reason ... --evidence ...` 将 `B1.acceptance.status` 置为 `revoked`，追加一条 `acceptance_changes` 审计记录，此时 `B1` 的可调度状态回到待修复，所有依赖判断函数 `is_accepted(B1)` 立即返回 `False`。
2. **下游哪些工作需要重新核验？**
   - 凡是在 `attempt.input_acceptances` 中消费过被撤回 `acceptance_id` 的下游已验收批次，其 `acceptance.status` 自动降级为 `needs-review`（并沿实际消费链递归传播；对缺失历史输入记录的 v1 迁移数据，保守沿 `depends_on` 可达后代传播）。未消费该输入的并行分支完全不受影响。上游 `B1` 修复重新获得新 `acceptance_id` 后，下游不会自动变回 `valid`，必须由协调者对照新输入显式执行 `revalidate`（若下游产物无需重做仍满足标准）或新 `attempt` 重做（若下游产物受污染）。
3. **原批次修复与新批次之间如何关联？**
   - 采用本报告对 F-01 的修正后：**同目标同标准修复**直接在原 `batch_id` 新建 `attempt`；**目标或验收标准调整**通过 `amend` 递增同一 `batch_id` 的 `spec_version` 后在原 `batch_id` 新建 `attempt`！只有在真正把一个任务拆分成多个新阶段或增加额外交付物时，才在 DAG 中新增 `batch_id`。这比统一方案的 `replaces` + `repair_for` + `budget_group` 简单一倍且无级联死锁。
4. **旧执行者仍在运行时，如何防止重复派发？**
   - 双重锁止：① 同一批次存在 `dispatching / running / uncertain / awaiting-evidence` 状态的尝试，或 `execution_observation` 尚未确认为 `quiescent / not-started` 时，`claim` 硬性拒绝；② 默认全局仅允许一个活跃批次；若要启用“局部未知下独立批次继续”，必须显式提交旧执行者 `quiescent`（已静止）证据及读写路径无交集校验，否则一律阻断。
5. **超时、不可达和结果未知如何区分？**
   - 将**执行观察（`observation`）**与**批次结论（`status`）**严格解耦：等待超时仅表示“本轮未等到返回”，`next` 仅提示 `reconcile`（去查宿主子代理列表、日志或 `runs/<attempt_id>/worker_report.json`），绝不自动改写状态为 `failed`；查询接口报错或新会话无权查旧会话属于“观测不可达（`unknown`）”，必须保持 `uncertain`；只有宿主提供完整会话级审计或明确返回同步拒绝码时，才允许转 `not-started` 或 `failed`。
6. **派发成功但绑定失败、回执丢失如何恢复？**
   - 先靠派发前落盘的 `attempt_id` + 传入子代理标题/提示词的标识去宿主查活跃子代理（若查到仍在跑，直接 `bind` 或 `resolve --outcome running`）；若跨会话无法查宿主，则由 `next` 自动检查确定性路径 `<state_dir>/runs/<attempt_id>/worker_report.json`——若执行者已写下报告，直接 `resolve --outcome awaiting-evidence` 并核验产物完成 `finish`，无需重派！若两边皆无痕迹，如实保持 `uncertain` 并等待人工确认外部/本地现场。
7. **暂停或取消后，迟到结果如何处理？**
   - `control --status paused|cancelled` 立即封锁一切新 `claim` 以及同一尝试内的新增实质返工派发，但**不关闭已发出尝试的事实归档通道**：迟到的 `worker_report` 仍可通过 `finish --archive-only`（或在非 active 控制态下调用 `finish`）记入历史 `receipts` 保存已有劳动成果，但在 `cancelled` 态下不会触发后续批次就绪，也不会在计划修订后自动充当新规格的有效验收。

### 6.2 v1 到 v2 的数据迁移、旧数据兼容与回退安全性审查

1. **正向迁移（v1 → v2）**：
   - 统一方案第 9.2 节“不覆盖原件、保留原字节备份、不伪造历史原因与时间、旧版 `schema_version: 2` 明确阻止 v1 脚本静默误读”的设计**非常稳健，应予保留**。
   - **需修正的一点（针对 F-10）**：v1 状态迁移为 v2 时，对已 `completed` 的批次生成 `acceptance: {status: "valid", origin: "migrated_v1", artifact_snapshots: [...]}`——迁移命令当场对仍存在于磁盘的最终产物补算一次快照并标注 `snapshot_source: "post_hoc_at_migration"`；对于已被后续已完成批次合法覆盖或清理的早期中间产物，允许保留路径记录而不强制阻断后续批次，避免在途项目升级即瘫痪。
   - 经验库 v1 → v2 迁移：为每条纠正链的根节点分配确定性 `legacy:<root_record_id>` 作为 `event_id`，所有旧记录 `record_status = "active"`，被纠正记录因非叶节点自然退出默认查询；历史纠正记录的 `correction_reason` 填 `"legacy_unspecified"`（仅在 `schema_migration` 路径允许该保留值，新 `record` 命令禁止为空）。
2. **回退安全性**：
   - 统一方案第 9.3 节区分**“代码回退”**与**“业务状态回退”**的判断完全正确！一旦在 v2 下产生了新的外部派发、验收撤回（`revoked`）或经验失效（`invalidated`），**绝对禁止将备份的 v1 文件直接覆盖回来继续跑 1.0**——否则已在 1.1 中被证实错误而撤回的上游结果或被废止的有害经验会在 1.0 中“死灰复燃”！
   - 对 Claude 提议的 `.prev` 单步备份文件：保留 `state.json.prev` 仅用于**防范磁盘损坏或人工排查比对**，在文档与报错提示中明确禁止用复制 `.prev` 充当业务 `undo`。

---

## 七、对 GPT、Claude 历史审查结论的独立评价

本轮不按“两家是否一致”定真伪，而是逐项对照 17 份源码快照、本轮 Windows 实测及形式逻辑推演，给出独立的**保留、修正、撤回**裁定。

### 7.1 GPT 第一轮审查结论裁定清单

| 原始编号与核心主张 | 本轮独立裁定 | 技术依据与评价 |
| :--- | :--- | :--- |
| **D01** `completed` 后发现错误无法撤回当前有效性 | **保留（P0）** | S01 复现确凿；分离不可变历史 `receipt` 与可变当前 `acceptance` 是最干净的模型。 |
| **D02** 缺少滚动细化、取消和最终返工受控入口 | **保留但修正实现机制** | 需补 `amend` 与 `control` 成立；但统一方案衍生的“改标准必建 `replaces` 替代批次”在已启动下游链上引发级联克隆死锁（见本报告 F-01），应修正为同 `batch_id` 下 `spec_version` 递增。 |
| **D03** `uncertain` 阻断无依赖独立批次 | **保留（P1）** | 默认串行阻断是合理保守底线；仅在旧执行者确认静止（`quiescent`）且读写域无交集时放行独立项。 |
| **D04 / K05** 经验无法跨范围重分类；换 ID 重复入库 | **保留（P1）** | E05、E07 复现确凿；引入稳定 `event_id` 并放开同一事件有依据重分类完全必要。 |
| **D05 / O03** 经验检索按字典序截断、缺相关性入口与反例代表 | **保留并补强** | `--issue` 与 `--text` 必要，但仍须补齐“同环境跨 `task_kind` 精确症状弱提示”（见 F-09）及确定性反证槽位规则。 |
| **K01 / K02** 本地写入与持久真源窗口；`attempt_id` 宿主不可查 | **保留并补文件锚点** | 派发前先持久化意图成立；但在缺乏跨会话查询接口的宿主上，必须补齐 `runs/<attempt_id>/worker_report.json` 正向文件恢复锚点（见 F-07）。 |
| **K03** 同一次尝试内多次 `needs_fix` 不计入派发次数 | **保留（定性为口径边界）** | 区分派发次数与同尝试内返工轮次合理，配合“连续 2 轮无新证据停止同路线”即可防空转。 |
| **K04** `core_version` 字符串不等于核心文件固定 | **保留但简化实现** | 动态计算脚本与规则哈希 `core_digest` 存入 `state.json` 即可，无需维护易忘更新的静态清单文件。 |
| **O04** 在 `task_state` 中暂存 `pending experience` 队列批量入库 | **撤回（改为外置库直写）** | 把经验待办塞进 `state.json` 造成两个独立脚本强耦合与二阶段销项负担（见 F-04）；直接支持外置用户级持久经验库一步原子写入更简单可靠。 |
| **O06** 借鉴 `make` 增量失效传播 | **保留但修正产物校验** | 必须支持软件开发/写稿中的“同路径原地修改演进”，否则按静态文件哈希校验会自爆（见 F-02）。 |

### 7.2 Claude 第一轮审查结论裁定清单

| 原始编号与核心主张 | 本轮独立裁定 | 技术依据与评价 |
| :--- | :--- | :--- |
| **D1（问题诊断）** 孤儿执行者与 `brief` 缺恢复信息 | **保留诊断，撤回其超时修法** | `brief` 缺 `worker`/阻碍信息已证实；但其建议“不可达或超时后将 `local/none` 任务直接改 `failed` 重派”极度危险（不可达不等于旧进程已停止写盘），**必须撤回该修法**。不过其建议的执行者落盘 `runs/<attempt_id>/report` 值得作为正向恢复证据保留！ |
| **D2** 缺 `amend`、暂停/取消；建议加 `gate: user` 与 `set-status completed` | **部分保留，精简冗余概念** | `amend` 与暂停/取消成立；整体验收直接复用尾批次即可，无需在批次完成之外再搞一套容易失步的顶层 `completed` 开关；`gate: user` 可简化为标准 `blocked (reason=await_user_decision)` 或可选布尔标记。 |
| **D3 / O3** 最小读取路径缺交接信息；`claim` 生成 `packet.json` | **保留（高价值优化）** | 由脚本从单一状态确定性生成 `packet.json`（含全局约束、前置摘要、防递归角色护栏与报告路径）能显著减少协调者手拼遗漏。 |
| **D4** 3 次 `not-started` 耗尽预算导致永久锁死 | **保留（P0，纠正统一方案的拒改决定）** | 统一方案以“符合字面派发口径”为由拒改 D4 是错误的实用主义妥协：宿主流控拒绝 0 执行却锁死批次，且与后期 `invalidate` 原批修复冲突（见 F-03），应采纳 `max_work_attempts` 与 `max_dispatch_rejections` 分离。 |
| **D5 / O5** 经验漏检与截断；建议加 60 行 `index` 并放宽必填范围 | **修正采纳** | 截断风险与跨 `task_kind` 漏检（EX-01）完全真实！但每次必读 60 行 `index` 不如“精确 `--issue/--text` 优先 + 同环境跨类型精确命中提示 + 截断字段强制 `get`”省上下文。 |
| **D6 / H.5** 建议用同范围 `corrects` + `retracted` 标签实现兼容撤回 | **撤回该实现方式** | 探针 `E06` 已实测证伪：1.0 旧读取器完全不认识 `retracted` 标签，会把撤回记录当作最新有效经验返回。必须采用显式 v2 `record_status: invalidated`。 |
| **D9** 补 `tests/`、锁增加主机信息、写 `.prev` | **有条件保留** | 随附可复跑测试套件与丰富锁诊断信息完全正确；`.prev` 仅限损坏排查，严禁当作业务状态回滚。 |
| **O1** 用宿主 `/goal` 承担外层“不停下” | **保留并修正退出语义** | 这是解决 R2“无需人工反复催促”性价比最高的机制！统一方案指出“不能把暂停/受阻算成任务完成”是对的，但只需把 `/goal` 提示写成**“推进至任务完成，或遇到必须用户决策/不可恢复阻塞时停止循环并汇报”**即可完美解决，不应因噎废食弱化 `/goal` 集成。 |
| **O2** 只读 `next` 命令集中恢复与接续路由 | **保留（核心减负设计）** | 把散文表格收拢为确定性只读 `next` 输出，既省提示词又可单测。 |
| **O7 / O8** 删掉两份参考只留 `formats.md`；关闭隐式调用 | **撤回** | 删光操作与学习语义只留 JSON 样例会导致模型乱调命令；关闭隐式调用违背用户低负担初衷，用 `packet` 角色护栏防子代理误触发更优。 |

### 7.3 两份历史报告的共同遗漏与统一方案的整合失误汇总

1. **双方共同遗漏的 5 个真实问题**（均由本轮审查独立发现并证实）：
   - **遗漏 1**：软件开发与内容打磨中的**同路径原地修改产物（In-place Mutation）**与静态产物哈希验收模型的根本冲突（F-02）；
   - **遗漏 2**：**Windows 实机兼容性缺陷**——非 UTF-8 管道输出 GBK 乱码/CP1252 崩溃、`task_state.py` 拒绝 PowerShell UTF-8 BOM、Windows `python3` 空壳别名（F-05）；
   - **遗漏 3**：`continue-long-tasks/agents/openai.yaml` 保留 `- api` 导致本地 Codex 元数据加载失败（与 `advance-with-evidence` 已证实修复自相矛盾）（F-06）；
   - **遗漏 4**：`task_state.py` 缺少重复 JSON 键拦截（静默后覆盖前），且 `uncertain` 回执落盘后查明 worker 仍存活时无法 `resolve` 回 `running`（F-05、F-08）；
   - **遗漏 5**：经验被后续任务检索并采用后，缺乏验证其**“实际改善有效”**的回执关联与僵尸经验淘汰信号（F-09）。
2. **统一方案在整合过程中新引入的 3 个问题**：
   - 引入了“改标准新建 `replaces` 批次 + 禁止改已启动下游依赖”的**级联克隆报废死锁**（F-01）；
   - 引入了 `state.json` 暂存 `pending experience` 再同步至 Skill 包内经验库的**跨脚本二阶段提交复杂度**（F-04）；
   - 对 v1 迁移的 `identity-unknown` 施加了过严的前置补核阻断（F-10）。

---

## 八、经验自我改进审查与更优技术路线比较（任务 B）

### 8.1 经验积累与自我改进八问专项核查

必须严格区分三个层次：**保存成功**（JSON 落盘且跨会话可读）$\neq$ **检索成功**（后续同类情境能精准召回且不漏关键排除条件）$\neq$ **实际改进有效**（后续任务采用该动作后减少了返工或避免了故障）。

| 关键问题 | 审查发现与修订后机制设计 |
| :--- | :--- |
| **1. 如何发现真实问题？** | 拒绝“每批强制写心得”；由 `task_state.py next` 在检查点自动扫描客观异常信号（发生过 `needs_fix`、`failed`、`invalidate`、`resolve` 或多次 `not-started` 的批次），作为**待评估候选**提示协调者，无异常批次零打扰。 |
| **2. 如何区分事实、推断和未经验证的经验？** | 保持 `evidence`（可核查事实引用）、`cause.status`（`unknown / hypothesis / supported`）与 `validation.status`（`untried / supported / contradicted`）三层分离；代码级强制 `supported` 与 `contradicted` 必须附非空 `validation.evidence`，单次修复成功若存在多变量混淆只能记 `hypothesis`。 |
| **3. 如何防止同一事件重复记录？** | 引入确定性推荐格式的 `event_id`（如 `<task_id>:<batch_id>:<attempt_id>:<issue_slug>`）；同一事件的后续补充、改写、重分类或撤回共享同一 `event_id` 并指向当前叶节点，`active_count` 按唯一活跃 `event_id` 计数，绝不因多次整理虚增频次。 |
| **4. 如何修正错误经验和撤回失效经验？** | v2 新增 `record_status: active | invalidated` 与非空 `correction_reason`；允许同一 `event_id` 下有依据修改 `task_kind / environment / issue_key`；`invalidate` 命令追加一条 `invalidated` 叶节点，使整条事件链立即退出默认查询，同时保留历史可审计。隐私误存另提供显式物理擦除说明。 |
| **5. 如何防止经验适用范围被错误扩大？** | 写入 `task_kind="any"` 或 `environment="any"` 时，`validate_record` 强制检查 `applicability` 长度与跨范围说明（且从窄范围改为 `any` 必须附至少 2 个不同范围的观察证据）；摘要若截断 `applicability` 或 `exclusions`，输出 `"conditions_truncated": true`，协议强制调用 `get` 读全文后才准采用。 |
| **6. 如何让反例参与后续判断？** | 修正组内代表排序：当同一 `issue_key` 下既有 `supported` 又有 `contradicted` 叶记录时，代表列表第 2 位**硬性保留最新/最匹配的 `contradicted` 记录**，并在字段中并列展示各自的 `action` 与 `exclusions`，防止“报喜不报忧”。 |
| **7. 如何验证某条经验确实改善了后续任务？** | 在批次 `finish` 回执中增加可选字段 `applied_experiences: [{"record_id": "...", "outcome": "helpful|unhelpful|inapplicable", "note": "..."}]`。若后续任务按条件采用后证实无效或产生副作用，触发追加 `contradicted` 修订；若首次在独立新任务中验证成功，可将原 `untried` 升级为 `supported`。 |
| **8. 如何避免经验库越来越大反而拖累执行？** | ① **常驻零加载**：`SKILL.md` 不内嵌任何具体经验；② **查询强有界**：`query` 硬上限 `<= 5` 组、`<= 12 KB` UTF-8 字节；③ **外置存储 + 僵尸治理**：当同范围同问题累积超过阈值时，用一条综合修订合并同质重复观察，长期 `invalidated` 或版本淘汰条目归档冷存。 |

### 8.2 六大候选方案与技术路线深度评估

围绕“是否有更简单可靠的架构、能否复用宿主原生能力、哪些机制应删减或引入”，对 6 个核心候选路线进行逐项评估：

#### 候选方案 1：宿主原生持续循环（`/goal` / Goal Mode） + `next` 循环退出谓词解耦
1. **实际解决什么问题**：解决 R2 核心痛点——单靠提示词写“验收后继续下一批”，模型仍常因单回合长度习惯或礼貌汇报在中途停下等用户说“继续”。
2. **改善机制**：在支持原生持续目标模式的宿主（Claude Code `/goal`、ChatGPT Desktop & Codex CLI `/goal`、IDE Agent `/goal`）中，启动时设定一条标准外层循环守卫目标：每轮末尾运行只读 `task_state.py next`，只要 `next.loop_directive == "continue"`（如仍有可派发批次或待核验报告）就由宿主自动续发下一回合；仅当 `next.loop_directive == "halt"`（对应 `task_completed`、`await_user`、`paused`、`cancelled`、`blocked_unrecoverable`）时退出外层循环。**严格将“外层自动续跑退出（`halt`）”与“业务目标完成（`task_completed`）”解耦**。
3. **相对当前方案的优势**：零自建守护进程、零额外基础设施维护，把最脆弱的“提示词自律续跑”升级为宿主级确定性回合驱动。
4. **代价与新风险**：不同宿主的 `/goal` 评估器机制存在差异（如 Claude Code 评估器只看对话文本不看磁盘文件，要求 `next` 的 JSON 摘要必须打印到对话流中）；若模型未打印 `next` 输出可能导致多跑一轮检查。
5. **是否适合个人长期使用**：**非常适合**（几乎零成本）。
6. **裁定建议**：**应立即采用**（写入 `SKILL.md` 与 `operation.md` 的首选同会话驱动层）。

#### 候选方案 2：执行者文件回执双锚点（`runs/<attempt_id>/packet.json` + `worker_report.json`）
1. **实际解决什么问题**：解决跨会话恢复查不到旧子代理（`bind` 前中断或会话关闭后孤儿执行者回执丢失），以及协调者手写派发提示词遗漏全局约束、引发子代理递归调用总控的问题。
2. **改善机制**：`claim` 原子生成 `<state_dir>/runs/<attempt_id>/packet.json`（含目标、全局约束、本批规格、防递归角色声明、指定回执落盘路径）；子执行者完成工作后将完整检查证据写入 `<state_dir>/runs/<attempt_id>/worker_report.json`，在聊天中仅回 5 行摘要；`next` 自动检测该文件实现跨会话零重做找回。
3. **相对当前方案的优势**：完全不依赖宿主是否开放跨会话子代理查询 API，大幅压缩未知状态窗口，同时显著减少协调者上下文中的长篇报告刷屏。
4. **代价与新风险**：每个 `attempt` 在磁盘状态目录旁多生成 2 个数 KB 的小 JSON 文件；仍需保留“无 `worker_report.json` 不代表一定未运行”的保守判断。
5. **是否适合个人长期使用**：**非常适合**（纯本地文件约定，极易调试审计）。
6. **裁定建议**：**应立即采用**。

#### 候选方案 3：原位批次规格版本化（`batch.spec_version`）+ 路径所有权感知快照（替代 `replaces/repair_for/budget_group`）
1. **实际解决什么问题**：消除统一方案中“改标准必建 `replaces` 替代批次”导致的已启动下游级联克隆死锁（F-01），以及开发/改稿原地修改同一文件触发的哈希校验假阳性自锁（F-02）。
2. **改善机制**：保持 `batch_id` 作为稳定逻辑节点；修订标准时递增 `batch.spec_version` 并归档旧规格至 `spec_history`，每个 `attempt` 记录其执行时的 `spec_version`；产物漂移检查按拓扑序识别同一路径的最新合法验收所有者。
3. **相对当前方案的优势**：**删减 3 个跨节点复杂关联概念**，估计减少约 250~350 行状态图校验代码，且天然支持软件开发原地改代码与局部 `revalidate`。
4. **代价与新风险**：读取状态时需理解同一批次下历史 `attempt` 可能对应 `spec_version=1` 而当前有效标准为 `spec_version=2`（字段清晰标注即可消除歧义）。
5. **是否适合个人长期使用**：**非常适合**（心智模型直接对应日常“第 2 版要求”）。
6. **裁定建议**：**应立即采用**（替代统一方案 7.2/7.3 节的替代批次设计）。

#### 候选方案 4：Tier 1 / Tier 2 双档位量化分流 + 外置用户级持久经验库
1. **实际解决什么问题**：避免 2~3 步简单线性任务被迫走十几次 JSON CLI 调用的仪式感负担，同时解决经验库塞在 Skill 代码包内引发的升级覆盖、Git 脏工作区与 `pending experience` 二阶段同步复杂度（F-04）。
2. **改善机制**：在 `SKILL.md` 明确量化门槛——**Tier 1**（`<=3` 步、单会话可逆本地工作）直接用单份精简 Markdown 检查点推进；**Tier 2**（`>=4` 步、跨上下文派发、含不可逆/外部副作用或需中断恢复）启用 `task_state.py`。`experience.py` 默认支持环境变量 `CLT_EXPERIENCE_STORE` 或用户目录 `~/.agents/memory/continue-long-tasks/experience.json`（包内 `memory/experience.json` 作为只读初始种子在首次 `init` 时自动导入）。
3. **相对当前方案的优势**：小任务轻快、大任务严密；彻底砍掉 `state.json` 内的 `pending experience` 同步状态机，Skill 升级重装永不丢失个人积累经验。
4. **代价与新风险**：在无持久本地主目录的纯云端临时沙箱（如网页版 ChatGPT）中，仍需回退到项目持久目录或个人 Skill 保存流程（保留 `--store` 参数即可无缝兼容两类环境）。
5. **是否适合个人长期使用**：**非常适合**（尤其契合本地 Windows / CLI 长期演进）。
6. **裁定建议**：**应立即采用**。

#### 候选方案 5：外部轻量工作流与薄循环外壳（Superpowers / GSD Core / 受控 CLI Supervisor）
1. **实际解决什么问题**：评估是否可直接用社区现成 Skill 替代本方案，或在无 `/goal` 的本地 CLI 环境实现无人值守外循环。
2. **改善机制与核查结论（2026-12-03 核查）**：
   - **Superpowers（`obra/superpowers`）**：其 `subagent-driven-development` 的“每任务全新子代理 + 文件交接 + 不中途停顿裁决”值得直接吸收；但其强制每任务双阶段评审（规格评审 + 代码质量评审）对资料整理、研究和内容制作过重且翻倍消耗 Token。
   - **GSD Core（`open-gsd/gsd-core`）**：其异常中断后先核对摘要与 Git 提交再决定是否重派的恢复纪律值得借鉴，但整套阶段文档体系高度绑定软件工程。
   - **Ralph 系列 vs 受控薄循环**：原版 Ralph 靠检测输出文本标签 `<promise>` 极其脆弱且常跳过权限检查；但若未来确需在本地 Codex/Claude CLI 关闭窗口跑长任务，可编写一个 **50 行纯 Python 受控外循环脚本**——每轮调用一次 CLI 执行单个批次，外层直接运行 `task_state.py next` 判断退出，无需守护进程框架。
3. **代价与新风险**：外层 CLI 自动循环若无严格的费用/轮次硬熔断，可能造成无人看管时的 API 账单消耗。
4. **是否适合个人长期使用**：吸收 Superpowers/GSD 机制适合；外层 CLI 循环仅适合明确无人值守批处理。
5. **裁定建议**：**吸收具体交接与恢复机制；50 行受控 CLI 外循环列为 1.2 可选扩展“先试”，1.1 暂不内置；拒绝整套替换为开发专用工作流**。

#### 候选方案 6：重型常驻宿主、图数据库与自动优化器（OpenClaw / Prime Agent / AO / Beads / LangGraph / Temporal / GEPA）
1. **实际解决什么问题**：跨昼夜守护调度（OpenClaw Gateway / Prime Agent daemon / Agent Orchestrator）、分布式图状态（Beads/Dolt）、企业级事务工作流（LangGraph/Temporal）、自动提示词进化（GEPA）。
2. **改善机制与核查结论（2026-12-03 核查）**：
   - OpenClaw、Prime Agent、AO 均为完整独立宿主/守护进程，能真正解决关掉终端后的定时唤醒与进程看护，但属于“更换运行底座”，而非一份跨平台可携带的 Skill；
   - Beads（需装 Dolt）、LangGraph（需配 Checkpointer 存储）、Temporal（需维护 Server + Worker）对于单人 3~30 批次的任务属于典型的“用高射炮打蚊子”，且丧失单文件纯标准库零依赖优势（注：即使对比 Python 标准库自带的 `sqlite3`，在几十批次规模下，纯 UTF-8 JSON 在人类可读性、Git diff 审计与跨环境直传上仍明显优于二进制 `.db` 文件）；
   - GEPA 的“训练集/验证集/保留测试集分离”思想已吸收为规则修改验证纪律，直接接入自动搜索优化器在样本量极少时极易过拟合且消耗大量调用费。
3. **是否适合个人长期使用**：除用户主动选用 OpenClaw 等作为日常主力宿主外，为单一 Skill 引入上述组件维护负担远超收益。
4. **裁定建议**：**仅借语义（LangGraph 幂等与持久屏障、GEPA 保留集对照），现阶段明确拒绝引入任何外部服务或第三方库依赖**。

---

## 九、对现有《统一升级方案》的具体修改建议（可直接交接执行的 1.1 修订规格）

本章将上述全部审查结论收敛为一份**去除了死锁与冗余、可直接交给另一个编码 AI 实施的 1.1 正式规格变更单**。凡未在下文修改之处，均沿用《01_统一升级方案》原有设计。

### 9.1 相比原统一方案的「四删、四改、三补」总览

- **四项删减（减负去耦）**：
  1. **删去** `replaces`、`repair_for`、`budget_group` 三个跨批次替代/归属字段 → 统一由原 `batch_id` 下的递增 `spec_version` 承接。
  2. **删去** `state.json` 内的 `pending experience` 待办队列与销项命令 → 保持 `task_state.py` 与 `experience.py` 完全解耦，支持外置用户级持久经验库一步原子写入。
  3. **删去** 手工维护的静态 `core.sha256` 清单 → 改为 `task_state.py` 动态计算同包核心文件 SHA-256 存入 `state.core_digest`。
  4. **删去** 冗长的 7 项散文式 `runtime_contract` 必填要求 → 精简为 3 个可选枚举字段。
- **四项核心机制修正（消除死锁）**：
  1. **修正计划修订（防级联报废死锁 F-01）**：`amend` 允许更新已启动批次的规格（递增 `batch.spec_version`，归档旧规格至 `spec_history`，自动将旧有效 `acceptance` 标为 `revoked` 并将下游标为 `needs-review`），无需克隆 `_v2` 批次。
  2. **修正产物身份校验（防原地修改自锁 F-02）**：采用 `artifact_snapshots` + 拓扑最新合法所有者漂移检查，原生支持多批次原地编辑同一代码或文档文件。
  3. **修正预算计数（防流控与返工锁死 F-03）**：分离 `max_work_attempts`（默认 3，不含明确 `not-started`）与 `max_dispatch_rejections`（默认 5），支持单批预算覆盖。
  4. **修正状态恢复闭环（F-07 / F-08 / F-10）**：标准化 `runs/<attempt_id>/{packet,worker_report}.json` 并接入 `next` 自动探测；允许 `uncertain` 在查明旧 worker 存活时 `resolve --outcome running`；允许 `cancelled` 凭 `--user-instruction` 受控重开。
- **三项工程补齐（跨平台与双技能衔接）**：
  1. **补齐 Windows 与 JSON 严格性（F-05）**：强制 `stdout/stderr` UTF-8 重配置，兼容输入 UTF-8 BOM，`task_state.py` 补齐重复键与 `NaN` 拦截，统一 `samestat` 安全文件锁。
  2. **补齐 Codex 兼容与防递归护栏（F-06）**：新增 `continue-long-tasks/references/codex-openai.yaml`（去除 `api` 产品枚举），在 `packet.json` 硬编码执行者防递归声明。
  3. **补齐经验跨类型精确召回与效果反馈（F-09）**：`experience.py` 增加 `init`；`query` 带 `--issue/--text` 时支持同环境跨 `task_kind` 标注召回；确定性保留 `contradicted` 反证代表；回执支持记录 `applied_experiences`。

### 9.2 `scripts/task_state.py`（v2）精确数据 Schema 与 CLI 契约

#### 1. 状态文件 v2 核心结构定义

```json
{
  "schema_version": 2,
  "revision": 4,
  "plan_revision": 2,
  "task_id": "proj-2026-001",
  "task_control": {
    "status": "active",
    "updated_at": "2026-12-03T00:00:00+00:00",
    "reason": "initial",
    "user_instruction_ref": null
  },
  "core_digest": "sha256-of-SKILL-references-and-scripts",
  "created_at": "2026-12-03T00:00:00+00:00",
  "updated_at": "2026-12-03T00:10:00+00:00",
  "plan": {
    "goal": "项目总体可核验目标",
    "constraints": ["全局硬约束"],
    "authorization": ["已有明确授权范围"],
    "core_version": "1.1",
    "plan_ref": "state-self-contained",
    "runtime": {
      "dispatch_mode": "subagent",
      "worker_query_scope": "same_session",
      "wake_mode": "session_goal",
      "state_store": "持久化状态文件绝对或项目相对路径"
    },
    "budgets": {
      "max_work_attempts_per_batch": 3,
      "max_dispatch_rejections_per_batch": 5
    },
    "batches": [
      {
        "id": "B1",
        "spec_version": 1,
        "status": "active_plan",
        "depends_on": [],
        "objective": "批次目标",
        "inputs": ["输入路径"],
        "outputs": ["src/app.py"],
        "criteria": [{"id": "C1", "text": "可核验通过标准"}],
        "max_work_attempts": null
      }
    ]
  },
  "plan_history": [
    {
      "plan_revision": 2,
      "at": "2026-12-03T00:05:00+00:00",
      "reason": "补充边界条件验收",
      "evidence": "B3 联调发现空输入未覆盖",
      "changes_summary": ["B1.spec_version 1 -> 2"]
    }
  ],
  "batches": {
    "B1": {
      "status": "completed",
      "spec_history": [],
      "acceptance": {
        "acceptance_id": "acc-uuid",
        "status": "valid",
        "origin": "verified",
        "attempt_id": "att-uuid",
        "spec_version": 1,
        "spec_digest": "sha256...",
        "input_acceptances": {},
        "artifact_snapshots": [
          {"path": "src/app.py", "sha256": "abc...", "bytes": 1240}
        ],
        "verified_at": "2026-12-03T00:08:00+00:00",
        "evidence": "pytest 12 passed"
      },
      "acceptance_changes": [],
      "attempts": [
        {
          "id": "att-uuid",
          "dispatch_key": "att-uuid",
          "spec_version": 1,
          "spec_digest": "sha256...",
          "input_acceptances": {},
          "status": "completed",
          "observation": {
            "state": "quiescent",
            "source": "finish_receipt",
            "observed_at": "2026-12-03T00:08:00+00:00"
          },
          "worker": "worker-id-or-inline",
          "claimed_at": "...",
          "bound_at": "...",
          "finished_at": "...",
          "retry_evidence": null,
          "receipt_open": false,
          "resolutions": [],
          "receipts": []
        }
      ]
    }
  }
}
```

#### 2. CLI 子命令完整列表与契约（共 11 个正交子命令）

| 子命令 | 参数签名 | 核心行为与不变量 |
| :--- | :--- | :--- |
| `init` | `--state <path> --plan <path>` | 创建 v2 状态文件；兼容 v1 输入 `plan.json`（若只有 `max_attempts_per_batch` 自动映射为 `max_work_attempts_per_batch`）；动态计算 `core_digest`。 |
| `migrate` | `--state <v1_path> --output <v2_path>` | 只读读取 v1 状态，写出新 v2 文件（拒绝覆盖原件）；已完成批次生成 `origin="migrated_v1"` 的 `acceptance` 并对现存输出文件计算快照。 |
| `show` | `--state <path> [--brief] [--batch <id>] [--markdown]` | 只读查看；`--brief` 返回有界恢复摘要；`--markdown` 导出人类可读进度表（消除双份 Markdown 台账手工同步）。 |
| `next` | `--state <path>` | **核心只读路由引擎**：检查 `task_control`、`core_digest` 变化、`runs/<attempt_id>/worker_report.json` 存在性、产物磁盘漂移、依赖满足度与异常学习候选，输出 `{loop_directive: "continue"\|"halt", recommended_action: ..., target_batch: ..., blockers: [...], artifact_drift: [...], learning_candidates: [...]}`。 |
| `claim` | `--state <path> --batch <id> [--evidence <str>] [--allow-isolated-continue <isolation_json>]` | 检查 `task_control == "active"` 及 `claim_blockers`；创建新 `attempt`（快照当前 `spec_version` 与上游 `acceptance_id` 字典）；**自动同步写出 `<state_dir>/runs/<attempt_id>/packet.json`** 并在返回 JSON 中附带 `packet_path` 与 `worker_report_path`。 |
| `packet` | `--state <path> --attempt <aid>` | 幂等重建并输出指定 `attempt` 的交接包 JSON（纯函数派生，不改状态）。 |
| `bind` | `--state <path> --attempt <aid> --worker <wid>` | 绑定真实执行者标识，更新 `observation.state = "running"`；同参数重复调用幂等。 |
| `finish` | `--state <path> --receipt <path>` | 核验回执（按该 `attempt.spec_version` 对应的准则集校验！可选包含 `applied_experiences`）；若 `status == "completed"` 且当前 `task_control == "active"` 且 `attempt.spec_version == batch.spec_version` 且 `input_acceptances` 仍全部 `valid`，则同步生成 `valid` `acceptance`（自动计算输出文件 SHA-256 快照）；否则仅归档历史回执并提示需核验或已过期。 |
| `resolve` | `--state <path> --attempt <aid> --outcome <not-started\|failed\|blocked\|running\|awaiting-evidence> --evidence <str> [--worker <wid>] [--quiescent]` | 记录真实运行观察；`not-started` 不消耗 `max_work_attempts`（消耗 `max_dispatch_rejections`）；允许上一次回执为 `uncertain` 的尝试在提供真实 `--worker` 时切回 `running`；当提供 `--quiescent` 证据时将 `observation.state` 标为 `quiescent`。 |
| `invalidate` | `--state <path> --batch <id> --reason <str> --evidence <str> [--grant-repair-attempt]` | 撤回目标批次当前 `acceptance`（置为 `revoked`），原 `completed` 回执保留不动；沿实际消费过该 `acceptance_id` 的下游传播 `needs-review`；若原最终批次已完成则同步置为 `needs-review`；`--grant-repair-attempt` 可在预算已满时有据追加 1 次修复配额。 |
| `revalidate` | `--state <path> --batch <id> --evidence <str>` | 针对处于 `needs-review` 的批次，核验其现有产物与当前全部上游 `valid` `acceptance` 兼容且磁盘快照无非法漂移后，不重派执行者直接更新其 `acceptance` 为新 `acceptance_id (status="valid")`。 |
| `amend` / `control` | `amend --state <path> --patch <json> --reason <str> --evidence <str> [--expected-revision <int>]`；`control --state <path> --status <active\|paused\|cancelled> --reason <str> [--user-instruction <str>]` | `amend` 原子支持新增批次、取消未完成批次 (`status="cancelled_in_plan"`)、修改批次规格（对已尝试批次自动归档旧规格并递增 `spec_version`、撤回旧验收）、调整预算，校验 DAG 无环且无悬空活跃依赖；`control` 管理任务级启停，从 `cancelled` 回 `active` 强制要求非空 `--user-instruction`。 |

*(注：`amend` 与 `control` 合计使总子命令控制在 12 个以内，砍掉了独立的 `packet` 必调步骤和全部经验同步子命令。)*

#### 3. 四个关键内部判定逻辑精确定义

1. **`is_accepted(state, bid)`**：
   当且仅当：① `plan_batch(bid).status == "active_plan"`；② `batch.acceptance` 非空且 `status == "valid"`；③ `batch.acceptance.spec_version == plan_batch(bid).spec_version`；④ 对 `batch.acceptance.input_acceptances` 中的每个 `(dep_id, acc_id)`，`is_accepted(state, dep_id)` 递归为真且 `batches[dep_id].acceptance.acceptance_id == acc_id`。
2. **`artifact_drift_check(state)`**：
   按拓扑序遍历所有 `is_accepted(state, bid)` 为真的批次，维护字典 `latest_owner[resolved_path] = (bid, snapshot)`。遍历结束后，对 `latest_owner` 中每个路径检查磁盘现状：若 `snapshot.sha256` 非空（非 v1 遗留空快照）且文件缺失或当前 SHA-256 不等于 `snapshot.sha256`，返回漂移告警列表 `[{"path": p, "owner_batch": bid, "issue": "modified_or_missing"}]`。`claim` 下游批次时若其依赖链涉及漂移路径则阻止派发并提示先核实/`invalidate`/`revalidate`。
3. **`load_state` 历史兼容性不变量**：
   校验 `attempts[:-1]` 时，允许历史尝试状态为 `{"failed", "needs_fix", "not-started", "cancelled"}` **或已被记录在 `acceptance_changes` 中撤回的 `"completed"`**！历史 `receipt` 校验严格对照 `attempt.spec_version` 对应的规格（从当前 `plan` 或 `batch.spec_history` 查找），绝不要求旧尝试符合新修订的 `spec_version`。

### 9.3 `scripts/experience.py`（v2）精确数据 Schema 与 CLI 契约

1. **新增/调整命令**：
   - 新增 `init --store <path>`：安全初始化空 v2 经验库 `{"schema_version": 2, "records": []}`（父目录自动创建，已存在则幂等校验不覆盖）。
   - 新增 `migrate --store <v1_path> --output <v2_path>`：将 v1 记录无损迁移为 v2（同纠正链共享 `event_id = "legacy:" + root_id`，`record_status = "active"`，旧纠正记录 `correction_reason = "legacy_unspecified"`）。
   - 新增 `invalidate --store <path> --record-id <leaf_id> --reason <str> --evidence <str>`：在不重写旧记录的前提下，自动克隆目标叶节点元数据生成一条 `corrects = leaf_id`、`record_status = "invalidated"` 的新叶节点原子写入；对已 `invalidated` 叶节点重复调用返回幂等状态。
   - 增强 `record`：要求 v2 字段（含非空 `event_id`、`record_status in {"active", "invalidated"}`、`correction_reason`——当 `corrects` 非空时必填）；`validate_graph` 校验：① 同一 `event_id` 构成单链无分叉无环（只允许一个叶节点）；② `corrects` 必须指向同一 `event_id` 的前驱记录；③ **允许同一 `event_id` 修改 `task_kind`、`environment`、`issue_key`**（有非空 `correction_reason` 与 `evidence` 即可）。
   - 增强 `query`：支持 `--issue <exact_key>` 与可重复 `--text <substr>`（NFKC + `casefold()` 归一化，多词项 AND，匹配域：`issue_key, symptom, tags, action, outcome, applicability`）。
     - **同环境跨类型兜底规则**：当指定了 `--issue` 或 `--text`，且精确 `(task_kind, environment)`（含 `"any"`）命中组数 `< limit` 时，自动检索同 `environment` 下其他 `task_kind` 的精确命中组补足剩余名额，并在该组标记 `"cross_task_kind": true, "warning": "Matched via exact symptom/issue in another task_kind; inspect full applicability via get before adopting"`。
     - **代表选择与截断标记**：组内先按范围精确度排序；第 1 代表选最新/最匹配的 `supported`（无则 `untried`）叶节点；若组内存在 `validation.status == "contradicted"` 的活跃叶节点，第 2 代表**强制选入 `contradicted` 叶节点**。摘要新增布尔字段 `"conditions_truncated": len(applicability) > excerpt_len or len(exclusions) > excerpt_len`。

### 9.4 跨平台与文档精简硬约束

1. **Python 跨平台头部样板**（`task_state.py` 与 `experience.py` 均须置于 `main()` 首行）：
   ```python
   for stream in (sys.stdout, sys.stderr):
       if hasattr(stream, "reconfigure"):
           stream.reconfigure(encoding="utf-8", errors="replace")
   ```
   统一 `read_json(path)`：以二进制读入、检查字节上限、剥离可选 `b"\xef\xbb\xbf"` UTF-8 BOM、启用 `unique_keys` 拒绝重复键、启用 `parse_constant` 拒绝 `NaN/Infinity`。
2. **文档去重瘦身目标**：
   - `SKILL.md` 控制在 **3,000~3,500 中文字符**以内：聚焦 Tier 1/Tier 2 量化分流、`/goal` 外层循环接线模板、`next -> claim -> bind -> finish` 核心闭环、停止请示白名单（仅未授权外部/不可逆动作、超预算边界、高代价主观偏好分歧三类才停下问用户）。
   - `references/operation.md` 与 `references/learning.md` 删去与主文重复的原则宣讲，专注承载 CLI 参数契约、恢复决策表、四领域验收真伪对照表（开发/研究/资料/制作）及经验验证升级规则。
   - 新增 `references/codex-openai.yaml`（对齐 `advance-with-evidence`，移除 `products` 中的 `api`）。

---

## 十、对局部升级、重写和替代方案的最终比较

| 维度 | 方案 A：保持 1.0 + 仅改提示词 | 方案 B：原《统一升级方案》直接施工 | **方案 C：按本报告修订后的精简 1.1 升级（推荐）** | 方案 D：推倒重写为独立守护服务 / 迁入重型框架 |
| :--- | :--- | :--- | :--- | :--- |
| **错误验收撤回与局部重验** | 不支持（卡死或手改损坏） | 支持，但改标准触发下游级联克隆死锁 | **完整支持，原位 `spec_version` 无死锁** | 支持（需自行重造整套逻辑） |
| **软件开发/写稿原地改文件** | 仅查路径存在，不防篡改 | **哈希校验触发假阳性自锁（F-02）** | **路径最新合法所有者感知，安全兼容** | 取决于具体实现 |
| **Windows 实机与本地 Codex 兼容** | 存在 BOM/GBK/YAML 隐患 | 未识别上述隐患 | **全部闭环修复并纳入回归测试** | 跨平台守护进程在 Win10 维护极重 |
| **脚本复杂度与 LLM 调用负担** | 最低（约 680 行） | 偏高（预计 ~2,200 行，含二阶段经验队列） | **适中可控（预计 ~1,100~1,300 行，脚本正交解耦）** | 极高（需维护后台进程、数据库与凭据） |
| **同会话免催促连续推进** | 依赖模型自觉，易停顿 | 有改进但 `/goal` 退出接线模糊 | **原生 `/goal` + `next.loop_directive` 确定性驱动** | 强（自带后台循环） |
| **跨会话 / 关窗后自动唤醒** | 依赖宿主定时能力 | 依赖宿主定时能力 | **依赖宿主定时能力 + `worker_report.json` 文件兜底** | 原生支持（但仍受本机开机/休眠限制） |
| **个人长期维护成本** | 低，但遇变化常需人工救火 | 中高，字段概念过多 | **低—中，越用越稳且经验外置不随升级丢失** | 高，违背用户目标 7 |

---

## 十一、建议的最终实施顺序和验收标准

### 11.1 四阶段紧凑实施顺序（单次授权连续完成）

| 阶段 | 核心交付物 | 准出检查门禁 |
| :--- | :--- | :--- |
| **Phase 1：跨平台底座与 `task_state.py` v2** | 统一 UTF-8/BOM/严格 JSON/安全锁底座；实现原位 `spec_version`、`acceptance` 撤回与 `revalidate`、路径所有权漂移检查、分离预算、`amend/control/next/packet/migrate` | 通过确定性测试 A01—A12 及新增 A19—A22；1.0 样本迁移无损 |
| **Phase 2：`experience.py` v2 与外置库机制** | 实现 `init/migrate/invalidate`、`event_id` 单链重分类、`--issue/--text` 及同环境跨类型提示、反证代表保底、截断标记 | 通过确定性测试 A13—A18 及新增 A23；旧 v1 读取 v2 明确拒绝不静默误读 |
| **Phase 3：双 Skill 衔接与文档去重** | 精简重写 `SKILL.md`、`operation.md`、`learning.md`；补齐 `references/codex-openai.yaml`；固化 Tier 1/Tier 2 分流、`/goal` 模板与 `packet` 防递归声明 | 所有文档内 CLI 命令与真实 `--help` 100% 对齐；相对引用 0 断链；常驻规则字数不超标 |
| **Phase 4：四领域仿真与 Windows 冷启动实测** | 交付 `tests/` 可复跑回归套件；完成开发/研究/资料/制作四类小案例、一次冷启动恢复试验与一次跨任务经验验证记录 | 全部自动化测试通过；Windows 默认环境与 `PYTHONUTF8=0` 环境双通过；未测离线能力如实声明 |

### 11.2 补充必测验收标准（在原方案 A01—A18 基础上新增 A19—A24）

原《统一升级方案》第 10.1 节的 **A01—A18** 除 A02/A05 需按“原位 `spec_version` 与分离预算”微调断言外全部保留，并**强制新增以下 6 项验收门槛**：

| 新增编号 | 必测反例场景 | 严格通过标准 |
| :--- | :--- | :--- |
| **A19** | **已启动链上的上游标准修订（防 F-01 死锁）** | `B1 -> B2 -> B3` 均已运行完成后，`amend` 修改 `B1` 验收条件：`B1.spec_version` 升为 2，`B1` 验收变 `revoked`，`B2/B3` 变 `needs-review`；`B1` 重跑通过后，无需克隆 `B2_v2/B3_v2` 即可直接对 `B2`、`B3` 依次 `revalidate` 恢复整链有效。 |
| **A20** | **同路径多批次原地修改 vs 非法外部篡改（防 F-02 自锁）** | `B1` 产出 `app.py`（哈希 `H1`），`B2` 依赖 `B1` 并原地修改产出 `app.py`（哈希 `H2`）：`B3` 认领时 `artifact_drift_check` 识别 `B2` 为最新合法所有者，**0 误报放行**；随后在脚本外手工篡改 `app.py` 为 `H3`，`next` 与 `claim` **准确拦截并报告 `app.py` 发生未记录漂移**。 |
| **A21** | **宿主流控拒绝 + 后期撤回修复预算（防 F-03 锁死）** | `B1` 先遭遇 3 次 `not-started`（容量满），第 4 次派发仍可正常 `claim`（工作尝试计为 1）；经历 3 次实际工作尝试完成后被 `invalidate --grant-repair-attempt`，仍能正常发起修复尝试，而无授权盲目超额仍被拒绝。 |
| **A22** | **Windows 编码、BOM 与严格 JSON（防 F-05 崩溃）** | 在 Windows 下设置 `PYTHONUTF8=0` 且 `PYTHONIOENCODING=cp1252` 与 `gbk` 分别调用两脚本处理含中文与省略号数据：退出码为 0 且 stdout 字节流为 **100% 合法 UTF-8 JSON**；传入带 UTF-8 BOM 的 `plan.json`/`receipt.json` 正常解析；传入含重复键或 `NaN` 的 JSON 被明确拒绝（exit 2）。 |
| **A23** | **跨会话 `bind` 前失联 + 文件回执找回 + `uncertain` 回切 `running`（防 F-07/F-08）** | ① `claim` 后不调 `bind`，模拟子代理直接写出 `runs/<attempt_id>/worker_report.json`，新协调者运行 `next` 立即返回 `verify_existing_report` 并完成验收，0 重派；② 先提交 `uncertain` 回执，随后凭真实 worker ID 调用 `resolve --outcome running` 成功恢复为 `running`。 |
| **A24** | **同环境跨 `task_kind` 精确症状召回与采用效果记录（防 F-09）** | 库中仅有 `task_kind="skill-development"` 的 `agent thread limit` 经验时，以 `task_kind="research"` 带 `--text "thread limit"` 查询可返回带 `cross_task_kind` 警示的该记录；后续批次 `finish` 提交 `applied_experiences` 可正常校验归档。 |

---

## 十二、最终明确结论：是否建议进入 1.1 制作？

1. **是否建议现在直接按原《01_统一升级方案》进入 1.1 编码制作？**
   - **不建议直接按原稿施工。** 原因是原稿在整合两轮意见时引入了 F-01（替代批次下游级联报废死锁）、F-02（原地修改同一文件触发产物哈希假阳性自锁）与 F-03（流控拒绝耗尽修复预算）三处架构级卡点，且 `pending experience` 跨脚本二阶段队列过度复杂，并遗漏了 Windows 实机 UTF-8/BOM 与本地 Codex YAML 兼容缺陷。若直接按原稿写代码，开发出的 1.1 在真实代码开发和长文改稿项目中会在第 2 批就发生自锁。
2. **是否需要推倒重来或再做一轮发散调研？**
   - **完全不需要。** 1.0 的核心底座非常扎实，外部生态调研也已充分收敛，继续横向看更多框架没有任何边际收益。
3. **建议的下一步行动路径**：
   - **用本报告第九章的「四删、四改、三补」修订规格替代原《01_统一升级方案》第 7 章与第 9 章相应条款，随后直接进入 1.1 实施制作。**
   - 本报告第九章与第十一章已将数据结构、CLI 签名、内部判定不变量、跨平台补丁及 A01—A24 验收标准定义到可直接编码的粒度，可直接将《01_统一升级方案》连同本报告一并交给执行 AI 一次性完成 1.1 候选版开发与实测。

### 12.2 用户已确认的 1.1 设计拍板定稿记录（2026-12-03）

以下 3 项核心架构取舍已由用户于 **2026-12-03** 明确确认通过，后续承接 1.1 编码实施的 AI 须将其作为**正式定稿约束**直接执行，不再退回原方案旧口径：

| 拍板序号 | 对应问题 | 用户正式确认的定稿决定 | 对应实施章节 |
| :--- | :--- | :--- | :--- |
| **拍板 1** | F-01（替代批次引发已启动下游级联报废死锁） | **同意采用「原批次 `spec_version` 递增」替代原方案的「新建 `replaces` 替代批次 + `budget_group`」**：修订已启动批次标准时原位递增 `batch.spec_version` 并归档旧规格至 `spec_history`，删去 `replaces`、`repair_for`、`budget_group` 跨节点关联字段。 | 第 9.1、9.2 节 & 验收项 A19 |
| **拍板 2** | F-04（`pending experience` 跨脚本二阶段同步复杂与升级覆盖风险） | **同意支持「用户级外置持久经验库路径」并取消 `state.json` 内的 `pending experience` 二阶段队列**：本地环境默认支持用户级外置持久经验库（如 `~/.agents/memory/continue-long-tasks/experience.json`，包内 `memory/experience.json` 作只读初始种子），`task_state.py` 与 `experience.py` 保持正交解耦（云端沙箱仍可通过 `--store` 指定项目侧持久路径）。 | 第 8.2（候选 4）、9.1、9.3 节 |
| **拍板 3** | F-03（宿主流控拒绝耗尽工作尝试与原批修复预算） | **同意将 `not-started`（宿主流控/并发槽位满明确拒绝受理）从 3 次工作预算中剥离**：拆分为 `max_work_attempts_per_batch`（默认 3，仅计实际执行或未知尝试）与 `max_dispatch_rejections_per_batch`（默认 5，单独限制明确未受理的派发拒绝），并支持 `invalidate --grant-repair-attempt` 有据追加修复配额。 | 第 9.1、9.2 节 & 验收项 A21 |

> [!NOTE]
> **给后续实施 AI 的交接提示**：实施 1.1 时，以《01_统一升级方案》为总体原则底稿；凡涉及状态结构、计划修订、产物快照漂移校验、预算口径、经验外置与检索、Windows UTF-8/BOM 兼容及 Codex `openai.yaml` 兼容之处，**一律以本报告第九章、第十一章及本节 3 项拍板定稿为准**。
