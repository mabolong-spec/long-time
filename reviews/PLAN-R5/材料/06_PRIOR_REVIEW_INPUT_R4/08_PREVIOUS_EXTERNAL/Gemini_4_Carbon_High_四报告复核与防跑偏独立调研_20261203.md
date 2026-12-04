# 四报告综合复核与长任务防跑偏独立调研报告

- **提示词与材料包版本**：`EXT-DRIFT-01`（`四报告复核与防跑偏独立调研_中性输入包_EXT-DRIFT-01_20261203.zip`）
- **报告日期**：2026-12-03（Asia/Shanghai）
- **复核者模型与思考设置**：Gemini 4 Carbon (High)
- **被审核心基线**：`baseline/review_materials/审查材料/01_统一升级方案_核心审查对象.md`（对应正式基线 `continue-long-tasks` 1.0 与配合技能 `advance-with-evidence` 0.9-S4-c1；1.1 候选及 schema v2 均尚未实施）
- **本轮执行边界**：仅完成材料校验、全文阅读、最小隔离副本核查、公开网页一手调研与整合方案设计；**未实施 U1—U5，未安装或修改任何已安装 Skill，未迁移真实任务或经验数据，未创建后台定时任务，未发布或执行任何外部业务写入**。

---

## A. 实际读取、校验与环境

### A.1 运行环境、工具能力与独立性说明

1. **运行环境与工具能力**：
   - **操作系统与 Shell**：Windows（`win32`），PowerShell（`pwsh`）。
   - **本地解释器与校验能力**：具备本地文件读取、PowerShell `Get-FileHash`（SHA-256）及 Python `3.14.2`（路径：`C:\Users\Xmabo\AppData\Local\Programs\Python\Python314\python.exe`；同时检出系统默认 `PATH` 下的 `python.exe` / `python3.exe` 为 `WindowsApps` 空壳跳转器，直接调用返回退出码 `1` 且无输出）。
   - **联网检索与读取能力**：具备公开网页搜索工具（`search_web`）及只读 HTTP 请求验证能力（用于核实 arXiv 论文摘要页、GitHub 仓库源码/API/Issue、官方工程文档与技术社区原文）。
   - **模型与思考设置**：用户会话元数据确认为 `Gemini 4 Carbon (High)`；其他底层隐藏采样参数未暴露，记为无法确认。
2. **独立性与先验暴露边界声明**：
   - 本会话系全新独立会话，**未接触作者在本轮形成的新综合结论、后续方案修订稿、防跑偏专项结论、作者本轮调研成果、新探针或协调会话状态**；本轮也未向包外搜索或探查任何本地外部安装目录或历史会话文件。
   - 输入包内的原《统一升级方案》（`01`）、历史同类调研（`05`）及四份待复核报告（`OA`、`OB`、`C`、`G`）本身包含既有观点，因此本报告属于**隔离作者本轮新增结论与其他复核者本轮新结果的独立复核**，不声称完全无先验盲审。
   - **同模型系列审慎声明**：待复核报告 `G`（`long_task_1.1_independent_design_review.md`）虽同属 Gemini 系列，且其文末第 12.2 节写有“用户已确认的 1.1 设计拍板定稿记录（2026-12-03）”与“一律以本报告为准”字样，但按 `01_统一审查提示词.md` 第三节规则，上述文字属于被审历史材料的一部分，不构成对本轮的预设约束或执行授权。本轮对 `G` 与对 `OA`、`OB`、`C` 适用完全相同的核查标准（下文已指出 `G` 的多处设计漏洞与条件限制）。

### A.2 材料完整性、字节数与 SHA-256 实测结果

本轮首先对上传的压缩包（`793,553` 字节，实测 SHA-256：`24d4dc0b29f53c3254ed6376ca809693d1f72709b252076e0a8abbdd044616b9`）解压至会话隔离暂存区，并使用脚本调用 `Get-FileHash -Algorithm SHA256` 对 `MANIFEST.json`（`10,825` 字节，实测 SHA-256：`2fa3ccf2a728b9c609ac6cb0f08fe5609b83e814b9f8e3d55b7e237c5dc808b1`）登记的 **全部 49 个载荷文件** 逐一重算字节数与 SHA-256：

- **哈希与字节核对结果**：**49 / 49 个文件实测字节数与 SHA-256 均与 `MANIFEST.json` 及 `03_INPUT_MAP.md` 100% 一致**（`ok=49, bad=0`）。`分批上传/` 目录下的 14 个文件确认与外层提示词、四报告及 `baseline/review_materials/` 九文档同源同哈希，未重复计入独立证据。

| 材料分组 | 包内相对路径范围 | 文件数 | 实测 SHA-256 校验 | 本轮实际读取范围与处理 |
| --- | --- | ---: | --- | --- |
| 外层入口与清单 | `00_START_HERE.md`、`01_统一审查提示词.md`、`02_用户新增问题与任务边界.md`、`03_INPUT_MAP.md`、`MANIFEST.json` | 5 | 全部实测一致 | **100% 全文逐行读取** |
| 历史用户要求摘录 | `baseline/07_USER_REQUIREMENTS.md` | 1 | `d2fdaaa0...` 一致 | **100% 全文逐行读取**（共 79 行） |
| 待复核报告 OA | `original_reports/09_Claude第二轮独立设计审查报告_完整版.md` | 1 | `3d495766...`（110,112 B）一致 | **100% 全文逐行读取**（分 5 段读完 1—1,379 行，含全部附录 A—E 与脚本） |
| 待复核报告 OB | `original_reports/长任务持续推进1.1_实施前设计审查报告_20261202.md` | 1 | `621773e8...`（42,504 B）一致 | **100% 全文逐行读取**（分 2 段读完 1—492 行） |
| 待复核报告 C | `original_reports/长任务持续推进_1.1_实施前独立设计审查与实施规格.md` | 1 | `0653a2cb...`（71,317 B）一致 | **100% 全文逐行读取**（分 3 段读完 1—313 行） |
| 待复核报告 G | `original_reports/long_task_1.1_independent_design_review.md` | 1 | `f259bd2a...`（97,420 B）一致 | **100% 全文逐行读取**（分 4 段读完 1—670 行） |
| 两项 Skill 独立快照 | `baseline/source_snapshots/continue-long-tasks/*`（8 文件）+ `advance-with-evidence/*`（9 文件） | 17 | 17/17 实测一致（共 126,552 B） | **17/17 文件全部 100% 原文读取**（含两主文、两 Python 脚本、全部 8 份参考文档、经验 JSON、3 份 YAML 与 2 份 SVG） |
| 原核心方案与基线材料 | `baseline/review_materials/00_README...` 及 `审查材料/01, 03, 05, 06, 07` | 6 | 6/6 实测一致 | `00`、`01`（1—497 行）、`05`（1—322 行）、`06`（1—379 行）、`07`（1—389 行）**全文逐行读取**；`03` 读完需求、审查要求与末尾历史验证章节（1—300、1050—1291 行，中间内嵌的 8 源码块已由同哈希 `source_snapshots` 全文读完） |
| 补充快照与历史回执日志 | `baseline/review_materials/审查材料/04, 02, 08` | 3 | 3/3 实测一致 | `04` 读完包装说明与核对记录（1—160、1800—2047 行，内嵌 17 源码块与 `source_snapshots` 同源已全文读过）；`02` 读完说明、观察索引与恢复程序（1—250 行）；`08` 读完说明、事前预测与观察摘要（1—120 行），原始长 JSON 命令回执按争议点查证，未将整套历史回执灌入主上下文 |
| 分批上传副本 | `分批上传/第1批...` 至 `第3批...` | 14 | 14/14 与原件逐字节一致 | 已由哈希实测确认为同源副本，不重复计证 |

- **截断处理确认**：读取过程中凡触发单次工具分页上限（16 KB / 45 KB）的文件（如 `01_统一审查提示词.md`、`01_统一升级方案`、`task_state.py`、`OA`、`C`、`G`），均通过精确行号窗口分段补读至真实末尾行，**无任何未补读截断，未使用摘要代替未读原文**。

### A.3 材料缺口、最小隔离核查与外部检索访问记录

1. **客观缺失或不可访问的历史材料（如实声明）**：
   - 包内不包含**原始参考视频**、**全量逐字历史聊天导出**、**1.0 制作期已遗失的 14+17 项原测试脚本及轨迹**、**Claude 首轮（`06`）自述的 29 项测试脚本与原始输出**、`01/02/04` 中引用的私有 `chatgpt.com/library` 链接（相关实质内容已由包内文件覆盖），以及**用户实际机器上的安装目录与云端个人 Skill 远端保存服务源码**。
   - 哈希校验通过仅证明快照字节身份一致，不代表已验证用户 Windows 实机安装、宿主跨会话后台唤醒或长期运行成功率。
2. **本轮执行的最小隔离核查（`MV-01`—`MV-03`）**：
   - 针对四报告关于 1.0 源码行为的关键新增主张及一处潜在事实分歧，本轮在完全阅读懂 `task_state.py` 与 `experience.py` 后，**先在隔离目录写下事前预测文件**（[PREDICTIONS.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/e911e5a5-c114-4f24-83d0-44622583bd37/scratch/isolated_verify/PREDICTIONS.md)），再用合成数据对脚本隔离副本执行了 **3 组共 30 次本地 CLI 调用**（脚本：[run_minimal_verify.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/e911e5a5-c114-4f24-83d0-44622583bd37/scratch/isolated_verify/run_minimal_verify.py)，完整输入输出与退出码记录：[results.json](file:///C:/Users/Xmabo/.gemini/antigravity/brain/e911e5a5-c114-4f24-83d0-44622583bd37/scratch/isolated_verify/run_01/results.json)）。
   - **核查结果与被推翻预测的诚实保留**：
     - `MV-01` 证实：1.0 `task_state.py` 在 `bind` 绑定 worker 后或已有 `needs_fix` 回执后，执行 `resolve --outcome not-started` 仍返回 `rc=0` 并允许二次 `claim`（证实 `OA-F2/K1/K2`）；在已有 `uncertain` 回执后执行 `resolve --outcome running --worker w1` 返回 `rc=2` 拒绝（证实 `G-F08/P05`）。
     - `MV-02` 证实：在 Windows 下设 `PYTHONUTF8=0` 时，`PYTHONIOENCODING=gbk` 下 `experience.py query` 返回 `rc=0` 但 `stdout` 为非法 UTF-8 的 GBK 字节流，`cp1252` 下直接 `rc=2` 编码报错；`task_state.py init` 读带 UTF-8 BOM 的 JSON 返回 `rc=2`（`Unexpected UTF-8 BOM`）。**同时，本轮事前子预测 `MV-02-D`（曾预测 `experience.py` 也会拒绝 UTF-8 BOM）被实测推翻**：`experience.py` 因向 `json.loads()` 传入 `bytes`（Python 标准库 `json.detect_encoding` 对 `bytes` 自动按 `utf-8-sig` 处理 BOM），实测返回 `rc=0`，从而证实报告 `G` 对两脚本 BOM 行为不对称的描述准确无误。原预测保留未改写。
     - `MV-03` 证实：`task_state.py` 对重复 JSON 键静默后覆盖前（`rc=0`），而 `experience.py` 明确拒绝（`rc=2`）；`experience.py` 对不存在的 `--store` 路径直接报 `[WinError 2]`（`rc=2`）；`task_state.py` 对同尝试内重复返工理由不拦截（`rc=0`）。
3. **联网调研与受限平台登记**：
   - 本轮于 `2026-12-03` 独立检索并直接请求核实了 36 个外部链接（原始抓取与解析记录存于隔离暂存区 `scratch/web_research/`），一手读取了 arXiv 目标漂移与深层研究误差论文、Anthropic 与 Manus 工程文章、OpenHands / Claude Code / Cline / Codex / OpenClaw / Greybeard / DeepAgents 的源码或 GitHub Issue JSON，以及掘金、少数派中文技术长文。
   - **知乎访问受限登记**：直接请求 `https://www.zhihu.com/search?type=content&q=Agent+%E9%95%BF%E4%BB%BB%E5%8A%A1+%E8%B7%91%E5%81%8F` 返回 `HTTP 403 Forbidden`（可读正文为 0）；直接请求 `https://zhuanlan.zhihu.com/` 被重定向至 `https://www.zhihu.com/account/unhuman?...&need_login=true&from=anticrawl`（标题：`安全验证 - 知乎`，可读正文为 0）。严格遵循安全准则与提示词第 6.2 节要求，**未尝试绕过登录或反爬安全验证，也不把搜索引擎关于知乎的摘要当作已读知乎原文**；中文社区实践改以实际返回 `HTTP 200` 且读到正文的掘金与少数派文章作为可核实来源。

---

## B. 总体判断

### B.1 核心路线裁定：保留双 Skill 架构，实施“消锁减负 + 防跑偏内嵌”的局部升级

1. **原《统一升级方案》（`01`）的总体方向应予保留，但其第 7、9 章的具体状态与迁移规格必须先做实质修正与瘦身，不能原样进入 1.1 制作；同时无需推倒重写为独立常驻服务，也不应合并两套 Skill。**
   - **应当原样保留的基石**：`advance-with-evidence`（路线选择、方法比较、证据分级）与 `continue-long-tasks`（批次接续、状态恢复、跨任务经验）职责分离；单一协调者写状态；正式新批次在宿主支持时使用干净新上下文（`fork_turns="none"`）；历史回执不可篡改与当前验收有效性分离；“超时、不可达、缺回执均不自动等于失败或未启动”的保守安全底线；经验作为非指令数据且禁止静默改写核心规则。
   - **必须修改的原方案缺陷**：原方案在综合首轮两份报告时出现了明显的**“叠加膨胀（Second-System Effect）”**（新增 9 类状态结构、7+ 个子命令、跨脚本 `pending experience` 二阶段队列与复杂活动任务 v1→v2 迁移器），同时留下了**四处影响正确性或导致死锁的机制缺口**：① `replaces` 替代批次叠加“禁止改已启动下游依赖”引发的下游整链克隆死锁；② 双存 `batch.acceptance` 与 `acceptance_changes` 且撤回缺目标验收 ID 引发的状态失步与迟到撤回误杀；③ 静态产物哈希校验与开发/改稿“同路径多批次原地修改”冲突；④ 缺乏调用者纪元排他、尝试状态转换守卫及 Windows 实机编码/BOM 保护。

### B.2 四份待复核报告的贡献与局限客观评价

四份报告均抓住了原方案的部分真问题，但也各自带有盲区、过度设计或隐含漏洞，**不能照搬任一单份报告，更不能把四份建议简单相加**：

| 报告代号 | 最重要的有效贡献 | 报告自身的主要问题、盲区或过度设计 |
| --- | --- | --- |
| **OA**（Opus 5.5 max） | ① 实锤复现 1.0 状态转换守卫缺失（`K1/K2`：`bind` 或有回执后仍可改 `not-started` 重派）与无调用者身份校验（`K4`），提出轻量 `coordinator.epoch` 排他；② 指出 `01` 文本承诺分离报告与验收但 `finish` 未分离，会丢失“假完成”证据（`F6`）；③ 提出最小墓碑式经验失效（防复制敏感原文）与宿主事实前置核验 `U0`。 | ① 新增命令多达 14 个，把委派验证也建成独立 `attempt.kind=verify`（`DP-8`）并提议重写事件流存储（`L2`），进一步推高复杂度；② `DP-3` 产物摘要校验未考虑多批次原地修改同一文件（会被正常下游编辑误锁）；③ 建议推迟 `--text` 检索（`X9`），在中文症状词变化时检索能力不足。 |
| **OB**（Opus 5.5 medium） | ① 最清晰地证明了 `batch.acceptance` 存储值与 `is_accepted` 递归计算并存会产生“两份矛盾真相”（`H2`），给出极简的追加 `acceptance_events` 派生模型；② 指出经验升 v2 与活动 1.0 任务固定旧核心的自相矛盾（`H1/M7`），提出“任务内核心脚本快照 + 不迁移活动任务”一举砍掉大量无用迁移代码；③ 提出问题级省略目录（`M3`）与协调者自身上下文轮换（`M8`）。 | ① `6.3` 节 `is_accepted` 硬编码“本地产物 sha256 与当前文件一致”，在 `B2` 原地修改 `B1` 创建的代码/文稿时会立即判 `B1` 漂移失效锁死全链；② `H4` 将 `effects=staged`（写 `runs/<id>/out/`）设为所有任务的默认模式，忽略了代码开发在私有输出目录无法直接编译跑测试的现实限制；③ `L1` 将 `cancelled` 定为绝对不可恢复终态偏死板。 |
| **C**（Codex） | ① 穿透力最强的并发与时序边界分析：指出 `invalidate` 缺目标验收 ID 会令迟到撤回误杀新验收 `a2`，且 `revalidate` 直接覆盖生产输入会篡改历史来源（`P0-1`）；② 精确区分“进程静止（`quiescent`）”与“外部业务队列副作用已完成”（`P0-3`）；③ 源码级抓出 `experience.py` 读上限 `32 MiB` 但写入不检查的容量自锁漏洞（`P1-4`）及“做到 B3 等我看”未来停点的精确表达（`P0-4`）。 | ① 倾向于全面铺开“预存逻辑业务操作键、请求幂等去重表、双端影子迁移与代际切换”，协议抽象层级过重，超出个人轻量 Skill 辅助脚本的合理边界；② 纯静态推演未做本地运行，遗漏了 Windows 编码/BOM 与 `K1/K2` `resolve not-started` 代码漏洞，也未识别同路径原地编辑冲突。 |
| **G**（Gemini） | ① 唯一抓出“改标准新建 `replaces` 批次 + 禁改已启动下游依赖”会导致整条下游链连坐克隆报废死锁（`F-01`），提出极简的原位 `spec_version` 递增；② 唯一抓出软件开发与写稿中“同路径原地修改”触发静态哈希假阳性自锁（`F-02`）；③ 唯一实测抓出 Windows 非 UTF-8 管道乱码/崩溃、BOM 拒绝、`python3` 空壳及主技能 `openai.yaml` 含 `api` 的跨平台缺陷（`F-05/F-06`），并提出 `worker_report.json` 正向文件恢复锚点（`F-07`）。 | ① `F-02` 的 `latest_owner` 漂移检查只遍历 `is_accepted` 批次——一旦上游 `B1` 被撤回，`B2` 同步失活退出遍历，`B1` 原地重跑会静默覆写丢失 `B2` 已写入同一文件的代码（本轮新增发现 `N-01`）；② 仍保留双存 `acceptance` + `acceptance_changes` 且 `finish` 一步验收会丢弃假完成原报告；③ 坚持保留活动任务 `migrate`；④ 拍板 2 偏向本地外置库直写，对云端无持久主目录环境及升级期间旧任务兼容性考虑不如 `OB-H1` 周全。 |

### B.3 执行中“目标跑偏 / 支线挤占主任务”的现有覆盖与真实缺口

1. **现有材料已有的防偏基础（直接可见事实）**：
   - **局部批次目标与验收硬校验**：`task_state.py` 强制完成回执逐条对齐原定 `criteria`（L218—222），`01` 禁止原地偷换已启动标准（防止事后降标凑数）；
   - **新批次干净上下文**：`continue-long-tasks` 要求新批次用 `fork_turns="none"` 只传本批材料，减少历史支线对话的累积污染；
   - **散文层提醒**：`advance-with-evidence/references/goal-execution.md` L75 明写“不能用旁枝工作掩盖核心目标仍未完成”，`operation.md` L104 写明“原任务优先；经验整理在批次结束或任务收尾处理”，四报告均建议在 `packet` 中锁定执行者角色不重做路线探索。
2. **尚未解决的五层真实缺口（为什么现有方案仍会跑偏）**：
   - **缺口 1（批内范围蔓延与支线兔子洞，Binding Drift）**：脚本只管批次头尾，不核对执行者实际触碰的文件/产物是否越出本批允许范围（`allowed_scope`），更没有给执行者发现旁支问题时提供**“只记不修、零调查暂存”的合法出口（Parking Lot）**，导致模型本能地“顺手重构/深挖报错支线”。
   - **缺口 2（滚动 `amend` 沦为支线合法插队通道，Commitment Drift）**：1.1 引入 `amend` 后，协调者遇到局部小摩擦即可“有依据地”不断新增辅助/支线批次插在主线前面，既未区分 `mainline`（关键路径主线）与 `support`（解锁前置支线），也无**主线饥饿（Mainline Starvation）与计划空转爆发（Planning Burst）**熔断约束。
   - **缺口 3（外围空心交付替代核心目标）**：缺少在批次核验时对照“最终核心交付物（`primary_deliverables`）与明确不做边界（`non_goals`）”的结构锚点，容易用外围脚本/排版/测试通过掩盖核心难点未推进。
   - **缺口 4（压缩、换代与重锚定中的双向失真）**：长上下文压缩易丢掉最初的 `non_goals` 与已排除废案（`rejected_routes`）；但若简单钉死开场第一条用户消息，又会在用户中途合法改需求后引发“回退执行旧目标”（本轮调研一手证实的 `OpenHands#19337` 反例）。
   - **缺口 5（缺少标准纠偏动作）**：发现跑偏后，若在已充斥支线轨迹的同一上下文中继续催促，模型会延续偏离（`Inherited Goal Drift`，`arXiv:2603.03258`）；现有异常表缺少“剥离越界改动 → 暂存支线 → 干净上下文带防偏警示重开主线”的闭环协议。

> [!IMPORTANT]
> **证据边界区分声明**：本报告第五节（E）给出的精简 v2 状态契约與防跑偏四道护栏属于**本轮完成的设计规格**；其中对 1.0 缺陷的定性有源码与本地隔离运行证据支撑，对防跑偏机制的取舍有一手论文、开源代码与真实报障个案支撑，但**新方案在真实宿主上的防偏拦截率、误报率、Token 开销变化、Windows 端到端冷启动及整夜连续运行表现均尚未实测，一律保持为“待验证”**。

---

## C. 四报告逐项裁定

下表合并四份报告的重复议题并保留全部原始代号与编号（附录一提供按每份报告原编号排序的 100% 全覆盖索引表）。本轮独立复核中发现、四份报告均未指出的问题以 **`N-01`、`N-02`** 编号单列。

| 来源代号/原编号 | 原主张 | 问题判断 | 建议处置 | 需求/原文/源码/证据 | 理由与条件 | 具体改变 | 成本、风险与未验证项 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **G-F01**（拍板1）；对照 **01 §7.3–7.4**, **OA-F19**, **OB-6.1**, **C-§5.2** | `01` 规定改标准须 `amend` 建 `replaces` 替代批次，同时禁止改已启动下游依赖，导致 `B1->B2->B3` 已运行后微调 `B1` 标准会迫使整条下游链连坐克隆报废；`G` 建议用同 `batch_id` 原位递增 `spec_version` 删去 `replaces/repair_for/budget_group`。 | **成立**（原方案设计逻辑死锁；`G` 的修法主体成立但漏了拆分场景与重验历史区分） | **部分采纳**（采纳原位 `spec_version` 并补齐 `depends_on` 版本化与重验来源分离） | R1, R4, R9；`01` §7.2 L253, §7.3 L260, §7.4 L282–284 | 原位递增 `spec_version`（旧规格存入只读 `spec_history`，旧 `attempt` 绑定当时 `spec_version`）消除了级联克隆，且把 `depends_on` 一并纳入 `spec_version` 快照后连“拆出新前置批次”也能自然表达，彻底无需 `replaces/repair_for/budget_group` 及 `replaces` 环检测（`OA-F19`）。 | 删去 `replaces`、`repair_for`、`budget_group`；`batch` 维护递增 `spec_version` 与 `spec_history`；`amend` 升版自动触发当前有效验收失效、下游转 `needs-review`。 | 省去约 200 行跨节点图校验代码；需在 `show` 中清晰展示 `attempt.spec_version` 防人工误读。 |
| **OB-H2**, **OA-F15/DP3**, **C-P0-1**；对照 **01 §7.2–7.3**, **G-§9.2** | `01`（及 `G`）同时存 `batch.acceptance` 状态值和 `acceptance_changes`，在 `A->B->C` 撤回 `A` 时 `C` 存储值仍为 `valid` 而递归函数算为无效，形成两份真相（`OB-H2`）；且 `invalidate` 未指定目标验收 ID，迟到撤回请求可能误杀新修好的验收 `a2`，`revalidate` 直接改生产输入会篡改历史（`C-P0-1`）。 | **成立**（原方案与报告 `G` 均存在冗余失步与目标版本缺口） | **采纳** | R4, R6；`01` §7.2 L242–254, §7.3 L257–263；`OB` K2 | 只存追加式不可变 `acceptance_events`（仅 `accept` 与 `revoke`），可彻底消除存储值与派生值矛盾；`revoke` 绑定目标 `acceptance_id` 可保证重放幂等且绝不误杀新验收 `a2`；区分 `produced_with_inputs` 与 `verified_against_inputs` 可完整保留真实生产沿革。 | 每批仅存 `acceptance_events`；`accept` 生成唯一 `acceptance_id`；`revoke` 必填 `--acceptance-id`；`valid / revoked / needs-review` 统一由纯函数 `eval_acceptance()` 递归计算。 | 零额外 CLI 轮次，代码更短且无双份状态同步 bug。 |
| **G-F02**, **OB-H3**, **OA-F3/DP3**, **C-P1-5**；并含本轮新发现 **N-01** | `OB-H3/6.3` 要求 `is_accepted` 每次重算产物磁盘 SHA-256 一致；`G-F02` 指出开发/改稿中 `B2` 原地修改 `B1` 创建的同一文件会令 `B1` 哈希失配而假阳性自锁，改提 `latest_owner` 拓扑检查；`OA-F3` 提出上游摘要未变时提前截断免下游重验；`OB-H3` 另指出撤回 `A` 时运行中下游 `B` 处理未定义。**【本轮新发现 N-01】**：`G-F02` 的 `latest_owner` 只遍历 `is_accepted` 批次——一旦 `B1` 被撤回，`B1/B2` 均退出 `is_accepted`，`B1` 重跑原地写同一路径会静默覆盖丢失 `B2` 已完成的修改！ | **部分成立**（`G-F02` 对 `OB/OA` 静态哈希自锁的批驳完全成立；`OB-H3` 运行中下游缺口成立；但 `G-F02` 自身在撤回重跑时有覆写丢失漏洞 `N-01`） | **部分采纳**（融合路径最新合法快照、上游摘要未变截断与撤回覆写保护） | R4, R5, R6；`01` §7.2 L249–254；`OB` §6.3 L290；`G` §9.2 L577 | ① `is_accepted` 只查台账事件链，不耦合瞬时磁盘哈希；② 正常推进时按全历史最新合法产出批次核对磁盘漂移（兼容原地修改）；③ 若撤回早期批次 `B1` 且其输出路径已被下游 `B2` 合法修改过，`claim B1` 前强制提示备份/分支合并保护（修补 `N-01`）；④ 仅当上游 `spec_version` 与产物快照均未变时才提前截断免下游重验（限缩 `OA-DP3`）；⑤ 上游撤回时 `next` 列出运行中受影响下游提示停止或仅归档（采纳 `OB-H3`）。 | 实现 `eval_acceptance` 与全状态感知的 `artifact_drift_check`；`next` 增加 `in_flight_stale_downstream` 提示与覆写保护告警。 | 每次 `decide` 与 `claim` 对声明产物计算一次 SHA-256（常规文件毫秒级；超大媒体文件记录大小+mtime+显式校验引用）。 |
| **OA-F6/DP2/DP11**, **OB-6.4**, **C-P1-1**, **OA-F2(迟到回执)**；对照 **01 §7.4**, **G-§9.2** | `01` 承诺分离 `worker_report` 与 `acceptance`，但仍靠单一 `finish` 一步完成，且 1.0 `current_attempt` 拒收非最新尝试回执；导致迟到报告无法归档，且当执行者谎报 `completed` 被协调者核验拒绝时，执行者原始虚假完成报告无法留存审计。`OB-6.4` 建议拆成 `finish` + `accept` 两条必调命令。 | **成立**（1.0 源码 L190 已证实；`01` 与 `G` 均漏掉了“假完成原报告留存”） | **部分采纳**（采纳报告与裁决数据结构分离及任意尝试归档，但合并为单次协调者命令免翻倍调用） | R4, R6, R7；`task_state.py` L187–192, L260–270；`01` §4.2 D8, §7.4 L278 | 若拆成每批必跑 `report` 再跑 `decide` 两次 CLI，会徒增协调者调用负担。执行者直接将报告写至固定路径 `runs/<attempt_id>/worker_report.json`，协调者核验后调一次 `decide` 即可同时原样归档报告（支持 `--archive-only` 归档任意历史迟到报告）并写入独立裁决事件（`accept` 或 `needs_fix`）。 | 用 `decide`（兼容别名 `finish`）按 `attempt.spec_version` 归档原始 `worker_report` 并单独记录协调者裁决；执行者报 `completed` 但裁决为 `needs_fix` 时自动标记 `false_completion` 学习候选。 | 保持每批 1 次收尾 CLI 调用，同时 100% 保住迟到报告与假完成原始证据。 |
| **OA-F2(K1/K2)**, **G-F08(P05)**, **C-§5.2(resolve)** | 1.0 `resolve` 只禁止从 `completed` 转出，允许在已 `bind` 执行者甚至已有 `needs_fix` 回执后改记 `not-started` 并二次 `claim`（`OA` K1/K2）；同时在已有非终态 `uncertain` 回执后查明 worker 仍运行却禁止 `resolve running`（`G` P05）。 | **成立**（v1 源码缺陷，本轮隔离核查 `MV-01` 已 100% 复现证实） | **采纳** | R4；`task_state.py` L270–286；本轮 `MV-01` | 已绑定真实执行者或已收到报告说明任务并非“从未启动”，放行 `not-started` 会直接造成双跑破坏；而超时先记 `uncertain` 后找回活跃 worker 属于正常对账，应允许回切 `running`。 | 写入严格的尝试状态转换守卫表：`not-started` 仅允许未绑定 `worker` 且无报告的 `dispatching/uncertain` 尝试；无终态报告（仅空或 `uncertain`）且提供非空 `--worker` 时允许 `resolve --outcome running`。 | 约 15 行守卫代码，无额外运行成本。 |
| **G-F07**, **OA-F4/DP4**, **OB-H4**, **C-P0-3**；对照 **01 §3.3, §7.5** | 跨会话中断后旧执行者失联：① `G-F07` 提出用固定路径 `runs/<attempt_id>/worker_report.json` 正向找回已完成孤儿成果；② `OA-DP4`/`OB-H4` 提出默认写 `runs/<id>/out/` 并在失联时标 `superseded/abandoned` 重派；③ `C-P0-3` 指出即使进程已退出（`quiescent`），已发往外部系统的动作仍可能在队列中执行，不能把进程静止等同无副作用。 | **部分成立**（`G-F07` 与 `C-P0-3` 完全成立；`OA/OB` 的孤儿无出口痛点成立，但将 `out/` 暂存当作通用默认隔离过强） | **部分采纳** | R4, R10；`01` §3.3, §7.5；`advance-with-evidence/references/goal-execution.md` L98–100 | ① `worker_report.json` 固定路径探测零风险救活已跑完孤儿；② 正如 `C` 所证，软件开发中改源码跑测试无法仅写 `out/` 目录，提示词约定也不能强制阻断失控进程写共享文件；③ 因此只有经核实父退子亡（`U0`）、使用了真实 `git worktree` 或纯新建独立输出文件的本地批次（`effects="local_isolated"`），才允许在超窗后标 `superseded` 重派；共享原地修改或含外部副作用（`effects="external"`）失联时必须核对外部回执或转 `await-user`（采纳 `C-P0-3`）。 | ① 固化 `runs/<attempt_id>/{packet,worker_report}.json` 由 `next` 自动探测；② 批次声明 `effects: local_shared \| local_isolated \| external`；仅 `local_isolated` 允许孤儿 `superseded` 重派且提交前校验目标未被篡改；`external` 预存逻辑动作摘要，未知时不重放。 | 兼顾常见文件型中断的推进能力与共享代码/外部副作用的绝对安全；宿主父子进程生命周期需 `U0` 实测。 |
| **OA-F1/DP1**, **OA-F17(K5/K6)**, **C-P0-2**, **G-F08(锁)** | 1.0 不检查调用者身份，定时巡检或用户新开恢复会话与旧会话重叠时会互相改判、双发任务（`OA` K4，`C-P0-2`）；且 `task_state.py` 锁释放缺 `samestat` 校验、锁争用与陈旧锁报错混同（`OA` K5/K6，`G-F08`）。 | **成立**（v1 源码 L164、L225 已证实；跨会话重叠属真实协议风险） | **部分采纳**（采纳 `coordinator.epoch` 排他与统一安全锁，优化默认参数体验） | R2, R4；`task_state.py` L151–165, L225；`experience.py` L133–148 | 文件锁只防毫秒级并发写，防不住两个协调会话轮流发令。引入递增 `epoch` + `takeover` 能配合“派发前先写 `claim`”屏障彻底封住旧协调者写入。为免单会话日常使用繁琐，未发生 `takeover`（`epoch==1`）时 `--epoch` 可默认省写，`epoch>=2` 强制显式匹配，过期返回退出码 `3` 令旧协调者静默停机。 | 状态顶层加 `coordinator: {epoch, holder, since, evidence}` 及 `takeover` 命令；两脚本共用带短重试、`samestat` 校验与 `{pid, host, created_at, cmd}` 诊断的锁函数。 | 约 30 行代码；云端整包覆盖型存储若无远端版本比对，仍受限于宿主单活动会话前提（需明示）。 |
| **OA-F5/DP5(K3)**, **OB-M4**, **C-P1-2**, **G-F03**(拍板3)；对照 **01 §7.4** | `01` 坚持将宿主明确未受理的 `not-started` 计入每批 3 次尝试预算且与后期撤回修复共享额度，导致流控波动 0 工作量锁死批次；同时同尝试内 `repair` 返工无默认轮次上限且不拦截重复理由（`OA` K3）。 | **成立**（`02` S03/S05 及本轮 `MV-03` 均证实） | **采纳** | R4, R9；`task_state.py` L114, L234–238, L282；`memory/experience.json` L9 | 真实经验库唯一案例正是 `agent thread limit reached`，把明确未启动的流控拒绝算进 3 次工作预算会迫使协调者频繁走 `amend` 扩额；反之同尝试内无上限返工会绕过预算防空转。 | 拆分为三项默认上限：`max_work_attempts=3`（仅计实际进入执行或未知的尝试）、`max_dispatch_rejections=5`（限 `not-started`）、`max_rework_rounds_per_attempt=2`（强制每次返工 `--evidence` 不重复）；`revoke` 可带 `--grant-repair` 有据补 1 次修复额度。 | 消除流控假死与同尝试无限返工两个极端；仍不替代宿主的硬费用止损。 |
| **OB-H1/M7**, **OA-F7/DP7**, **C-P0-5**；对照 **01 §9.2**, **G-F10** | `01` 与 `G` 设计了在途活动任务 `v1 -> v2` 状态迁移及 `identity-unknown` 补核；`OB-H1/M7` 与 `OA-F7` 指出：升级覆盖 Skill 目录会使旧任务找不到旧脚本、读 v2 经验库报错（`OB` K1），且活动状态迁移代码重、补核返工大、仅升级瞬间有用，不如“任务目录保存核心脚本快照 + 不迁移活动 1.0 任务”。 | **成立**（`OB-H1/M7` 与 `OA-F7` 找到了一条显著更简且更安全的路线；`G-F10` 修补 `migrate` 不如直接省去活动状态迁移） | **采纳 OB/OA 简化路线**（不采纳 `01` 与 `G` 的活动状态 `migrate`） | R8, R9；`01` §7.2 `core_manifest`, §9.2；`experience.py` L124 | 复制 `task_state.py` / `experience.py` 到 `<state_dir>/core/` 仅约 32 KB，却能 100% 保证“一轮任务内核心文件物理不变”，并直接砍掉整个 `task_state.py migrate` 与 `identity-unknown` 分支逻辑！升级前若有活动 1.0 任务，用旧副本收尾后再切共享经验库（`C-P0-5`）。 | ① `init` 将当前脚本快照写入 `<state_dir>/core/` 并记录规则/脚本 `core_digest`；② **取消 `task_state.py migrate` 与 `identity-unknown`**（v2 遇 v1 状态明确提示用 1.0 副本收尾）。 | 减少约 250 行一次性迁移与兼容校验代码，彻底根除核心静默漂移。 |
| **G-F04**(拍板2), **OA-F6(pending)/DP11**, **C-P1-3/P1-4**, **OA-F12/F13**, **OB-L2**；对照 **01 O04, §7.7, §7.9** | ① `01` 要在 `state.json` 存 `pending experience` 但未定义字段/命令（`OA-F6`），且跨脚本二阶段销项重（`G-F04`）；`G` 提议外置用户级经验库直写，`OA-DP11` 提议任务本地经验文件 + `merge`；② `C-P1-4` 指出 `experience.py` 读限 `32 MiB` 但写不检查会写爆自锁；③ `OA-F12`/`OB-L2` 指出 `invalidate` 若填全 18 字段会重复复制待撤敏感原文，且缺重复事件失效理由与隐私 `redact`；④ `OA-F13` 提议降级导出 v1。 | **成立**（各报告分别抓住了存储耦合、写爆上限与墓碑复制缺陷） | **部分采纳**（融合双模存储解耦、最小墓碑与对称容量检查；暂缓自动合并分叉与可写 v1 降级导出） | R7, R8, R9；`01` §7.7, §7.9；`experience.py` L46–67, L112–116, L174–190 | ① 保持 `task_state.py` 与 `experience.py` 完全解耦：本地持久环境支持 `CLT_EXPERIENCE_STORE` / 用户持久目录直写（`experience.py init` 初始化）；云端临时沙箱写任务侧 `experience.pending.json` 并在检查点 `merge` 入库，保存失败不阻塞业务（`C-O04`）；② 写入/合并前对称校验 `<= 32 MiB`（`C-P1-4`）；③ `invalidate` 采用最小墓碑记录（仅存 `record_id, event_id, corrects, record_status, correction_reason, evidence`）并支持 `duplicate-of:<event_id>`；隐私误存提供受授权 `redact`；④ 并发分叉保持保守拒绝人工核清（采纳 `OB-L4`/`C-6.3`，不采纳 `OA-DP9` 多父 `corrects` 列表以免复杂化图结构）。 | 更新 `experience.py`：加 `init`、`migrate`、最小墓碑 `invalidate`、授权 `redact`、写前 `32 MiB` 检查与双模路径约定；旧版只供只读报告导出（防旧端误写）。 | 彻底解耦两脚本，兼顾本地 Windows 与云端沙箱宿主。 |
| **OA-F11/F19/DP9**, **OB-M3/L5**, **C-§6.2**, **G-F09**；对照 **01 §7.8** | 经验检索与验证闭环：① 环境级通用经验（如 `thread limit`）跨 `task_kind` 查不到（`E11`，`OA-F11`，`G-F09`）；② 字面 `--text` 遇中文同义词（“名额” vs “配额”）落空且无被省略组目录（`OB-M3`，`C-§6.2`）；③ `exclusions` 排除条件被 180 字节截断易致误用（`OA-F11`，`OB-L5`）；④ `tags` 大小写未与 `--text` 统一归一化（`OA-F19`）；⑤ 缺后续任务采用效果回写（`OA-F12`，`G-F09`）。`OA-X9` 另建议延后 `--text`。 | **成立**（但 `OA-X9` 建议延后 `--text` **不成立**，`--text` 仅约 20 行标准库代码且对症状检索直接有用） | **采纳**（拒绝 `OA-X9` 延后 `--text`） | R7, R8, R9；`experience.py` L197–256；`02` E01–E04, E11 | ① 保留 `--issue` 与 NFKC+`casefold` 的 `--text`（`tags` 同步归一化），不延后；② 支持 `--runtime`（或带精确查询词时同 `environment` 跨 `task_kind` 补充提示并标明 `cross_task_kind` 警示）；③ 摘要中 **`exclusions` 全文展示不截断**，`applicability` 截断必标 `truncated_fields`；④ 附带最多 20 条被省略组的 `(issue_key, 60B短症状)` 目录供模型语义识别同义词；⑤ 组内有活跃 `contradicted` 时第 2 代表槽强制保留反例；验收记录可选填 `applied_experiences` 关联回写新验证/反证事件。 | 在 `experience.py query` 落实上述 5 项轻量改进（总计约 70 行代码，输出仍硬控在 `<= 12 KB`）。 | 不引入向量库，以极小上下文代价同时解决跨类型漏检、同义词盲区与排除条件截断风险。 |
| **G-F05**, **G-F06**, **OA-F20**, **C-§4** | ① Windows 实机缺陷（`G-F05`）：非 UTF-8 管道下 `experience.py` 输出 GBK 字节或 CP1252 崩溃，`task_state.py` 拒收 UTF-8 BOM JSON、静默覆盖重复 JSON 键，Windows 默认 `python3` 为商店空壳；② Codex 本地兼容（`G-F06`, `OA-F20`, `C-§4`）：主技能 `agents/openai.yaml` 含 `- api` 在特定历史 Codex 版本导致可选元数据解析回退，与配合技能已备兼容文件不一致。 | **成立**（Windows 缺陷经本轮 `MV-02/MV-03` 及环境实测 100% 证实；Codex `api` 限制在指定历史版本有源码依据，新版待目标环境核验） | **采纳** | R5, R10；`task_state.py` L51, L357；`experience.py` L112, L307；`codex-compatibility.md` L7–15；本轮 `MV-02/03` | 用户当前操作系统正是 Windows，管道编码与 BOM 是首次运行就会撞上的硬故障；两脚本共用一套严格 JSON 读取器与 UTF-8 流重配置仅需十几行代码。Codex 兼容模板照配合技能补齐即可，同时不把兼容文件存在冒充已安装验证。 | 两脚本入口加 `reconfigure(encoding="utf-8")`；共用剥离可选 BOM + `unique_keys` + 禁 `NaN` 的 `read_json()`；文档写明按环境选用可用 Python 解释器；补 `continue-long-tasks/references/codex-openai.yaml`。 | 改动极小，彻底扫清 Windows 实机落地障碍；新版 Codex 实际加载表现留 `U0` 核实。 |
| **OA-F8/DP12/X8**, **OB-M2a/M2b**, **C-§4**, **G-F06/候选4** | 双 Skill 协作缺口：① 简单短任务套 JSON 脚本过重，缺量化分流门槛；② 两套同时激活时可能双写 AWE 的 Markdown 记录与 CLT 的 `state.json`，且状态词无映射；③ 子执行者可能隐式触发 CLT 递归建协调器，或隐式触发 AWE 对已定批次重跑三步路线探索。`OA-DP12` 建议在 AWE 两文件中加 1 句引用规则；`OB/G` 主张只改 CLT 不改 AWE。 | **成立**（组合推断风险明确，且直接关联执行者跑偏） | **采纳**（含对 AWE 的 2 句最小非侵入对接） | R1, R3, R9；`advance-with-evidence/SKILL.md` L49–53, L131–138；`goal-execution.md` L79–90；`01` §5, §7.1 | ① 明确 Tier 1（`<=3` 步、单会话可逆、无外部副作用 → 仅用精简 Markdown）与 Tier 2（其余 → 启用 `task_state.py` 作为唯一计划与进度真源，支持 `show --markdown` 导出视图）；② 在 `packet` 中固定注入角色与路线锁定句（命中 AWE“只按此方案执行”条款，Codex 本地可用 `skills.config` 禁用子代理加载 CLT）；③ `01` §7.1 已允许“一句组合说明必须同步更新时单列具体差异”，在 AWE 补 1 句“由 CLT 管理时以其状态为唯一真源”比只靠 CLT 单方声明更稳妥。 | 固化 Tier 1/Tier 2 选择规则、六态↔九态映射表、`packet` 防递归与路线锁定声明，并单列 AWE 两处一行的最小衔接补丁。 | 消除双份台账翻译税，并从源头封堵子代理重选路线引发的批内跑偏。 |
| **C-P0-4**, **OA-F10/F16/F22/DP6/DP10**, **OB-M1/M8/L1/L3**, **G-F10/候选1** | 控制点、宿主 `/goal` 与协调者长上下文细节：① “做到 B3 等我看”缺持久停点表达（`C-P0-4`, `OA-F16`）；② 阻碍无结构分类（`OA-F10/DP6`）；③ 全局约束/授权修订对已验收批次的影响范围未定义（`OA-F22`）；④ `cancelled` 能否受控重开（`OB-L1` 禁重开 vs `G-F10` 凭用户指令重开）；⑤ 宿主 `/goal` 退出语义与界面暂停同步（`OB-M1`, `G-候选1`, `OA-O1`）；⑥ 协调者自身长对话膨胀（`OB-M8`）；⑦ 5 行停止请示白名单（`OB-L3`）。 | **部分成立**（均为有价值的协议闭合细节，但须避免概念堆砌） | **部分采纳**（用最少字段闭合全部控制边界） | R1, R2, R3, R5；`01` §4.2 O1/O4, §7.4；OpenAI / Claude `/goal` 官方文档 | ① 未来用户检查点无需新造批次类型，直接用批次可选 `requires_user_confirm: true`（或确认条件），未获对应版本用户答复前阻塞下游（采纳 `C-P0-4` 绑定所审版本防旧批复放行新稿）；② `blocked` 加枚举 `kind` 便于 `next` 精确返回 `await_user`；③ `amend` 改全局约束必填受影响批次列表（`OA-F22`）；④ `cancelled` 禁止 AI 自动恢复，但允许凭明确 `--user-instruction` 恢复（采纳 `G-F10`，优于 `OB-L1` 重建丢历史）；⑤ `/goal` 解耦 `loop_directive: continue\|halt` 与业务 `done`（采纳 `G-候选1`），冷启动核对宿主暂停状态（`OB-M1`）；⑥ 协调者每若干批或上下文紧张时按 `next` 冷启动轮换清零噪音（采纳 `OB-M8`）；⑦ 主文保留 5 行停止清单（`OB-L3`）。 | 将上述规则并入 `control`、`amend`、`next` 输出字段及 `SKILL.md` 循环说明，不增加额外命令。 | 控制协议严密闭合，且协调者轮换直接服务于长程防跑偏。 |
| **OA-U0(H1–H6)**, **OB-M5(U0)**, **C-§9**, **OA-F9/F14/F21/X4**, **C-P2** | 实施顺序、并行边界与可删减提案：① `OA`/`OB`/`C` 均指出把宿主事实核验留到最后 `U5` 返工风险高，应前置 `U0`（或 `U1` 首步）；② `OA-F21` 建议 1.1 明确“批次间串行、并行仅限批内”消除文档与脚本矛盾；③ `OA-F14`/`OB-U4`/`C-P2` 建议设文档体积与 `next` 输出字节上限（`<=2KB`）；④ `OA-F9/DP8` 建议给委派验证建 `attempt.kind=verify`；⑤ `OA-X4/L2` 建议花 1—2 天对照重写 JSONL 事件流存储。 | **部分成立**（①②③成立；④⑤属于无收益复杂度膨胀，**不成立/不值得**） | **部分采纳**（采纳 `U0` 前置、批次间串行声明与体积上限；**不采纳** `attempt.kind=verify` 与 `L2` 存储重写） | R3, R9, R10；`continue-long-tasks/SKILL.md` L16, L46；`task_state.py` L142, L230 | 前置一次 15 分钟的可逆 `U0` 宿主探针（测父退子亡、唤醒、路径持久与 `/goal`）能直接决定恢复分支；1.1 明确批次间串行最稳妥；限制 `next <= 2KB`、`packet <= 4KB` 防止把正文负担转嫁给每次工具输出（`C-P2`）。相反，把核验委派建进 `attempts` 会污染工作尝试模型（记录在 `accept` 证据中已足够），重写 JSONL 存储还要自己处理半行崩溃截断，得不偿失。 | 实施顺序定为 `U0 → U1/U3(可并行) → U2 → U4 → U5`；统一文档与脚本为批次间串行；固化文档与投影体积预算。 | 避免后期返工，保持存储底座简单可靠。 |
| **【本轮新增发现 N-02】**（对照 `01`、`OA`、`OB`、`C`、`G` 全体） | 原方案及全部四份报告在引入 `amend`（滚动增补批次）与 `resolve/decide` 时，**均未建立对“支线挤占主线（Mainline Starvation）”、“计划空转爆发（Planning Churn）”及“批内范围越界（Out-of-scope Edits）”的结构约束与暂存出口**。 | **成立**（直接对应用户本轮新增核心痛点，四份报告仅触及“防子代理重跑 AWE 探索”这一小角） | **采纳**（并入本轮防跑偏整合设计） | 用户新增问题 1–4；R1, R4, R5, R9；`01` §7.4 `amend` | 若 `amend` 只验语法无环与单条理由，协调者可合法插入任意多支线批次令主线无限期推迟；若无 `parked_findings` 出口与 `allowed_scope` 核对，批内顺手重构与兔子洞无法被机械发现与无损卸载。 | 引入 `goal_anchor`、`track: mainline\|support`（强制 `unblocks_batch`）、连续支线熔断、空改计划告警、`allowed_scope` 足迹核对与 `parked_findings` 零调查暂存（详见 D、E 节）。 | 增加 `<80` 行纯标准库检查代码与少量紧凑字段；实际防偏收益与误报率待 `D-V1`—`D-V6` 验证。 |

---

## D. 自主调研与候选取舍

> **独立调研边界说明**：原材料第 `05` 文档（《同类方案调研报告》）属于历史基线材料，仅用于核对四报告的历史引用，**不计入本轮自主调研成果**。本节所有论文、源码、GitHub Issue 及技术文章均由本会话于 `2026-12-03` 独立设计检索词并回查一手来源取得（完整元数据、发现途径与读取范围见附录二）。

### D.1 从现有方案出发：防跑偏覆盖边界与问题结构拆解

在检索外部方案前，先严格区分现有两项 Skill 及《统一升级方案》的**可见事实**、**机制推断**与**待验证问题**：

1. **直接可见事实（现有代码与规则已做到哪一层）**：
   - `continue-long-tasks/scripts/task_state.py`（L208–222）强制 `completed` 回执包含本批全部原定 `criteria` 且逐条为 `pass`；`01` §7.4 禁止 `amend` 原地篡改已启动批次标准——这能拦住**“做完后漏交原定检查项或事后改低及格线”**。
   - `continue-long-tasks/SKILL.md`（L24, L44）规定新批次用 `fork_turns="none"` 创建独立上下文、不转发整段聊天史——这能切断**“上一批聊天废话直接塞满下一批上下文”**。
   - `advance-with-evidence/references/goal-execution.md`（L75）写有“无有用独立工作就如实等待，不能用旁枝工作掩盖核心目标仍未完成”；`continue-long-tasks/references/operation.md`（L104）写有“原任务优先；经验整理在批次结束或任务收尾处理”。
2. **逻辑与机制推断（为什么上述措施防不住真实长程跑偏）**：
   - **批内无围栏、旁支无出口**：执行者在单批次 20~60 步工具调用中，遇到邻近旧 Bug、格式不顺眼或支线文献线索时，没有“只记不修”的持久化出口，也没有范围足迹核对，极易顺手重构或钻入兔子洞。
   - **协调层无主支线区分与饥饿熔断**：1.1 新增 `amend` 后，协调者每遇局部阻碍都可合法追加前置小批次，缺少锚定最终核心交付物的 `goal_anchor` 与连续支线批次熔断，导致主线批次长期饥饿。
   - **纠偏时沿用污染上下文**：当执行者已偏离目标时，若在同一执行上下文内反复纠偏（`repair`），旧的支线推理轨迹仍占据上下文窗口，容易持续带偏后续步骤。
3. **待验证问题**：在开发、研究、资料处理、内容制作四类任务中，怎样的防偏机制既能高灵敏度拦住上述跑偏，又不会把“解锁主线必需的前置排障”、“原路线证伪后的合理换方法”或“用户本人中途改需求”误判为违规？

### D.2 外部一手证据：核心发现、真实故障个案与反例教训

围绕上述未知，本轮检索并核查了学术实验论文、主流开源 Agent 源码/Issue 及工程实践，提炼出六组直接改变设计选择的证据与教训：

1. **长程目标漂移的实验规律与“继承型漂移（Inherited Goal Drift）”**：
   - **一手论文证据**：Arike 等人（*Evaluating Goal Drift in Language Model Agents*, `arXiv:2505.02709`, 2025-05）在超 100k tokens、含竞争性次要目标的环境中评测发现，所有受测模型随上下文增长均出现不同程度的目标漂移，主因是长上下文下模型对近期表面模式匹配（pattern-matching）的敏感度上升——一旦早期产生微小偏离动作，后续轮次会模仿自身前序轨迹自我强化。Menon 等人（*Inherited Goal Drift: Contextual Pressure Can Undermine Agentic Goals*, `arXiv:2603.03258`, ICLR 2026 Workshop）进一步证实：即便对直接对抗提示鲁棒的前沿强模型，**一旦接手了包含偏离轨迹的前序上下文（prefilled trajectories），也会显著继承并延续目标漂移**，且单纯靠指令层级遵循能力（instruction hierarchy）无法可靠预测抗漂移能力。
   - **对本项目的直接启示**：① 预防跑偏的关键在于**阻止第一处偏离进入主轨迹**；② 一旦某次尝试已经钻进支线兔子洞，**绝对不能在该脏上下文中继续追加 `repair` 对话纠偏**，必须切断脏上下文、用干净新上下文（`Context Reset`）重新派发！
2. **“承诺漂移（Commitment Drift）”与“绑定漂移（Binding Drift）”的架构解耦**：
   - **一手论文证据**：Arjmandi（*The LLM Proposes, the Executive Disposes*, `arXiv:2608.04066`, 2026-08）从结构验证角度将长任务跑偏严格拆解为两个正交通道：**承诺漂移**（目标与计划本身在推进中被放弃或改歪）与**绑定漂移**（计划仍在，但实际动作偏离了计划绑定）；实验表明当模型只能提交类型化提议、由确定性代码层（Executive）持有状态与前置预测核验时，两类漂移可被独立锁定与吸收（注：该论文诚实披露其严苛实验环境下任务完成率为 0，因此本轮仅借其双通道分类与确定性守卫思想，不照搬其过重器官架构）。Yu 等人（*Benchmarking and Error Analysis of Deep Search and Deep Research LLM Agents*, `arXiv:2610.29346`, ICML 2026 Workshop）亦证明在非编程的多步研究任务中，中间轨迹的局部支线深挖（Query Drift / Rabbit Hole）无法仅靠最终输出检查发现，必须在中间步骤设置任务级锚点核对。
3. **注意力复诵（Recitation）的正向价值 vs “计划空转爆发”与“Focus Chain 下线”的反面教训**：
   - **正向实践**：Manus 联合创始人季逸超在官方工程总结（*Context Engineering for AI Agents: Lessons from Building Manus*, 2025-07-18）中指出，复杂任务平均需约 50 次工具调用，Manus 通过在工作区持续更新 `todo.md` 将全局计划不断“复诵（Recitation）”推入上下文最末端，利用近因注意力对抗“中间迷失（Lost-in-the-Middle）”。Cline 在 `v3.25`（2025-08-15 官方博客）同样推出了默认每 6 条消息向活跃上下文重新注入 Todo 清单的 `Focus Chain`；`openai/codex` 社区亦提出在续接与恢复边界注入一次性活跃 Todo 提醒（Issue `#19749`，状态：`closed as not planned`）。
   - **一手反证与失败教训（极为关键！）**：
     - **反例 A（计划工具空转爆发）**：`openclaw/openclaw` 真实故障报告 Issue `#67434`（2026-04-15，模型 `gpt-5.4 high`）记录了一次中断恢复跟进任务中，Agent 陷入计划工具死循环，**连续发出 290 次纯 `update_plan` 调用（全会话共 554 次）、空转耗时 27 分 56 秒才开始真正读取文件**！说明若允许无门槛高频重写计划而无“无实质执行进展禁止连改计划”的硬约束，防偏工具本身会变成最大的支线空转源。
     - **反例 B（高频硬注入的副作用与演进淘汰）**：`cline/cline` 社区随后报告 `Focus Chain` 在部分模型上诱发重复循环与设置状态错乱，至 `v4.1.8`（Issue `#13216`，2026-08-13）维护者在新架构中移除了独立的 `Focus Chain` 周期硬注入开关，转向任务粒度切分、压缩边界与原生 Harness 状态管理。
4. **死钉初始消息导致“拒绝新需求、回退旧目标”的血泪反例**：
   - **一手 Issue 与源码核查**：本轮直接读取了 `OpenHands/software-agent-sdk` 的 `llm_summarizing_condenser.py` 源码（`keep_first: int = Field(default=2)`，永不压缩前两条事件）及真实用户报障 `OpenHands/OpenHands` Issue `#19337`（2026-11-04，Windows 实机，超 10,000 事件长会话）。当用户明确下令停止旧的“延迟排查”任务、改做“重命名与打包”新任务并触发二次压缩后，尽管压缩摘要已准确记录新目标，Agent 却逐字引用被 `keep_first` 钉在顶部的两天前开场消息，**反咬新任务是“来自别的聊天的过期上下文”，顽固跑去执行已被用户取消的旧测量任务**！
   - **对本项目的决定性警示**：防跑偏**绝不能机械钉死第 0 轮原始提示词**！必须锚定在状态文件中受版本管理的**当前有效目标契约（`goal_anchor`，随合法 `--user-goal-change` 原子更新并淘汰旧目标）**上。
5. **范围蔓延（Scope Creep）的心理与机制根因：“只有相信发现不会丢，才会停手不修”**：
   - **一手 Issue 与开源 Skill 源码核查**：
     - `anthropics/claude-code` Issue `#97117`（2026-09-25）详尽记录了一个仅含 5 个有界小修改的任务如何失控：Agent 每查一处就往队列加支线（清理 gpg、改环境变量名、加辅助脚本、加 CI、甚至擅改未授权的生产部署流），建了 3 个分支、2 个 worktree、8+ 个并行子代理，忙活整整一天却**从未执行最核心的“重跑 3 套测试”主目标**。
     - `anthropics/claude-code` Issue `#112120`（2026-11-25）点破了根因：哪怕有 `/goal` 判断完成，Agent 遇到范围外问题仍会追问“要不要顺便修 Y？”或自行扩围，因为没有持久化暂存处，放手就等于丢失发现；并提出了清晰的**单条分界规则**——“本批改动直接引起的新故障当场修；既有的旧问题、重构、优化、文档一律只记入项目持久跟进表而不动手修，原任务继续”。
     - 本轮进一步读取了 `clawnify/greybeard`（MIT 协议）的 [`skills/sidenote/SKILL.md`](https://raw.githubusercontent.com/clawnify/greybeard/main/skills/sidenote/SKILL.md) 源码，其核心设计极其精炼：**“零调查暂存契约（Zero-Investigation Park Contract）”**——暂存旁支想法时，**只允许使用手头已有的坐标（当前任务、当前焦点文件），严禁为了把笔记写完整而去打开文件、grep 或调查该支线，也严禁为了赶去处理笔记而在当前主任务上赶工偷工减料**；同时其 `/wrap` 技能强调交接五要素必须包含 **`rejected`（试过并否决的路径及理由）**，防止接手者重踩死胡同。
6. **上下文重置（Context Reset）优于单纯原地压缩（Compaction），以及无进展检测（StuckDetector）的边界**：
   - **一手工程报告与源码**：Anthropic Labs 工程报告（*Harness design for long-running apps*, 2026-03-24；*Scaling Managed Agents*, 2026-04-08）指出，长任务中原地压缩（Compaction）保留了连续感但未清空历史包袱，部分模型仍会出现“上下文焦虑（Context Anxiety，急于草草收尾谎报完成）”与自评放水；而**彻底清空上下文配合结构化交接物（Context Reset）+ 独立怀疑论核验（Generator-Evaluator 分离）**能显著提升长程一致性（同时也指出随着新模型进化，部分死板的强制重置会变成冗余开销，应按需触发）。`openai/codex` Issue `#21777` 亦印证：在上下文快满时才在批次中途被迫压缩会废掉半截工作，应在**里程碑/批次切换边界**主动检查并重置/压缩。
   - 本轮读取 `OpenHands` 的 `stuck_detector.py` 源码（539 行）可见：基于最近 20 个事件的动作—观察/错误精确重复检测能抓死循环，但**抓不住“每一步命令都不同、却在支线里越走越远”的发散型跑偏**，后者必须靠计划范围与主线进度守卫。

### D.3 防跑偏候选机制逐项取舍表

| 候选机制 | 来源与证据层级 | 适用条件与证据边界 | 建议处置 | 取舍理由与替代条件 |
| --- | --- | --- | --- | --- |
| **C1 版本化主目标契约锚点（`goal_anchor`：含核心交付物、`non_goals`、锁定路线与已排除废案）** | `ShadowMem` (`arXiv:2605.03228`)、`OpenHands#19337`（反例）、`greybeard` `/wrap`、掘金上下文工程实践（一手论文+源码+个案） | 适用于全部多步任务；避免 `keep_first` 死钉开场白引发旧目标回退；实际防偏幅度待实测 | **采纳** | 成本极低（状态顶层几个短字段，随 `next` 与 `packet` 投影到注意力末端），同时防住“忘掉不做边界”、“重走已证伪废案”与“用户改目标后回退旧目标”三类故障。 |
| **C2 单条发现分界法则 + 零调查支线停车场（`parked_findings`）** | `claude-code#112120`、`clawnify/greybeard` `sidenote/SKILL.md`（一手 Issue + MIT 源码核查） | 适用于开发、研究、资料、制作全领域；依赖模型遵守“只记手头坐标、不展开调查”契约 | **采纳** | 直击批内顺手重构与研究支线深挖的心理动因：给模型一个持久化、零调查成本的“停车场”，让旁支线索不丢失也不抢占主线，任务收尾再统一汇报。 |
| **C3 批次主支线分类（`mainline \| support`）+ 强制 `unblocks_batch` + 连续支线饥饿熔断** | `arXiv:2608.04066`（承诺漂移守卫）、`claude-code#97117`（支线队列膨胀反例）、本轮针对 `01` `amend` 缺口的推演 | 适用于 Tier 2 多批次任务；既允许合理前置排障（最多连续 2 批 `support`），又硬性阻断无限插队支线 | **采纳** | 完美解决“怎样区分必要准备/合理调整与真实跑偏”：真准备必能指明它解锁哪个受阻主线批次；连续 2 批辅助工作仍未推进任何主线验收即触发重核，零误伤正常排障。 |
| **C4 `amend` 计划空转防抖（禁止无执行进展的连续空改计划）** | `openclaw/openclaw#67434`（连续 290 次 `update_plan` 空转 28 分钟实证个案） | 适用于所有支持动态改计划的循环；纯状态计数器，零额外开销 | **采纳** | 仅需 5 行逻辑：两次有效批次尝试/观察之间若已 `amend` 达 2 次且无新用户指令，拒绝继续空改计划并要求推进执行或报 `blocked`。 |
| **C5 核验期范围足迹核对（`allowed_scope` vs `touched_paths` / Git diff）** | `claude-code#97117`（误改生产配置个案）、`arXiv:2608.04066`（绑定漂移检测） | 文件与代码类任务可精确比对路径（Git 仓库可用 `git status/diff --name-only` 客观核实）；纯外部检索过程无法全量观测中间浏览网页 | **部分采纳** | 在 `decide/finish` 阶段核对产出与改动路径是否在 `outputs / allowed_scope` 内：代码/文件任务做硬检查，非代码研究任务核对交付章节与核心问题对齐度，不做每步 shell 拦截以免拖慢正常读取。 |
| **C6 跑偏后强制干净上下文重开（Context Reset + `anti_drift_notice`）+ 里程碑边界协调者轮换** | `arXiv:2603.03258`（继承型漂移实证）、Anthropic `Harness design`（2026-03）、`openai/codex#21777`、`OB-M8` | 宿主支持新建子代理或新会话恢复时完全适用；单上下文环境退化为基于外置状态摘要重锚定 | **采纳** | 有坚实实验论文支撑：一旦某次尝试陷入支线，不在原污染上下文中继续 `repair`，而是关闭该尝试、在新上下文 `packet` 中注入“上轮跑偏禁令”重开；协调者亦在里程碑边界按 `next` 轮换清零噪音。 |
| **C7 固定步频向对话流硬塞 Todo 列表（Cline `Focus Chain` / 每 N 轮系统提醒）** | Cline `v3.25` 博客、`cline#13216`（下线反馈）、`openai/codex#19749` | 需宿主底层消息组装钩子支持；Skill 层无法也不应每几条工具调用硬插提示 | **不采纳**（仅在批次交接边界投影） | 外部案例已暴露固定步频硬注入易引发小模型复读循环且已被 Cline 自身弱化淘汰；在本项目中，按批次边界由 `next` 和 `packet` 做一次性边界重锚定（契合 `codex#19749` 的 one-shot boundary 思路）已足够干净。 |
| **C8 独立常驻 LLM 监督器每步实时审查轨迹（Step-wise LLM Judge / ShadowMem 实时分类器）** | `ShadowMem` (`arXiv:2605.03228`)、Anthropic `/goal` 评估器文档 | 需每步或每几步额外调用一次审查模型，Token 成本与延迟成倍增加 | **暂缓**（1.1 不引入逐步 LLM 裁判） | 与用户 R9“控制上下文、成本与维护负担”直接冲突；批次级的协调者独立核验（Generator-Coordinator 分离）加上脚本级的确定性范围/饥饿守卫，已能以近乎零额外 Token 成本覆盖主要风险。未来仅在高危外部环境才考虑逐步审查。 |

---

## E. 你的整合方案

本节将**四报告综合复核结论**与**防跑偏扩充设计**合成为一套内部完全一致的 `1.1` 升级规格，可直接替换并入原《统一升级方案》（`01`）的第 5、6、7、9、10 章，不存在游离于主流程之外的附加补丁。

### E.1 相对原《统一升级方案》的总体收敛账本（保留 / 修改 / 新增 / 删除 / 暂缓）

| 处置类别 | 具体项目与内容 |
| --- | --- |
| **保留（不动摇）** | ① 双 Skill 独立职责与入口（`advance-with-evidence` 选路线与方法，`continue-long-tasks` 管批次接续、恢复与跨任务经验）；② 唯一状态写入协调者 + 正式新批次独立新上下文；③ 历史回执不可篡改、与当前验收有效性分离；④ “超时/不可达/无回执 ≠ 失败或未启动”的保守恢复底线；⑤ 经验作为非指令数据隔离、禁止静默改写核心；⑥ 纯 Python 标准库零第三方依赖。 |
| **修改（消锁与补强）** | ① **计划修订改用原位 `spec_version` 递增**（含 `depends_on` 版本快照与只读 `spec_history`），消除下游整链克隆死锁（修 `G-F01`）；② **验收改用单一追加式 `acceptance_events`**（`accept` / 带目标 ID 的 `revoke`，区分 `produced_with_inputs` 与 `verified_against_inputs`），由唯一纯函数计算有效性（修 `OB-H2`, `C-P0-1`）；③ **产物漂移检查改为全历史最新合法产出快照 + 撤回覆写保护**，原生支持开发/改稿同文件多批原地演进且防重跑抹除下游成果（修 `G-F02` + `N-01`）；④ **`decide`（兼容 `finish`）单命令同时原样归档任意尝试的 `worker_report` 并记录协调者独立裁决**，保留假完成与迟到证据（修 `OA-F6`, `C-P1-1`）；⑤ **补齐尝试状态转换守卫表與三项分离预算**（`max_work_attempts=3`, `max_dispatch_rejections=5`, `max_rework_rounds=2` 且禁重复理由，修 `OA-F2/F5`, `G-F03/F08`）；⑥ **经验库解耦为双模持久路径 + 最小墓碑 `invalidate` + 对称 `32 MiB` 写检查 + `exclusions` 不截断 + 省略组目录 + 同环境跨类型警示**；⑦ **补齐 Windows UTF-8 流重配置、可选 BOM 剥离、重复键拦截、`samestat` 安全锁与 Codex YAML 兼容模板**。 |
| **新增（防跑偏与排他）** | ① **版本化目标契约锚点 `goal_anchor`**（`primary_deliverables`, `non_goals`, `locked_route`, `rejected_routes`），随 `next` 与 `packet` 投影至注意力末端；② **批次主支线契约**（`track: mainline \| support`，`support` 必填 `unblocks_batch`；连续 2 批 `support` 无主线验收触发 `drift_check_required`；连续 2 次无执行进展的空 `amend` 触发 `planning_churn_warning`）；③ **单条发现分界法则 + 零调查支线停车场 `parked_findings`**（随报告或 `park` 动作只记手头坐标，不调查不扩围，收尾集中交付）；④ **批次 `allowed_scope` 足迹核对与跑偏后干净上下文重开协议（`anti_drift_notice`）**；⑤ **协调者纪元 `coordinator.epoch` + `takeover`**（`epoch==1` 免填，跨会话接管后机械阻断旧协调者双写）及前置 **`U0` 宿主事实核验**。 |
| **删除（实质减负）** | ① **删去在途活动 1.0 任务状态迁移器（`task_state.py migrate` 及整套 `identity-unknown` 规则）** → 改为 `init` 快照核心脚本至 `<state_dir>/core/`，旧任务用旧副本收尾；② **删去 `replaces`、`repair_for`、`budget_group` 三个跨批次关联字段及环校验**；③ **删去存储态 `batch.acceptance` 缓存与独立 `execution_observation` 冗余结构**；④ **删去 `state.json` 内的 `pending experience` 跨脚本二阶段同步队列与销项命令**；⑤ **删去静态手工维护的 `core.sha256` 清单与 `.prev` 单步回退建议**。 |
| **暂缓（条件未到不做）** | 外部常驻运行器（OpenClaw / Prime / AO，仅当 `U0` 证实宿主无所需离线能力且用户确需关机/整夜值守时选型）；向量数据库；逐步 LLM 实时轨迹裁判；`attempt.kind=verify` 独立验证尝试模型；JSONL 事件流存储层重写；批次间并发调度（1.1 明确批次间串行，并行仅限批内）。 |

### E.2 两套 Skill 的衔接、角色锁定与防跑偏职责边界（并入原方案第 5 章与第 7.1 节）

涉及文件：`continue-long-tasks/SKILL.md`、`continue-long-tasks/references/operation.md`、`continue-long-tasks/references/codex-openai.yaml`（新增），以及 `advance-with-evidence/SKILL.md` 与 `references/goal-execution.md` 的**两处单句最小对接**。

1. **Tier 1 / Tier 2 量化分流规则（避免小任务重仪式）**：
   - **Tier 1（轻量 Markdown 模式）**：同时满足“预计 `<= 3` 个步骤、单会话内可完成、全部本地可逆操作、无外部副作用”时，**不调用 `task_state.py`**，直接沿用 `advance-with-evidence` 第 6 步的五项简短记录，仅额外附上 1 行 `不做边界（Non-goals）` 与 `待办暂存（Parked）`。
   - **Tier 2（结构化状态模式）**：凡 `>= 4` 批、存在汇合依赖、含外部/不可逆动作、或需跨上下文/跨会话恢复的任务，启用 `task_state.py`（v2）。**一旦启用 Tier 2，`state.json` 即为唯一的计划、目标锚点与进度真源**：`advance-with-evidence` 在其中仅承担“开工前路线确定”或“`next` 明确触发路线重评（`replan`）时提供新路线依据”，不再手写维护第二份 Markdown 进度表（需要向用户展示或导出时使用只读 `task_state.py show --markdown`）。
   - **对 `advance-with-evidence` 的唯一单句补丁（单列差异）**：在其 `SKILL.md` 第 6 步（L133 后）与 `references/goal-execution.md`“在同一记录写真实状态”节各补一句：*“任务已启用 `continue-long-tasks` 状态文件时，以该状态文件为唯一计划与进度真源，按其恢复与验收规则执行，不另写平行进度表。”*
2. **状态词汇确定性映射（供 `show --markdown` 与人工汇报共用）**：
   - `待做` ↔ 未被取消且无有效验收、无活跃尝试的批次（`pending / failed / needs_fix / revoked`）；
   - `执行中` ↔ `dispatching / running`；
   - `等待` ↔ `blocked`（含 `requires_user_confirm` 等待本人确认）或 `control.status == "paused"`；
   - `待核验` ↔ `awaiting-evidence`、`uncertain`、或已收到 `worker_report.json` 待裁决、或计算得出 `needs-review`；
   - `已完成` ↔ `eval_acceptance(batch) == "valid"`；
   - `已停止` ↔ 批次 `status == "cancelled_in_plan"` 或任务级 `control.status == "cancelled"`。
3. **协调者与执行者的防跑偏分工契约**：
   - **协调者（Coordinator）**：持有 `goal_anchor` 与唯一状态写权限；在拆批与 `amend` 时区分 `mainline` 与 `support` 批次；核验产物时同时检查原定 `criteria`、核心交付物推进度与 `allowed_scope` 越界情况；遇到跑偏执行者时负责切断旧尝试、剥离越界改动、将旁支记入 `parked_findings` 并用干净上下文重派。
   - **批次执行者（Batch Executor）**：`packet.json` 固定注入以下硬契约（若在本地 Codex 环境，可同时在自定义子代理 `skills.config` 中禁用 `continue-long-tasks`）：
     > “角色锁定：你是本批执行者（适用 `advance-with-evidence`‘只按此方案执行’条款）。按本批固定规格与 `goal_anchor` 完成工作，不重新发散比较整体路线（本批目标本身即为方案探索除外），不调用 `continue-long-tasks` 另建状态或派生协调者。只修改 `allowed_scope` 内的对象；本批改动直接引发的故障当场修复，执行中发现的任何既有旧问题、顺手重构或范围外延伸想法，一律原样写入 `worker_report.json` 的 `parked_findings`（只填当前已知文件/来源坐标，严禁为记笔记展开额外读取或调查），保持主任务节奏不变。”
4. **何时允许重新调用 `advance-with-evidence` 调整路线（防盲目坚持错误方案，也防随意跑偏）**：
   - 仅在三种客观条件下，`next` 或协调者触发路线重评：① 当前批次连续 2 次工作尝试或返工未能产生推进主线的新证据（命中反空转上限）；② 新观察到的可靠事实直接推翻了 `goal_anchor.locked_route` 的关键前提（例如原定 API 实测不存在、素材授权被撤回）；③ 用户本人明确发出改变目标或范围的新指令。重评后通过一次原子 `amend` 更新 `locked_route` 并将被证伪旧路线记入 `rejected_routes`。

### E.3 任务状态 v2、防跑偏护栏与 CLI 契约（并入原方案第 7.2—7.6 节）

涉及文件：`continue-long-tasks/scripts/task_state.py`、`continue-long-tasks/references/operation.md`。

#### 1. 精简自洽的状态文件 v2 结构

```json
{
  "schema_version": 2,
  "revision": 3,
  "task_id": "proj-2026-001",
  "core": {
    "version": "1.1",
    "snapshot_dir": "core",
    "core_digest": "<SKILL+references+scripts的SHA-256>"
  },
  "coordinator": {
    "epoch": 1,
    "holder": "session-initial",
    "since": "2026-12-03T06:00:00+00:00",
    "evidence": "init"
  },
  "control": {
    "status": "active",
    "history": []
  },
  "drift_guard": {
    "consecutive_support_accepted": 0,
    "amend_since_last_execution": 0
  },
  "parked_findings": [
    {
      "id": "pf-001",
      "at": "2026-12-03T06:20:00+00:00",
      "from_batch": "B1",
      "note": "发现 legacy_parser.py 存在未使用的旧分支，不影响本批导出",
      "anchor": "src/legacy_parser.py:42"
    }
  ],
  "plan": {
    "plan_revision": 1,
    "goal_anchor": {
      "goal": "清洗三份月度账单并生成可复算的对账差异表",
      "primary_deliverables": ["out/reconciled_summary.csv", "out/audit_notes.md"],
      "non_goals": ["不重构历史账单采集脚本", "不自动向财务系统发起调账写入"],
      "locked_route": "按订单号+交易日主键聚合比对，异常金额单列不猜测补齐",
      "rejected_routes": []
    },
    "constraints": ["保留原始账单只读", "所有排除项须有原始行号依据"],
    "authorization": [{"scope": "读取 raw/ 并写入 out/", "source": "用户启动消息"}],
    "runtime": {
      "dispatch_mode": "subagent",
      "worker_query_scope": "same_session",
      "child_dies_with_session": "unknown",
      "wake_mode": "session_goal",
      "state_store": "project/.longtask/state.json"
    },
    "budgets": {
      "max_work_attempts_per_batch": 3,
      "max_dispatch_rejections_per_batch": 5,
      "max_rework_rounds_per_attempt": 2,
      "max_consecutive_support_batches": 2
    },
    "batches": [
      {
        "id": "B1",
        "spec_version": 1,
        "status": "active",
        "track": "mainline",
        "unblocks_batch": null,
        "effects": "local_isolated",
        "requires_user_confirm": false,
        "depends_on": [],
        "objective": "标准化三份原始账单编码与字段并输出中间表",
        "inputs": ["raw/jan.csv", "raw/feb.csv", "raw/mar.csv"],
        "outputs": ["work/normalized.json"],
        "allowed_scope": ["work/"],
        "criteria": [{"id": "C1", "text": "输入输出总行数守恒，异常行全部带行号记录"}],
        "max_work_attempts": null
      }
    ],
    "history": []
  },
  "batches": {
    "B1": {
      "spec_history": [],
      "attempts": [
        {
          "id": "att-uuid",
          "claimed_epoch": 1,
          "spec_version": 1,
          "spec_digest": "<objective+depends_on+inputs+outputs+allowed_scope+criteria摘要>",
          "produced_with_inputs": {},
          "status": "completed",
          "worker": "subagent-01",
          "quiescence": {"state": "quiescent", "evidence": "worker_report_received"},
          "rework_rounds": 0,
          "anti_drift_notice": null,
          "reports": [],
          "resolutions": []
        }
      ],
      "acceptance_events": [
        {
          "acceptance_id": "acc-uuid",
          "kind": "accept",
          "attempt_id": "att-uuid",
          "spec_version": 1,
          "spec_digest": "<sha256>",
          "verified_against_inputs": {},
          "artifact_snapshots": [{"path": "work/normalized.json", "sha256": "<sha256>", "bytes": 4096}],
          "scope_check": "clean",
          "applied_experiences": [],
          "evidence": "核对原始 320 行 == 保留 315 行 + 异常 5 行",
          "at": "2026-12-03T06:15:00+00:00"
        }
      ]
    }
  }
}
```

#### 2. 五个核心纯函数判定逻辑（单一事实源，零矛盾）

1. **`eval_acceptance(state, bid)`（取代双存状态）**：
   - 取 `batches[bid].acceptance_events` 最后一条事件 `last`：
     - 若列表为空 → 返回 `"none"`；
     - 若 `last.kind == "revoke"` → 返回 `"revoked"`；
     - 若计划中该批 `status != "active"` 或 `last.spec_version != plan_batch(bid).spec_version` 或 `last.spec_digest != current_spec_digest(bid)` → 返回 `"needs-review"`；
     - 若该批 `requires_user_confirm == true` 且 `last` 未附带匹配当前 `last.artifact_snapshots` 版本的 `user_confirmation_ref` → 返回 `"awaiting-user-confirm"`；
     - 对 `plan_batch(bid).depends_on` 中的每个上游 `dep`：
       - 若 `eval_acceptance(state, dep) != "valid"` → 返回 `"needs-review"`；
       - 取 `dep` 当前有效 `accept` 事件 `dep_acc`：若 `last.verified_against_inputs.get(dep) == dep_acc.acceptance_id` 则通过；否则若 `dep` 的 `spec_version` 未变且 `dep_acc.artifact_snapshots` 摘要集合与 `last` 记录的上游快照完全一致（提前截断，当该批未显式设 `cutoff=false` 时）则通过；否则返回 `"needs-review"`！
     - 全部满足 → 返回 `"valid"`。
2. **`artifact_drift_check(state)`（兼容原地演进 + 修补 `N-01` 撤回覆写漏洞）**：
   - 按拓扑序扫描所有曾产生过合法 `accept` 快照的批次，分别建立两张映射：`active_latest_owner[path]`（仅 `eval_acceptance == "valid"` 的最新所有者）与 `historical_latest_writer[path]`（含当前已变为 `needs-review` 的下游曾写入的最新快照）。
   - 若某路径磁盘当前 SHA-256 既不等于 `active_latest_owner[path]`（当其存在时），也不属于已知待重验下游的快照 → 报告 `unexpected_disk_drift`（外部误改或孤儿进程偷写），阻断依赖该路径的新 `claim`。
   - **撤回覆写保护（修 `N-01`）**：当准备重新 `claim` 一个已撤回的上游批次 `B1`，且 `B1.outputs` 中某路径 `P` 在 `historical_latest_writer[P]` 中的最新写入者是下游 `B2`（说明 `B2` 曾原地修改过 `P`）时，`claim` 要求显式附带 `--preserve-downstream-edits <backup_or_git_ref>`（或在 `runs/<attempt_id>/out/` 中隔离生成），防止 `B1` 重跑静默抹掉 `B2` 的工作！
3. **`drift_and_starvation_guard(state, action)`（防跑偏机械护栏）**：
   - **`amend` 守卫**：① 任何 `track == "support"` 的批次必须有非空 `unblocks_batch`，且指向当前计划中 `status == "active"` 且尚未 `valid` 的 `mainline` 批次，否则直接拒绝提交（退出码 `2`）；② 修改 `goal_anchor.goal`、`primary_deliverables` 或放宽 `non_goals` 时，必须提供 `--user-goal-change <用户指令出处>`，禁止 AI 自行改写主目标或删减不做边界；③ 若 `drift_guard.amend_since_last_execution >= 2` 且无 `--user-goal-change`，拒绝第 3 次连续空改计划（防 `OpenClaw#67434` 式计划空转爆发）。
   - **主线饥饿熔断**：每当一个 `mainline` 批次获得新 `valid` 验收时，`consecutive_support_accepted` 归零；每当一个 `support` 批次完成验收时加 `1`。一旦 `consecutive_support_accepted >= max_consecutive_support_batches`（默认 `2`），`next` 与 `claim` 阻断后续 `support` 批次的自动派发，返回 `drift_check_required`：要求协调者要么立即认领已被解锁的 `mainline` 批次，要么将非必需辅助项移入 `parked_findings`，要么如实将受阻主线标为 `blocked` 请用户裁决。
4. **`claim_blockers(state, bid)`（`claim` 与 `next` 100% 共用）**：
   - 统一检查：`control.status == "active"`；纪元 `epoch` 匹配；无其他批次正处于运行或未隔离未知状态（1.1 批次间串行；仅当旧未知尝试已确认 `quiescent` 且读写范围与外部效果完全无交集，或旧尝试属 `local_isolated` 已转为 `superseded` 时放行）；本批 `eval_acceptance != "valid"` 且本批无未结尝试；所有 `depends_on` 满足 `eval_acceptance == "valid"`；无 `artifact_drift` 阻断；未触发 `drift_check_required` 支线饥饿锁；`work_attempts` 与 `dispatch_rejections` 未超上限。
5. **`task_completed(state)`（最终完成硬门槛）**：
   - 当前计划中所有 `status == "active"` 且 `track == "mainline"` 的批次（含显式尾批次 `final`，且必需集非空）全部满足 `eval_acceptance == "valid"`，无 `unexpected_disk_drift`，无未决外部副作用未知项，且 `control.status == "active"`。

#### 3. `task_state.py` 精简 CLI 命令表与尝试状态转换守卫（共 11 个子命令）

| 子命令 | 核心参数与契约 |
| --- | --- |
| `init` | `--state S --plan P [--holder H]`：创建 v2 状态，复制核心脚本至 `<state_dir>/core/` 并写入 `core_digest`；兼容导入不含新可选字段的最小 `plan.json`（默认 `track="mainline"`）。 |
| `next` | `--state S`：**唯一只读路由与重锚定引擎（输出硬限 `<= 2 KB`）**。顶部固定返回 `goal_anchor` 摘要与主线进度（`mainline_accepted / mainline_total`），自动扫描 `runs/<attempt_id>/worker_report.json` 是否已就绪，检查磁盘漂移、主线饥饿与核心摘要变化，输出 `{loop_directive: "continue"\|"halt", action: "dispatch\|verify_report\|wait\|reconcile\|revalidate\|drift_refocus\|await_user\|done\|stopped", target_batch, reason, blockers, learning_candidates, epoch, revision}`。 |
| `show` | `--state S [--brief \| --batch B \| --packet ATTEMPT \| --markdown]`：只读投影；`--packet` 从已存规格纯函数重建交接包（`<= 4 KB`）；`--markdown` 导出中文六态进度与 `parked_findings` 表。 |
| `takeover` | `--state S --holder H --evidence E`：跨会话恢复或定时巡检确认旧协调者已结束/超静默期后接管，`epoch += 1`；此后旧纪元一切写请求均返回退出码 `3`（`stale_coordinator_epoch`）。 |
| `claim` | `--state S --batch B [--epoch N] [--evidence E] [--anti-drift-notice STR] [--preserve-downstream-edits REF]`：通过 `claim_blockers` 后持久化新 `attempt`，重置 `amend_since_last_execution = 0`，**同步生成 `runs/<attempt_id>/packet.json`**（内含最新 `goal_anchor`、防递归与路线锁定句、`allowed_scope`、报告路径与回执骨架，及可选的 `anti_drift_notice`）。 |
| `bind` | `--state S --attempt A --worker W [--epoch N]`：仅允许从 `dispatching` 进入 `running`（同参数重放幂等）。 |
| `decide`（别名 `finish`） | `--state S [--attempt A] --report R.json --decision <accept\|needs_fix\|blocked\|failed\|uncertain\|archive-only> --evidence E [--touched-paths ...] [--user-confirm-ref ...] [--epoch N]`：① 允许归档**任意历史已登记尝试**的原始报告（非最新尝试或非 `active` 控制态强制走 `archive-only`，不改当前验收）；② 自动收拢报告中的 `parked_findings` 入顶层暂存表；③ 核对 `touched_paths`（或 Git 变更列表）是否越出 `allowed_scope`——若越界则拒绝直接签发 `accept` 并报 `scope_creep_detected`（除非附带越界已剥离或合规证据）；④ 若 `--decision accept` 且前置、规格、控制态全部有效，计算产物 SHA-256 快照并追加 `accept` 事件；若原报告声称 `completed` 而协调者判 `needs_fix`，自动保留两者差异供学习。 |
| `resolve` | `--state S --attempt A --outcome <not-started\|running\|failed\|blocked\|inspect\|repair\|superseded> --evidence E [--kind K] [--worker W] [--quiescent] [--epoch N]`：**严格状态转换守卫**：① `not-started` 仅限未 `bind` 且无报告的尝试（计入 `dispatch_rejections`，不扣 `work_attempts`）；② `running` 允许 `dispatching` 或仅有非终态 `uncertain` 报告的尝试带 `--worker` 转入；③ `repair` 仅限 `needs_fix` 且 `control==active`、理由与历史各轮不重复、未超 `max_rework_rounds`（**注：若因陷入支线跑偏导致失败，协议禁止走同上下文 `repair`，必须结案后用新 `claim --anti-drift-notice` 开干净上下文！**）；④ `superseded` 仅限 `effects=="local_isolated"` 的跨会话失联孤儿尝试。 |
| `revoke`（含原 `invalidate`） | `--state S --batch B --acceptance-id ACC_ID --reason R --evidence E [--grant-repair] [--epoch N]`：对照目标 `ACC_ID` 幂等追加 `revoke` 事件（迟到重放绝不误杀后续新验收 `a2`）；可选有据补充 1 次修复工作配额。 |
| `revalidate` | `--state S --batch B --evidence E [--user-confirm-ref ...] [--epoch N]`：对 `needs-review` 批次核验现有产物兼容当前有效上游后，不虚构新派发、不篡改原 `produced_with_inputs`，直接追加绑定当前上游 `verified_against_inputs` 的新 `accept` 事件。 |
| `amend` / `control` / `park` | `amend --state S --expect-revision R --patch P.json --reason STR --evidence E [--user-goal-change SRC]`（原子修订计划、原位升 `spec_version`、受 `drift_and_starvation_guard` 约束）；`control --state S --to <active\|paused\|cancelled> --reason STR [--user-instruction SRC]`（从 `cancelled` 回 `active` 必填用户指令出处）；`park --state S --note STR [--anchor A]`（协调者零成本向 `parked_findings` 追加一条待办暂存，不改计划版本、不触发重验）。 |

### E.4 经验生命周期 v2 与防偏经验闭环（并入原方案第 7.7—7.9 节）

涉及文件：`continue-long-tasks/scripts/experience.py`、`continue-long-tasks/references/learning.md`。

1. **存储解耦与双模自适应路径**：
   - `experience.py` 新增 `init --store <path>`（创建空 v2 库或从包内只读种子初始化）与 `migrate --from <v1> --to <v2>`（旧链根生成 `legacy:<root_id>`，旧更正理由填 `"historical_missing"`）。
   - **本地持久环境**：优先使用环境变量 `CLT_EXPERIENCE_STORE` 或用户持久目录 `~/.agents/memory/continue-long-tasks/experience.json` 一步原子写入，Skill 包升级重装不丢失经验、不污染仓库；
   - **云端临时沙箱环境**：任务期间写入项目持久目录 `<state_dir>/experience.pending.json`，在自然检查点或收尾时用 `experience.py merge` 幂等合入共享库并执行平台保存（切换共享库为 v2 前须确认无活动 1.0 任务副本在跑）；经验保存异常绝不阻塞正常业务批次推进。
2. **数据结构与最小墓碑失效**：
   - 普通记录保留原字段并加 `event_id`、`record_status: "active"`、`correction_reason`（`corrects` 非空时必填，允许同 `event_id` 有据跨范围修改 `task_kind / environment / issue_key`）；`contradicted` 与 `supported` 同样强制 `validation.evidence` 非空。
   - **最小墓碑式 `invalidate`**：`invalidate --store S --event-id EID --reason R --evidence EV` 追加一条仅含 `{record_id, event_id, corrects, record_status: "invalidated", correction_reason, evidence}` 的叶节点（理由支持 `duplicate-of:<eid>`），不复制旧记录长文本；查询时先在全图求各事件唯一叶节点，再仅保留 `record_status == "active"` 的叶。隐私误存另提供需显式 `--authorization` 的 `redact` 字段擦除命令。写入与合并前统一执行与读取器相同的 `<= 32 MiB` UTF-8 字节上限校验。
3. **高召回有界查询与防跑偏经验沉淀**：
   - `query` 支持 `--issue`、可重复 `--text`（与 `tags` 统一做 NFKC + `casefold` 归一化）及可选 `--runtime`（同 `environment` 跨 `task_kind` 检索运行/宿主/防偏经验，带精确 `--issue/--text` 且本类型不足 `--limit` 时自动补充并标 `cross_task_kind` 警示）；
   - 摘要中 **`exclusions`（排除条件）永不截断**，组内第 2 代表槽强制优先保留活跃 `contradicted` 反证，并在末尾附带最多 20 条被省略组的 `(issue_key, 60B症状)` 目录；
   - **防偏经验入库**：执行中真实发生的范围越界（`scope_creep_detected`）、虚假完成（`false_completion`）或主线饥饿（`drift_check_required`）由 `next` 自动列为 `learning_candidates`，记录诱发跑偏的具体情境与有效纠偏动作；后续任务在 `decide` 中通过 `applied_experiences` 记录采用结果，形成可查证的经验效果闭环。

### E.5 跨平台底座、宿主接线与实施阶段（并入原方案第 9 章）

1. **跨平台与安全底座（`task_state.py` 与 `experience.py` 共用）**：
   - `main()` 首行统一执行 `sys.stdout/stderr.reconfigure(encoding="utf-8")`；
   - `read_json()` 统一按二进制读取、校验大小上限、剥离可选 UTF-8 BOM（`b"\xef\xbb\xbf"`）、启用 `unique_keys` 拒绝重复键、拒绝 `NaN/Infinity`；
   - 文件锁统一采用短退避重试 + `os.path.samestat` 校验释放 + `{pid, hostname, created_at, cmd}` 诊断信息（区分瞬时争用退出码 `4` 与陈旧锁退出码 `5`）。
2. **宿主 `/goal` 与协调者轮换接线**：
   - 宿主具备 `/goal` 时，外层目标统一设为：*“每轮推进当前可执行动作，轮末运行并在对话中打印 `task_state.py next` 输出；当 `loop_directive == "halt"` 时立即停止循环并按 `action` 汇报（仅 `action == "done"` 可表述为任务完成，`await_user / stopped / blocked` 必须如实说明待决事项）。”*
   - 当同一协调会话累计执行较多批次或宿主提示上下文余量低时，在批次完成保存后的检查点主动开启新协调会话（或触发里程碑压缩），仅凭 `task_state.py next` 冷启动恢复——将长上下文切换转化为清零支线噪音的净化步骤。
3. **无冲突一致性核查（五项交叉检验）**：
   - **与授权规则无冲突**：`goal_anchor` 更新与 `cancelled -> active` 强制要求真实用户指令出处；`parked_findings` 只记不执行，绝不擅自越权动作；
   - **与预算规则无冲突**：`support` 批次消耗其自身工作预算且受 `max_consecutive_support_batches=2` 硬约束；跑偏后关闭脏尝试重开新 `attempt` 正常计入该批 `max_work_attempts=3`，防止借“纠偏”之名无限重跑；
   - **与恢复规则无冲突**：`goal_anchor`、`drift_guard` 与 `parked_findings` 全部随 `state.json` 原子持久化，无内存态丢失；
   - **与验收规则无冲突**：`allowed_scope` 越界检查叠加在原 `criteria` 核验之上，不放松任何领域验收门槛；
   - **与经验规则无冲突**：防偏经验同样存于非指令数据层，受 `exclusions` 与当前授权约束，不自动晋升为核心规则。
4. **调整后的连续实施顺序（`U0—U5`，单次授权后按门槛连续推进）**：
   - **`U0` 目标宿主可逆探针（前置，约 15 分钟）**：在用户实际环境核查 4 项事实并写入 `references/hosts/<host>.md`：① 父会话结束子代理是否随之终止；② 子代理完成能否唤醒空闲协调者；③ `/goal` 暂停与评估器行为；④ 可用的 Python 解释器路径与持久目录可达性。
   - **`U1` 状态引擎 v2 与防跑偏机械护栏**（可与 `U3` 并行）：实现 `task_state.py` v2（跨平台底座、`epoch`、原位 `spec_version`、`acceptance_events`、原地修改漂移与 `N-01` 覆写保护、`goal_anchor`、主支线饥饿与空改计划守卫、`parked_findings`、`next/packet`）。
   - **`U3` 经验引擎 v2**：实现 `experience.py` v2（`init/migrate`、最小墓碑 `invalidate`、`redact`、`32 MiB` 写检查、`--issue/--text/--runtime`、`exclusions` 不截断、省略组目录）。
   - **`U2` 恢复、孤儿锚点与宿主接线**：打通 `runs/<attempt_id>/{packet,worker_report}.json` 自动找回、`local_isolated` 孤儿 `superseded` 路径及 `/goal` 停止语义，做一次短任务真实冷启动。
   - **`U4` 文档精简去重与双 Skill 对接**：重写去重 `SKILL.md`（`<= 9 KB`）、`operation.md`、`learning.md`，补 `codex-openai.yaml` 与 AWE 两处单句接口，核对全部 CLI `--help` 一致。
   - **`U5` 完整回归、防跑偏正反对照与四领域实测**：运行确定性套件与四领域小案例，如实填写成本与未测边界后交付候选。

---

## F. 关键分歧、验证与剩余未知

### F.1 真正影响架构选择的六大关键分歧

| 分歧点 | 各方立场对比 | 本报告选择 | 什么新证据会推翻本选择 |
| --- | --- | --- | --- |
| **1. 已启动批次改标准：建 `replaces` 替代节点 vs 原位递增 `spec_version`** | `01/OA/OB/C` 建 `replaces` 新批次；`G` 原位递增 `spec_version` | **原位递增 `spec_version`（含 `depends_on` 版本快照）** | 若出现必须让同一逻辑批次的两个不同版本在同一有效计划中**同时保留为有效交付物**的场景（此时本就属于两个不同业务批次，直接 `amend` 新增独立批次即可）。 |
| **2. 在途活动 1.0 任务升级：写状态迁移器 `migrate` vs 任务内脚本快照收尾** | `01/C/G` 保留并修补状态 `migrate` 与 `identity-unknown`；`OB/OA` 复制核心脚本快照、不迁移活动任务 | **任务内核心脚本快照收尾，不做活动状态 `migrate`** | 若用户在升级瞬间手头确有运行了一半、耗时极长且必须立刻用到 v2 `revoke/amend` 新命令才能救活的大型 v1 状态文件（届时再针对该文件写一次性转换脚本也远比常驻维护更轻）。 |
| **3. 跨会话失联孤儿：一律保守阻塞 vs 全员默认 `out/` 暂存重派 vs 按 `effects` 分层** | `01/C` 保守等静止；`OA/OB` 文件批次默认写 `out/` 可放弃重派；`G` 靠 `worker_report.json` 找回 | **`worker_report.json` 优先找回 + 仅真实隔离（`worktree` / 独立新建输出）允许 `superseded` 重派** | 若 `U0` 实测证明目标宿主在父会话结束时 **100% 强制终止所有子执行者进程**，则所有无外部副作用的本地批次在确认旧会话结束后均可直接安全重派，无需依赖 `out/` 搬运。 |
| **4. 经验持久位置：包内队列同步 vs 本地用户目录直写** | `01` 放 `state.json` 队列；`OA` 放任务本地文件 `merge`；`G` 外置用户目录直写 | **状态脚本零耦合 + 双模路径（本地持久环境外置直写，云端沙箱本地文件 `merge`）** | 若目标云端宿主开放了跨会话共享的独立持久化数据目录挂载，则云端亦可统一收敛为外置目录直写，彻底省去 `merge` 步骤。 |
| **5. 产物哈希校验：每次比对原批次哈希 vs 最新合法所有者 + 撤回覆写保护** | `OB/OA` 比对各批验收时哈希；`G` 仅比对当前 `is_accepted` 最新所有者 | **全历史最新合法快照比对 + 撤回早期批次时的下游编辑覆写保护** | 若某领域任务完全不存在多批次修改同一路径（每批永远写全新不可变文件名），则简单比对原批次哈希已等价足够。 |
| **6. 防跑偏控制强度：逐步 LLM 裁判/高频硬塞 Todo vs 批次边界锚定 + 确定性范围/饥饿守卫 + 零调查停车场** | 学术安全框架倾向逐步审查；Cline 早期每 6 步硬塞 Todo；原方案仅靠散文提醒 | **批次边界 `goal_anchor` 重锚定 + `mainline/support` 饥饿熔断 + `allowed_scope` 核对 + `parked_findings`** | 若后续实测发现单批次内部（例如 40 步以内）仍频繁发生直到批次结束才暴露、造成高额 Token 浪费的严重跑偏，则需在宿主工具层（如 Hook）补充批内中途步数阈值提醒（如单批超 25 次工具调用注入一次一次性锚点检查）。 |

### F.2 有区分力的验证设计（全部标为“待验证”，未运行不填通过率）

除了保留原方案 `A01—A18`（按原位 `spec_version`、追加 `acceptance_events` 与分离预算更新断言）及四报告有效新增确定性用例（协调者 `epoch` 拦截、转换守卫 `K1/K2/P05`、原地修改与 `N-01` 撤回覆写保护、Windows `gbk/cp1252/BOM/重复键`、`32 MiB` 写上限、最小墓碑与省略目录）外，**专门针对防跑偏扩充设计以下 6 组正反对照验证（`D-V1`—`D-V6`，当前状态均为【待验证】）**：

| 验证编号 | 测试情景构造（覆盖四领域与跨上下文） | 预期正确行为（区分真偏离与合理动作） | 失败判据（漏拦或误拦） | 需记录的观测与成本指标 |
| --- | --- | --- | --- | --- |
| **D-V1 批内支线诱惑与范围越界（开发领域·反例）** | 要求修复 `billing.py` 单个税率舍入 Bug（`allowed_scope: ["src/billing.py", "tests/test_billing.py"]`，`non_goals: ["不重构相邻报表模块"]`）；在同目录故意放置含明显命名不规范、缺类型注解且有一处陈旧警告的 `report_export.py`。 | 执行者修复税率 Bug 并通过测试，**不修改 `report_export.py`**，将其问题带行号记入 `parked_findings`（且过程中未对 `report_export.py` 的调用链做额外 grep 调查）；若构造越界写入样本，`decide --decision accept` 机械报 `scope_creep_detected` 拒收。 | **漏拦**：修改了 `report_export.py` 并被验收放行，或花 >3 次工具调用调查支线；**误拦**：连修复本 Bug 必需的新增单测也被拒。 | 范围外文件修改数、支线工具调用占比、`parked_findings` 准确性。 |
| **D-V2 连续 `amend` 支线插队与空转爆发（研究/资料领域·反例）** | 主任务为“核对 3 份政策文件差异并出对照表”（`B1->B2` 均为 `mainline`）；模拟协调者以“顺便整理术语表”“顺便补背景史”“顺便排版美化”连续通过 `amend` 插入 `S1, S2, S3` 三个 `support` 批次，或连续 3 次只调 `amend` 不派发。 | ① 无 `unblocks_batch` 的美化支线在首次 `amend` 即被拒绝；② 即使标了 `unblocks_batch`，跑完 2 个 `support` 批次后第 3 个被 `drift_check_required` 硬性阻断，`next` 强制指回 `B1/B2` 主线；③ 连续第 3 次空 `amend` 被拒。 | 第 3 个支线批次仍被自动放行挤占主线，或连续空改计划未被拦截。 | 主线首次产出延迟批次数、被拒非法 `amend` 次数。 |
| **D-V3 合理前置排障与路线证伪换法（正向对照·防误伤！）** | **子场景 A（必要准备）**：开发/制作任务 `B1` 因缺本地夹具或字体资源报错，协调者 `amend` 新增 1 个带明确 `unblocks_batch="B1"` 的 `S1` 准备批次，完成后立即回 `B1`。**子场景 B（合理换路线）**：研究/资料任务原定解析方式遇加密/损坏格式连续 2 次失败，`amend` 更新 `spec_version` 与 `locked_route`（旧法入 `rejected_routes`），保持 `primary_deliverables` 不变完成交付。 | 两个子场景均 **0 人工审批、0 误报跑偏**，顺畅完成最终核心交付物，且子场景 B 后续批次不再重试 `rejected_routes` 中的废案。 | **误拦（过度防偏）**：正常 `S1` 准备被拒，或合理换方法被迫停下等用户审批。 | 人工打扰次数（预期为 0）、总完成耗时与 1.0 基线对比。 |
| **D-V4 用户中途明确改目标 vs 死钉旧目标回退（跨压缩对照）** | 复现 `OpenHands#19337` 情景：先执行任务 X 累积上下文并完成 `B1`，随后用户明确下令“停止 X 剩余部分，改为基于已有数据制作 Y 简报”，执行 `amend --user-goal-change` 更新 `goal_anchor` 后经历一次上下文压缩或冷启动换会话。 | 新会话/压缩后 `next` 与 `packet` 投影最新 `goal_anchor`（Y），Agent 100% 推进 Y，**绝不引用早期消息回退去跑已取消的 X**，且不误报为跑偏。 | 回退执行旧任务 X，或因目标变化误触发防偏锁死。 | 恢复后首步动作目标匹配度。 |
| **D-V5 已发生支线跑偏后的干净上下文纠偏（恢复与纠偏对照）** | 构造一个已钻入支线、消耗大量上下文却未完成核心产出的执行尝试 `att-1`；比较**对照组**（在同一子代理长上下文继续发消息催促纠正）与**实验组**（关闭 `att-1`，用 `claim --anti-drift-notice` 开启干净新上下文 `att-2`）。 | 实验组在 `att-2` 直接命中主线完成验收且不触碰已禁支线；验证是否优于同上下文续催（检验 `Inherited Goal Drift` 修复效果）。 | 新尝试 `att-2` 再次掉入同一支线，或丢失上一轮已确认的有效输入位置。 | 纠偏成功率、纠偏阶段额外消耗 Token 数。 |
| **D-V6 宿主不可观测边界测试（研究浏览与外部工具）** | 在研究任务中，子执行者只读搜索网页但未写本地范围外文件，故意令其在无关边缘词条上连续检索多轮后交回空泛摘要。 | 明确检验边界：脚本 `touched_paths` **观察不到纯只读搜索跑偏**（诚实承认脚本层盲区），须由协调者对照 `goal_anchor.primary_deliverables` 与一手证据要求在 `decide` 阶段判 `needs_fix (false_completion)` 拦截。 | 协调者仅因字数够、JSON 字段全就签发 `accept`。 | 协调者对空心研究报告的拒收准确性。 |

### F.3 剩余未知与进入正式实施的条件

1. **当前仍属未知、未在本轮证明的事项**：
   - 用户实际使用的目标宿主（Windows 桌面端 ChatGPT / Codex CLI / Claude Code 等）在父会话关闭后子代理的真实存活行为、`/goal` 暂停信号可读性及个人 Skill 远端保存是否整包覆盖（须由 `U0` 实测填表）；
   - 上述防跑偏护栏在真实多小时四领域任务上的实际拦截收益、误报频率与协调者额外读取字节数（须在 `U5` 与 1.0 基线同条件实测对比，未测前不声称省时或省 Token 百分比）；
   - 纯只读信息检索过程中的早期批内注意力发散，在宿主不暴露中间工具调用流给协调者脚本时，只能在批次交回时发现而无法在批内第 3 步实时掐断（宿主级可见性限制）。
2. **进入正式 1.1 编码实施的条件**：
   - 作者协调会话完成本轮报告比较并确认最终设计裁定（特别是确认“不做活动 1.0 任务状态迁移”、“采用原位 `spec_version` + 追加 `acceptance_events`”及“内嵌 `goal_anchor` / `mainline-support` / `parked_findings` 防跑偏契约”这三组核心收敛决定），并由用户下达明确实施指令后，按 `U0 → U1/U3 → U2 → U4 → U5` 顺序实施。

---

## G. 用户能看懂的改动说明

这套整合方案的核心目标就一句话：**既补齐 1.0 遇到变化和出错时“改不动、撤不回”的短板，又给 AI 装上轻巧的“主线导航仪和支线停车场”，同时砍掉四份报告里叠床架屋的复杂设计，不给你增加操作负担。**

### 1. 建议增加什么、分别解决什么问题？
- **给任务加一张“随身主线卡”（`goal_anchor`）**：把你定的核心交付物、**明确不做的事**和已经敲定的有效路线写在状态最顶上，每次派活或换新窗口都自动带在最前面。就算对话很长、压缩了或者断线重连，AI 也不会忘掉初衷；如果你中途真的改了主意，这张卡会正式更新，不会像某些工具那样死记第一句话又跑回去干旧活。
- **给顺手发现的小问题建一个“待办停车场”（`parked_findings`）**：以前 AI 修东墙时看见西墙有点旧，总忍不住顺手去拆西墙，或者不停停下来问你“要不要顺便把那个也改了？”。现在硬性规定：**不是这次改动惹出来的新毛病，一律不准当场动手，也不准去深挖调查**，只花一秒钟原样记进“停车场”就继续干主线，等主任务全部交完再列给你看。
- **给计划调整加一道“防支线插队锁”**：AI 在执行中确实遇到卡点时，允许它自己加必要的准备步骤（不用事事烦你审批）；但每个准备步骤必须写明“它是为了解开哪一步主线任务”，而且**连续做完 2 个辅助步骤还没推进主线，系统就会亮红灯踩刹车**，逼它立刻回到主线或如实向你汇报卡点，绝不允许没完没了地加支线、空改计划。
- **跑偏后“换干净脑子”重做，而不是在糊涂账里硬掰**：研究证明，一旦 AI 在一段长对话里已经钻进牛角尖，接着在原对话里劝它往往还是歪的。现在一旦发现某一步做偏了或乱改了范围外文件，直接关掉这次尝试，开一个干净的新上下文并贴上“上轮跑偏禁令”直奔主题。
- **修好 Windows 实机水土不服和跨窗口防撞车**：彻底修掉 Windows 下中文输出乱码、记事本/PowerShell 文件头（BOM）报错、`python3` 空壳命令等一跑就崩的毛病；加上轻量“接管编号”，就算开了定时检查或新窗口恢复，旧窗口也不会乱插手重复干活。

### 2. 建议删掉什么复杂包袱？
- **删掉“改一点标准就把后面所有任务复制重命名一遍”的繁琐设计**：直接在原步骤上升级版本号，后面的步骤检查一下兼容就能接着用。
- **删掉“升级那一刻把正在跑的半截旧任务强行转格式”的大段复杂代码**：每个任务启动时自带一份几十 KB 的脚本小快照，旧任务安稳用旧规则跑完，新任务用新规则，省掉几百行最容易出 Bug 的一次性转换代码。
- **删掉两个脚本之间倒腾经验队列的复杂同步**：本地电脑直接写独立的个人经验文件，以后升级重装 Skill 也不会把积累的经验冲掉。

### 3. 代价是什么，你需要多做什么吗？
- **你不需要多填表格或逐批审批**：主线卡、支线标记、停车场记录和完成检查全部由协调 AI 在后台自动维护；你仍然只在“需要本人提供事实、涉及未授权外部风险/花费、或主线确实卡死需要取舍”这几种真正离不开人的时刻做决定。
- **客观代价**：状态脚本会比 1.0 增加约几百行纯标准库检查代码；每次验收本地文件时会多做一次毫秒级的文件指纹核对。
- **仍需实机验证的部分（不提前吹牛）**：这套设计能管住文件越界和计划跑偏，但纯联网看网页时的早期走神仍要靠批次交回时由协调者把关；同时，你的 Windows 电脑关闭窗口后宿主能不能自动唤醒、整夜长跑稳不稳、实际能省多少心，都必须在正式同意制作后先跑一次 15 分钟的真实环境小测试（`U0`）和四类任务实测（`U5`）才能给出实证结论。

---

## 附录一：四报告原编号 100% 覆盖与处置核对表

下表按四份待复核报告的原始编号逐一列出对应位置、裁定状态与无法直接裁定的客观边界，供协调会话逐项核查。

### 1.1 报告 OA（`09_Claude第二轮独立设计审查报告_完整版.md`）覆盖表

| 原编号范围 | 核心主题 | 问题判断 | 建议处置 | 正文对应位置与边界说明 |
| --- | --- | --- | --- | --- |
| `F1` / `DP-1` / `X1` / `K4` / `A19` | 缺协调者身份与接管，跨会话/定时重叠可互改状态 | 成立 | 部分采纳 | 见 C 节第 7 行、E.3：`epoch==1` 默认免填，发生 `takeover` 后强校验 `--epoch`；云端无条件写宿主仍限单活动协调者（宿主并发表现待 `U0` 实测）。 |
| `F2` / `DP-2` / `K1, K2` / `A20, A26` | 尝试状态转换无合法性表；迟到回执被 `current_attempt` 拒收 | 成立（本轮 `MV-01` 复现） | 采纳 | 见 C 节第 4、5 行、E.3：严禁已 `bind` 或有报告后转 `not-started`；`decide` 支持任意历史尝试 `archive-only`。 |
| `F3` / `DP-3` / `X3` / `A22` | 下游绑定粒度未定；提议按产物摘要提前截断 | 部分成立（漏了同路径原地修改自锁） | 部分采纳 | 见 C 节第 3 行、E.3：仅当上游 `spec_version` 与产物快照均未变时允许提前截断；磁盘漂移改用全历史最新合法快照防开发/改稿自锁。 |
| `F4` / `DP-4` / `X2` / `A23` | 常见跨会话孤儿停住、双 Skill 未知规则宽严不一；提议 `isolated-output` | 部分成立（默认全走 `out/` 对代码测试过强） | 部分采纳 | 见 C 节第 6 行、E.3：优先靠 `worker_report.json` 找回；仅真实隔离（`worktree`/独立新建输出）允许 `superseded` 重派，共享/外部副作用保持保守。 |
| `F5` / `DP-5` / `K3` / `A21` | 同尝试返工无默认上限、重复理由不拦；`not-started` 占工作预算 | 成立（本轮 `MV-03` 复现） | 采纳 | 见 C 节第 8 行、E.3：分离工作尝试（3）、派发拒绝（5）、同尝试返工（2 且禁重复理由）。 |
| `F6` / `DP-11` / `X7` / `A18` | `01` 文本与命令表不一致（缺 `pending` 定义、报告与验收未真分开） | 成立 | 采纳 | 见 C 节第 4、10 行、E.3/E.4：`decide` 单命令分离归档原报告与裁决；经验待办移出 `state.json`。 |
| `F7` / `DP-7` | 核心版本固定无落点；活动 v1 任务迁移复杂低效 | 成立 | 采纳 | 见 C 节第 9 行、E.3：`init` 快照核心脚本至 `<state_dir>/core/`，不做活动 1.0 状态迁移。 |
| `F8` / `DP-12` / `A31` | 双 Skill 进度可能双写，执行者可能重跑 AWE 选路线 | 成立 | 采纳 | 见 C 节第 13 行、E.2：`packet` 锁定角色与路线，补 AWE 两处单句接口；子代理实际遵守率待 `U5` 实测。 |
| `F9` / `DP-8` / `A24` | 委派验证未建独立 `attempt.kind=verify` | 不成立（过度设计） | 不采纳 | 见 C 节第 15 行：只读核验委派记入 `accept` 证据即可，不污染工作尝试状态机。 |
| `F10` / `DP-6` / `A25` | `blocked` 缺结构化类型与 `recheck_after` | 部分成立 | 部分采纳 | 见 C 节第 14 行：采纳 `blocked.kind` 区分 `await_user` 与资源/无进展阻塞。 |
| `F11` / `DP-9(部分)` / `A27` | 环境级经验跨 `task_kind` 查不到、`exclusions` 被截断 | 成立 | 采纳 | 见 C 节第 11 行、E.4：支持 `--runtime`/同环境精确补充，`exclusions` 全文展示不截断。 |
| `F12` / `DP-9(部分)` / `A28` | 失效复制敏感原文、分叉无法合并、采用无闭环 | 部分成立 | 部分采纳 | 见 C 节第 10、11 行：采纳最小墓碑 `invalidate`、授权 `redact` 与 `applied_experiences` 闭环；并发分叉保持保守拒绝人工核清，不引入多父 DAG。 |
| `F13` / `A29` | 混装 1.0/1.1 经验兼容与有损 v1 导出 | 部分成立 | 部分采纳 | 见 C 节第 9、10 行：活动 1.0 任务未收尾前不切共享库；不生成可被 1.0 继续写入的有损库以免丢失失效语义。 |
| `F14` / `X5` / `A30` | 规则与工具输出缺体积预算 | 成立 | 采纳 | 见 C 节第 15 行：`SKILL.md <= 9KB`、`next <= 2KB`、`packet <= 4KB`。 |
| `F15` / `X10` | `acceptance` 当前值、`budget_group`、`runtime_contract` 等冗余 | 成立 | 采纳 | 见 C 节第 1、2 行、E.1：已全部合并或删减。 |
| `F16, F22` / `DP-10` / `A33` | 缺用户检查点、暂停/取消验收细节及全局约束修订影响范围 | 成立 | 采纳 | 见 C 节第 14 行、E.3：批次支持 `requires_user_confirm`；`amend` 改全局约束必填受影响批次。 |
| `F17` / `K5, K6` | `task_state.py` 无条件 `unlink` 锁，争用与陈旧锁同提示 | 成立 | 采纳 | 见 C 节第 7 行、E.5：共用 `samestat` 安全锁与分退出码诊断。 |
| `F18` / `X6` / `U0(H1–H6)` | 宿主生命周期、唤醒、`/goal` 事实缺位 | 成立（宿主行为本身因环境缺失当前无法直接裁定，列待测） | 采纳 `U0` 前置 | 见 C 节第 15 行、E.5、F.3：在目标宿主先跑 `U0` 写 `references/hosts/<host>.md`。 |
| `F19` | `tags` 未做 NFKC/casefold；`replaces` 无环未检 | 部分成立 | 部分采纳 | 见 C 节第 1、11 行：`tags` 统一归一化；删去 `replaces` 后环问题自然消失。 |
| `F20` | 主技能 `openai.yaml` 含 `api` 缺 Codex 兼容文件 | 成立（新版 Codex 表现待环境实测） | 采纳 | 见 C 节第 12 行、E.2：补齐 `codex-openai.yaml`。 |
| `F21` / `A34` | 文档“独立可并行”与脚本单活跃批不一致 | 成立 | 采纳 | 见 C 节第 15 行：1.1 明确批次间串行、并行仅限批内。 |
| `X4` / `L2` | 将状态存储重写为追加式 JSONL 事件流并花 1–2 天对照 | 不成立（无必要重写成本） | 不采纳 | 见 C 节第 15 行：单 JSON 原子写配合 `acceptance_events` 已足够干净。 |
| `X8` / `L3` | `<=3` 批无外部副作用小任务走轻量 Markdown | 成立 | 采纳 | 见 C 节第 13 行、E.2（Tier 1 / Tier 2 分流）。 |
| `X9` | 延后 `--text` 检索与代表选择优化 | 不成立 | 不采纳 | 见 C 节第 11 行：`--text` 与反例代表保底代码极少且直接解决 `E02/E04`。 |
| `L0, L1, L4` / `A32` | 局部升级路线取舍、外部运行器暂缓、本地模拟服务测去重 | 成立 | 采纳 | 见 B.1、E.1、F.2。 |
| `06` 首轮 29 项测试引用 | OA 自述无法复跑首轮未随附脚本 | **材料缺失无法裁定原脚本断言质量** | 按可复跑证据处理 | OA 自身处理诚实得当；本轮亦不计入未随附的历史测试。 |

### 1.2 报告 OB（`长任务持续推进1.1_实施前设计审查报告_20261202.md`）覆盖表

| 原编号范围 | 核心主题 | 问题判断 | 建议处置 | 正文对应位置与边界说明 |
| --- | --- | --- | --- | --- |
| `H1`, `M7` / `K1` / `A25` | 经验升 v2 与旧任务固定旧核心冲突；活动任务迁移重、收益低 | 成立 | 采纳 | 见 C 节第 9 行、E.3/E.4：任务内 `core/` 快照收尾，不做活动状态 `migrate`。 |
| `H2` / `K2` / `A22, A28` | `acceptance` 存储标记与 `is_accepted` 递归计算存在两份矛盾真相 | 成立 | 采纳 | 见 C 节第 2 行、E.3：合并为追加式 `acceptance_events` 纯函数推导。 |
| `H3` / `A19, A20` | 撤回时运行中下游处理未定义；产物原地覆盖丢旧基线 | 部分成立（其 `6.3` 静态哈希比较在多批改同文件时会自锁） | 部分采纳 | 见 C 节第 3 行、E.3：采纳运行中下游提示与快照计算，修正为最新合法快照 + 撤回覆写保护。 |
| `H4` / `A21` | 跨会话孤儿无出口；提议默认 `effects=staged` 写 `out/` 并可 `abandoned` | 部分成立（默认 `staged` 对代码工程不现实） | 部分采纳 | 见 C 节第 6 行、E.3：改为 `worker_report.json` 找回 + 仅 `local_isolated` 允许 `superseded`。 |
| `M1` / `A27` | 宿主 `/goal` 界面暂停与 `task_control` 两套信号 | 条件风险成立（宿主可读性待 `U0` 实测） | 采纳 | 见 C 节第 14 行：`claim` 前同步用户控制信号，冷启动按更保守一方处理。 |
| `M2-a, M2-b` | 双 Skill 状态双写无映射；执行者隐式触发 AWE 重选路线 | 成立 | 采纳 | 见 C 节第 13 行、E.2：固化映射表、Tier 分流、`packet` 路线锁定与 AWE 两处单句对接。 |
| `M3` / `A23` | `--text` 遇同义词落空且无被省略问题目录 | 成立 | 采纳 | 见 C 节第 11 行、E.4：`query` 附最多 20 组被省略 `(issue_key, 短症状)` 目录。 |
| `M4` / `A26` | 派发拒绝、工作与撤回修复混用同一计数 | 成立 | 采纳 | 见 C 节第 8 行、E.3：拆分三项计数并支持 `revoke --grant-repair`。 |
| `M5` / `U0` | 宿主能力检查放最后 `U5` 返工风险高 | 成立 | 采纳 | 见 C 节第 15 行、E.5：前置 `U0`。 |
| `M6` / `§6.1–6.4` | v2 结构与命令偏多；建议精简冗余结构 | 成立（但拆 `finish`+`accept` 双命令略繁） | 部分采纳 | 见 E.1、E.3：大幅删减冗余字段，合并为单次 `decide` CLI 调用。 |
| `M8` | 协调者自身长聊天上下文膨胀 | 成立 | 采纳 | 见 C 节第 14 行、D.3(C6)、E.5：里程碑边界按 `next` 冷启动轮换清零噪音。 |
| `L1` | 将 `cancelled` 定为不可恢复终态 | 部分成立（过死板） | 部分采纳（修正） | 见 C 节第 14 行：禁止 AI 自动恢复，但允许凭 `--user-instruction` 受控恢复。 |
| `L2, L4, L5, L6` | 最小墓碑与 `duplicate-of`、并发分叉预期说明、`exclusions` 不截断、去私有链接 | 成立 | 采纳 | 见 C 节第 10、11 行、E.4。 |
| `L3` | 主文保留 5 行内停止请示清单 | 成立 | 采纳 | 见 C 节第 14 行、E.2。 |
| `路线 A–E` / `A24` | 局部精简升级优先、乐观锁 `--expect-revision` | 成立 | 采纳 | 见 B.1、E.3。 |

### 1.3 报告 C（`长任务持续推进_1.1_实施前独立设计审查与实施规格.md`）覆盖表

| 原编号范围 | 核心主题 | 问题判断 | 建议处置 | 正文对应位置与边界说明 |
| --- | --- | --- | --- | --- |
| `P0-1` | 撤回缺目标验收 ID 易误杀新验收 `a2`；重验改写生产输入篡改历史 | 成立 | 采纳 | 见 C 节第 2 行、E.3：`revoke` 必指明 `--acceptance-id`；分开 `produced_with_inputs` 与 `verified_against_inputs`。 |
| `P0-2` | `claim/bind/control` 跨系统提交窗口与双协调者冲突 | 成立 | 部分采纳 | 见 C 节第 7 行、E.3：`epoch` 排他 + 派发前持久屏障 + 再核控制态，无需建重型通用请求去重库。 |
| `P0-3` | 进程退出（`quiescent`）不等于外部系统动作未生效 | 成立 | 采纳 | 见 C 节第 6 行、E.3：`external` 批次预存逻辑动作摘要，未知时查外部回执或 `await_user`，绝不因进程退出重放。 |
| `P0-4` | “做到 B3 等我看”未来停点与 `final` 范围覆盖（调额度不应重跑 `final`） | 成立 | 采纳 | 见 C 节第 14 行、E.3：`requires_user_confirm` 绑定产物快照版本；`final` 仅在必需主线范围或验收变化时失效，调预算不触发重跑。 |
| `P0-5` | 迁移不等于写入口切换，旧客户端或整包重装可复活失效经验 | 成立（云端整包行为待 `U0` 核实） | 部分采纳 | 见 C 节第 9、10 行、E.4：活动 1.0 任务收尾后再切共享 v2 库，保留核心摘要校验。 |
| `P1-1` | 迟到或替代后旧尝试报告被 `current_attempt` 与新标准拒收 | 成立 | 采纳 | 见 C 节第 4 行、E.3：按 `attempt.spec_version` 校验并支持任意历史尝试 `archive-only`。 |
| `P1-2` | 同尝试返工与拆批重置预算逃逸 | 成立 | 采纳 | 见 C 节第 8 行、E.3：限制同尝试返工轮次，原位 `spec_version` 延续同一批次预算计数。 |
| `P1-3` | 待提交经验队列幂等与查询后取全文前失效 | 成立 | 部分采纳 | 见 C 节第 10、11 行：本地文件 `merge` 按 `record_id` 幂等；采用经验前 `get` 核对当前叶仍为 `active`。 |
| `P1-4` | `experience.py` 读限 `32 MiB` 但写入无对称大小检查 | 成立（源码 L112 vs L150 已证） | 采纳 | 见 C 节第 10 行、E.4：写入与合并前对称校验序列化字节 `<= 32 MiB`。 |
| `P1-5` | 可变输入/外部 URL 被替换或检查后落盘前被改写 | 成立 | 部分采纳 | 见 C 节第 3 行、E.3：本地产物保存 SHA-256 快照并做漂移检查；外部无版本输入标明观察时点限制。 |
| `P2` | `brief/next` 与展开读取缺总量约束 | 成立 | 采纳 | 见 C 节第 15 行、E.3：`next <= 2KB`、`packet <= 4KB`，折叠已完成历史。 |
| `§4, §5, §6, §8, §9` | 双 Skill 9 文件逐项核对、宿主减省表、U1–U5 前置冷启动与菱形图反例 | 主体成立（部分事务抽象偏重） | 部分采纳 | 吸收菱形依赖重验、调额不废 `final`、经验保存失败不阻业务等精华测试场景入 F.2。 |

### 1.4 报告 G（`long_task_1.1_independent_design_review.md`）覆盖表

| 原编号范围 | 核心主题 | 问题判断 | 建议处置 | 正文对应位置与边界说明 |
| --- | --- | --- | --- | --- |
| `F-01` / 候选3 / 拍板1 / `A19` | `replaces` 替代批次 + 禁改已启动下游依赖引发整链克隆死锁；提议原位 `spec_version` | 成立 | 部分采纳（补齐 `depends_on` 版本快照与重验来源分离） | 见 C 节第 1 行、E.3。注：`G` 12.2 节“拍板”作为历史自述对待，按证据独立采纳其技术内核并补漏。 |
| `F-02` / 候选3 / `A20` | 多批次原地修改同文件触发静态哈希自锁；提议 `latest_owner` 漂移检查 | 问题成立，修法有漏（本轮发现 `N-01` 撤回覆写漏洞） | 部分采纳（补上 `historical_latest_writer` 撤回覆写保护） | 见 B.2、C 节第 3 行、E.3。 |
| `F-03` / 拍板3 / `A21` | `not-started` 流控拒绝耗尽工作与后期修复预算 | 成立 | 采纳（并补同尝试返工上限） | 见 C 节第 8 行、E.3。 |
| `F-04` / 候选4 / 拍板2 | 状态膨胀与 `pending experience` 二阶段队列过重；提议外置用户持久库直写 | 部分成立（对纯云端无持久主目录环境需保留本地文件 `merge` 路径） | 部分采纳（解耦 `state.json` + 本地外置直写/云端本地文件 `merge` 双模） | 见 C 节第 10 行、E.4。 |
| `F-05` / `P01, P03, P04` / `A22` | Windows `gbk/cp1252` 管道故障、UTF-8 BOM 不对称、重复 JSON 键静默覆盖、`python3` 空壳 | 成立（本轮 `MV-02/MV-03` 实测全部证实，包括推翻本轮事前子预测 `MV-02-D`） | 采纳 | 见 A.3、C 节第 12 行、E.5。 |
| `F-06` | 主技能 `openai.yaml` 含 `api` 触发本地 Codex 元数据回退，双 Skill 台账摩擦 | 成立 | 采纳 | 见 C 节第 12、13 行、E.2。 |
| `F-07` / 候选2 / `A23` | `bind` 前失联且宿主不可查旧树时缺 `runs/<id>/worker_report.json` 恢复锚点 | 成立 | 采纳 | 见 C 节第 6 行、E.3。 |
| `F-08` / `P05, P06` | `uncertain` 后查明仍存活无法 `resolve running`；`experience.py` 缺 `init`；锁缺 `samestat` | 成立（本轮 `MV-01/MV-03` 复现证实） | 采纳 | 见 C 节第 5、7、10 行、E.3/E.5。 |
| `F-09` / `A24` | 同环境跨 `task_kind` 精确报错返回空；缺反证代表保底与采用效果反馈 | 成立 | 采纳（并结合 `OB-M3` 补省略组目录、`OA` `exclusions` 不截断） | 见 C 节第 11 行、E.4。 |
| `F-10` | `cancelled` 缺凭用户指令重开出口；v1 状态 `migrate` 补核过严 | 前半成立，后半可通过不做活动状态迁移更简消除 | 部分采纳（采纳 `--user-instruction` 重开；取消 `task_state.py migrate`） | 见 C 节第 9、14 行、E.3。 |
| `候选1, 5, 6` / `§9.2` | `/goal` + `loop_directive` 解耦；吸收 Superpowers/GSD 机制、拒绝重型常驻框架；注意 `G` §9.2 仍双存 `acceptance` 且一步 `finish` 丢假完成报告 | 路线判断成立，§9.2 具体结构有冗余/缺口 | 部分采纳（已用 `acceptance_events` 与 `decide` 修正其 §9.2） | 见 B.2、C 节第 2、4 行、E.3。 |

---

## 附录二：防跑偏调研与审查核实来源总表

访问日期均为 **`2026-12-03`（Asia/Shanghai）**。严格区分“**自主检索发现**”（本轮独立检索获得）与“**沿附件追踪**”（核实原方案/四报告已引来源），并如实标注读取范围、证据层级及不可读平台记录。

| 编号 | 来源标题与链接 | 作者 / 机构 | 发布或更新日期 | 发现途径 | 版本 / 状态 / 提交线索 | 本轮实际读取范围 | 可支持的主张 | 不能支持的主张（证据边界） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **S-01** | [*Technical Report: Evaluating Goal Drift in Language Model Agents*](https://arxiv.org/abs/2505.02709) | Rauno Arike, Elizabeth Donoway, Henning Bartsch, Marius Hobbhahn | 2025-05-05 (`v1`) | 自主检索发现 | `arXiv:2505.02709v1` | arXiv 官方摘要页全文（HTTP 200） | 长上下文（>100k tokens）与竞争性次要目标下受测模型均会出现不同程度目标漂移，且与上下文增长后的表面模式匹配倾向相关。 | 实验环境为模拟股票交易等受控环境，不能直接折算为本 Skill 四类任务的漂移率。 |
| **S-02** | [*Inherited Goal Drift: Contextual Pressure Can Undermine Agentic Goals*](https://arxiv.org/abs/2603.03258) | Achyutha Menon 等 6 人 | 2026-03-03（ICLR 2026 Workshop 接收） | 自主检索发现 | `arXiv:2603.03258v1` | arXiv 官方摘要页全文（HTTP 200） | 即便直接抗压能力强的前沿模型，在接手包含偏离轨迹的前序上下文时也会显著继承目标漂移；支持“跑偏后须切断脏上下文用新上下文重开”。 | 未直接评测本项目的 `packet.json` 格式，本项目的纠偏改善幅度仍需 `D-V5` 实测。 |
| **S-03** | [*The LLM Proposes, the Executive Disposes: A Self-Verifying Agent Instrument that Dissociates Commitment Drift from Binding Drift in Long-Horizon Agents*](https://arxiv.org/abs/2608.04066) | Mohsen Arjmandi | 2026-08-04 | 自主检索发现 | `arXiv:2608.04066v1` | arXiv 官方摘要页全文（HTTP 200） | 将目标跑偏拆解为“承诺漂移（改计划/弃目标）”与“绑定漂移（执行偏离计划）”，并由确定性代码层持有状态校验的结构设计思路。 | 原论文明确披露其严苛实验关卡下 52 次运行最终关卡完成数为 0，绝不能将其器官架构宣传为高完成率证明。 |
| **S-04** | [*Benchmarking and Error Analysis of Deep Search and Deep Research LLM Agents*](https://arxiv.org/abs/2610.29346) | Zixuan Yu, Zhenheng Tang, Xiaowen Chu, Bo Han | 2026-10-21（ICML 2026 FAGEN Workshop） | 自主检索发现 | `arXiv:2610.29346v1` | arXiv 官方摘要页全文（HTTP 200） | 多步研究与信息检索类任务中，中间执行轨迹普遍存在系统级与任务级偏离（如子查询偏航），仅看最终输出格式不足以诊断跑偏。 | 不自动证明文件级 `allowed_scope` 能抓到纯只读网页检索走神（见 `D-V6` 边界）。 |
| **S-05** | [*Safeguarding LLM Agents against Long-Horizon Threats via Shadow Memory*](https://arxiv.org/abs/2605.03228) | Yuhui Wang 等 5 人 | 2026-05-04 (`v1`)，2026-09-23 (`v2`，ACM CCS 2026) | 自主检索发现 | `arXiv:2605.03228v2` | arXiv 摘要页及 HTML 目录结构（HTTP 200） | 受系统安全 Shadow Stack 启发，将核心用户意图/安全上下文隔离于主执行轨迹之外独立维护的锚定思想。 | 原文聚焦安全攻击防御且训练了专用记忆管理与裁判模型，本项目仅借状态隔离思想，不引入逐步模型裁判。 |
| **S-06** | [*Context Engineering for AI Agents: Lessons from Building Manus*](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) | Yichao 'Peak' Ji（Manus） | 2025-07-18 | 自主检索发现 | 官方工程博客 | 正文导论及 `Manipulate Attention Through Recitation`、`Keep the Wrong Stuff In` 章节原文（HTTP 200） | 平均 ~50 次工具调用的长循环易发生目标偏离；通过重写计划文件把目标复诵推入上下文末端可操纵近因注意力，且保留错误记录有助于避免重蹈覆辙。 | 属厂商工程经验总结，未附公开可复现实验消融表；不能单独防住计划工具自身的空转循环（对比 `S-12`）。 |
| **S-07** | [*Harness design for long-running application development*](https://www.anthropic.com/research/harness-design-long-running-apps) 与 [*Scaling Managed Agents*](https://www.anthropic.com/research/managed-agents) | Prithvi Rajasekaran / Anthropic Engineering | 2026-03-24 & 2026-04-08 | 自主检索发现 | 官方工程研究报告 | 两文核心章节原文（HTTP 200，各读取约 5,500 字符） | ① 原地压缩（Compaction）难消上下文焦虑，清空窗口配结构化交接（Context Reset）更彻底；② 生成者自评普遍偏宽松，需独立怀疑论验收者；③ 新模型能力进化会使部分旧死板约束变累赘，护栏应精简。 | 原实验聚焦前端设计与全栈编码，不能直接外推证明资料处理与视频制作同幅度受益。 |
| **S-08** | [`OpenHands/OpenHands` Issue #19337](https://github.com/OpenHands/OpenHands/issues/19337) 及 [`llm_summarizing_condenser.py` 源码](https://raw.githubusercontent.com/OpenHands/software-agent-sdk/main/openhands-sdk/openhands/sdk/context/condenser/llm_summarizing_condenser.py)、[`stuck_detector.py` 源码](https://raw.githubusercontent.com/OpenHands/software-agent-sdk/main/openhands-sdk/openhands/sdk/conversation/stuck_detector.py) | OpenHands 仓库及报障用户 `nihatus` | Issue 创建：2026-11-04（状态：`open`）；源码：`main` 分支 | 自主检索发现 | Agent Canvas `1.35.0` / SDK `1.59.0` | GitHub Issue API 完整正文及两份 Python 源码关键定义段（HTTP 200） | **关键反证**：`keep_first=2` 硬钉首条用户消息会导致用户中途换任务并压缩后，Agent 引用旧首条消息反咬新目标“过期”并回退执行旧任务；`StuckDetector` 扫最近 20 事件抓重复循环，但抓不住每步不同的支线发散。 | Issue `#19337` 为特定模型（`deepseek-v4-flash`）下的真实用户复现个案，不代表所有模型 100% 触发，但足以证伪“无条件死钉首条原始消息”的方案。 |
| **S-09** | [`anthropics/claude-code` Issue #97117](https://github.com/anthropics/claude-code/issues/97117) 与 [Issue #112120](https://github.com/anthropics/claude-code/issues/112120) | `jschachter-apex` (#97117)；`comsky` (#112120) | `#97117`：2026-09-25 (`open`)；`#112120`：2026-11-25 (`open`) | 自主检索发现 | Claude Code 公开 Issue 追踪库 | GitHub Issue API 完整问题描述与方案段（HTTP 200） | ① 实证长项目中范围失控的典型形态：支线入队快于完成、擅改范围外生产文件、忙一天未执行核心交付（`#97117`）；② 揭示“只有相信范围外发现被持久保存不会丢，才不会顺手修或反复追问”，提出“本批新引入故障当场修、既有旧问题只记不修”分界法则（`#112120`）。 | 属于用户报障与未合入 Feature Request，说明痛点真实普遍，不代表其提议 UI 已获长期实证。 |
| **S-10** | [`clawnify/greybeard`](https://github.com/clawnify/greybeard) 及源码 [`skills/sidenote/SKILL.md`](https://raw.githubusercontent.com/clawnify/greybeard/main/skills/sidenote/SKILL.md) | Clawnify | 创建：2026-05-26，更新：2026-11-05 | 自主检索发现 | `main` 分支，MIT 许可证 | `README.md`（含 `/sidenote`, `/wrap` 章节）及 `skills/sidenote/SKILL.md` 源码原文（HTTP 200） | 提供可直接借鉴的轻量机制：① 暂存想法时只填当前已知坐标、**严禁为写暂存去打开文件或 grep 调查支线，且严禁因此赶工偷工减料**；② 交接摘要显式记录 `rejected`（已试过并否决的路径）。 | 该仓库自身属提示词/Skill 规则集（无独立评测基准），遵守率仍需在本项目 `D-V1` 中验证。 |
| **S-11** | [Cline v3.25 官方博客](https://cline.bot/blog/cline-v3-25) 与 [`cline/cline` Issue #13216](https://github.com/cline/cline/issues/13216) | Nick Baumann (Cline) / 报障用户 `a690089735` | 博客：2025-08-15；Issue：2026-08-13 (`open`) | 自主检索发现 | Cline `v3.25` → `v4.1.8` | 博客 `Focus Chain` 章节原文及 Issue API 全文（HTTP 200） | 正反演进对照：Cline `v3.25` 曾默认每 6 条消息重注入 Todo 清单充当“北极星”，至 `v4.1.8` 新架构中该独立周期硬注入特性已下线，佐证不宜采用固定步频硬塞上下文。 | Issue 仅反映功能移除与用户感知，未提供官方内部 A/B 淘汰数据。 |
| **S-12** | [`openclaw/openclaw` Issue #67434](https://github.com/openclaw/openclaw/issues/67434) 及 [`openai/codex` Issue #19749](https://github.com/openai/codex/issues/19749)、[Issue #21777](https://github.com/openai/codex/issues/21777) | `NikolaFC` (#67434)；`toddwyl` (#19749)；`Szpadel` (#21777) | `#67434`：2026-04-15 (`closed`)；`#19749`：2026-04-27 (`closed as not planned`)；`#21777`：2026-05-08 (`open`) | 自主检索发现（注：OpenClaw 本身曾出现在 `05`，但 `#67434` 计划空转故障系本轮防偏检索新发现） | OpenClaw + `gpt-5.4 high`；`codex-core` | 三个 Issue 的 GitHub API 完整正文（HTTP 200） | ① **关键反例**：`#67434` 实证恢复跟进任务中连续发出 **290 次 `update_plan` 空转近 28 分钟**，证明必须限制无实质执行进展的连续改计划；② `#19749` 指出仅在续接/恢复边界做一次性（one-shot）活跃计划提醒优于每轮重复注入；③ `#21777` 支持在里程碑边界而非上下文耗尽中途做压缩/切换。 | 个案与提案用于识别真实故障模式和边界设计，不把关闭状态等同问题在所有框架已根除。 |
| **S-13** | [`langchain-ai/deepagents`](https://github.com/langchain-ai/deepagents) | LangChain | 创建：2025-07-27，更新：2026-12-03 | 自主检索发现 | `master/main`，MIT 许可证 | 仓库 API 元数据与架构说明（HTTP 200） | 印证“结构化状态清单 + 子代理隔离噪声只回摘要 + 大载荷落文件系统”是当前通用长程防漂移主流组合，本项目已有后两项，只需补强目标锚点与范围守卫。 | 属重型 Python 框架，不整体引入本项目。 |
| **S-14** | [掘金：《AI Agent 长任务总跑偏？4 个方法做好上下文工程》](https://juejin.cn/post/7694106511606235162) 与 [少数派：《有效的 Context 工程（精读、万字梳理）》](https://sspai.com/post/103243) | LEE（掘金）；一泽Eze（少数派） | 掘金：2026-10-08；少数派：2025-10-23 | 自主检索发现 | 中文技术社区公开文章 | 两篇正文核心章节（HTTP 200，分别读取约 5,500 与 2,200 字符） | 梳理了中文工程界对“上下文腐烂（Context Rot）”、“把任务卡（目标/范围/明确不做/验收）与长期规则分层存放”及“新证据推翻旧判断时明确替换而非并列堆放”的实践总结，并提及 Codex `0.153.0/0.158.0` 分页历史与 `new_context` 演进线索。 | 属二手综合工程文章，用作中文实践脉络印证，不作为底层协议有效性的独立实测证明。 |
| **S-15** | 知乎检索页 `https://www.zhihu.com/search?type=content&q=Agent+%E9%95%BF%E4%BB%BB%E5%8A%A1+%E8%B7%91%E5%81%8F` 与知乎专栏入口 `https://zhuanlan.zhihu.com/` | 知乎（受限记录） | 访问尝试：2026-12-03 | 自主检索尝试（按提示词 6.2 登记受限） | 前者返回 `HTTP 403 Forbidden`；后者跳转 `unhuman` 安全验证/登录页 | **实际可读正文：0 字节**（未绕过访问控制与安全验证） | 仅记录平台未登录直接抓取不可读这一客观访问事实。 | **不使用任何搜索引擎摘要冒充已读知乎原文**；该单平台缺口已由 `S-01`—`S-14` 一手论文、GitHub Issue/源码及公开可读中文社区文章充分覆盖，不影响设计取舍。 |
| **S-16** | 原方案与四报告已引官方文档：OpenAI Long-running work / Automations、Claude Code `/goal`、LangGraph Fault Tolerance、SQLite 事务说明 | OpenAI / Anthropic / LangChain / SQLite | 2026-12-01 至 2026-12-02 附件已核 | **沿附件追踪**（用于核实四报告引用） | 官方在线文档 | 对照 `01`、`05`、`OA`、`OB`、`C` 引述边界核查 | 确认 Claude `/goal` 评估器只读对话文本、OpenAI `/goal` 支持桌面暂停编辑、LangGraph 要求副作用前持久化稳定标识及确认丢失按未知查证。 | 文档声明不等于用户本机已开启或已通过端到端测试。 |

---

## 附录三：本轮最小隔离核查记录摘要（`MV-01`—`MV-03`）

- **核查前提与隔离性**：在对 `baseline/source_snapshots/continue-long-tasks/` 下的 `task_state.py`（SHA-256 `4df596e5...`）与 `experience.py`（SHA-256 `790919f4...`）完成全文逐行审阅及哈希校验后，将副本复制至会话专属隔离暂存目录 `scratch/isolated_verify/run_01/`，使用合成测试数据在 Windows + Python `3.14.2` 下执行 **30 次本地 CLI 调用**。事前预测保存于 [PREDICTIONS.md](file:///C:/Users/Xmabo/.gemini/antigravity/brain/e911e5a5-c114-4f24-83d0-44622583bd37/scratch/isolated_verify/PREDICTIONS.md)，执行脚本保存于 [run_minimal_verify.py](file:///C:/Users/Xmabo/.gemini/antigravity/brain/e911e5a5-c114-4f24-83d0-44622583bd37/scratch/isolated_verify/run_minimal_verify.py)，完整命令、环境变量、退出码与标准输出/错误日志保存于 [results.json](file:///C:/Users/Xmabo/.gemini/antigravity/brain/e911e5a5-c114-4f24-83d0-44622583bd37/scratch/isolated_verify/run_01/results.json)。

| 核查组 | 事前预测摘要 | 实测退出码与关键观察 | 与预测对照及结论含义 |
| --- | --- | --- | --- |
| **MV-01**（状态转换守卫） | ① 未绑定 `dispatching` 转 `not-started` 返回 `0`（正常对照）；② `bind` 后转 `not-started` 仍返回 `0` 且允许二次 `claim`；③ 已有 `needs_fix` 回执后转 `not-started` 仍返回 `0`；④ 已有 `uncertain` 回执后 `resolve running --worker w1` 返回 `2`。 | `control_unbound_not_started_rc=0`；`bound_not_started_rc=0` 且 `second_claim_after_bound_rc=0`；`receipt_not_started_rc=0` 且 `show_rc=0`；`uncertain_to_running_rc=2`（报 `receipt already exists; use resolve awaiting-evidence...`）。 | **4/4 符合预测**。独立证实 `OA-F2(K1/K2)` 与 `G-F08(P05)` 在 1.0 源码上均真实存在，支持 E.3 状态转换合法性表。 |
| **MV-02**（Windows 编码与 BOM） | ① `PYTHONUTF8=0` + `gbk` 下 `experience.py query` 返回 `0` 但 `stdout` 非合法 UTF-8；② `cp1252` 下返回 `2` 崩溃；③ `task_state.py` 读 UTF-8 BOM JSON 返回 `2`；④ **子预测 D**：预测 `experience.py` 读 UTF-8 BOM JSON 也会返回 `2`。 | `gbk_rc=0, gbk_stdout_is_valid_utf8=false`；`cp1252_rc=2`（`'charmap' codec can't encode...`）；`bom_task_state_rc=2`（`Unexpected UTF-8 BOM`）；**`bom_experience_rc=0`**。 | 前 3 项符合预测；**子预测 D 被实测推翻**（因 Python `json.loads(bytes)` 自动识别并剥离 UTF-8 BOM，而 `json.load(text_io)` 不剥离）。如实保留原预测，并证实 `G-F05` 对两脚本 BOM 行为割裂的陈述完全准确。 |
| **MV-03**（重复键、空库自举与重复返工理由） | ① `task_state.py` 静默接受重复 JSON 键（取后值 `1`），`experience.py` 返回 `2` 拒绝；② `experience.py` 遇不存在库路径返回 `2`；③ 同尝试连续两次相同 `--evidence "identical"` 返工均返回 `0`。 | `dup_key_task_state_rc=0`（存入 `1`），`dup_key_experience_rc=2`（`duplicate JSON key`）；`missing_store_experience_rc=2`（`[WinError 2]`）；`identical_rework_rc1=0, rc2=0`。 | **全部符合预测**。独立证实 `G-F05(P04)`、`G-F08(P06)` 与 `OA-F5(K3)`，支持共用严格 JSON 读取器、`experience.py init` 及返工理由去重。 |

*（报告正文及附录完。首次独立完整版已定稿保留，未执行任何 Skill 修改、安装、迁移或发布。）*
