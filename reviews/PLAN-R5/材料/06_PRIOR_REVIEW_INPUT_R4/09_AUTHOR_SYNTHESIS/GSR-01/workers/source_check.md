# G-SOURCES-01｜Gemini 新增来源定向核查

任务：`GSR-20261203-01`；批次：`G-SOURCES`；尝试：`G-SOURCES-01`；执行者：`/root/gemini_source_check`。日期：2026-12-03。仅做资料核查与设计取舍建议，未运行报告脚本、未改唯一状态、未写远端、未发送外部消息。

## 结论

新增材料提供了有用的故障个案、论文分类和工程候选，**没有足够证据支持“跑偏后一律禁止原上下文修复”“连续两批支线零误伤”“批次边界提醒已足够”“近乎零成本覆盖主要风险”这些强保证**。建议保留可版本化的当前目标、可追溯的支线暂存、可观察范围检查和无进展重核；把重置方式、提醒频次及阈值保留为有条件、待验证的设计选择。

最需修改的是 C6 与 E.3 的强制新上下文规则：所引 Inherited Goal Drift 研究确实发现继承前序偏离的风险，但也记录部分模型在保留前序轨迹的条件下恢复，未比较“有界原地纠偏”与“清空后重派”。Anthropic 官方材料同时说明某些旧模型需要 resets，而换模型后这一机制可能成为负担。不能从“风险存在”推出“唯一可行修复方式”。

C7 的理由也应校正：Cline #13216 的维护回复确实确认弃用 Focus Chain，但给出的原因是新 harness 下基准测试未见额外收益；这条 issue 没有证明因小模型复读循环而淘汰。两条 Codex issue 是改进提案，不能升级成效果比较或官方保证。

## 实际读取与取证范围

- 已读新报告 D 全节、附录二全部 S-01—S-16 来源表、E 中与防偏有关的角色、目标锚点、范围、计数守卫、恢复、经验及接线条款，并读 D-V1—D-V6 验证设计。
- 解析当前 R3 来源目录的来源对象与 URL；重点读 `ROOT-R03` 与 `GH-O1` 完整记录。Anthropic harness 和 OpenHands StuckDetector 已在 R3，未把它们算作本轮新发现。
- 围绕下表 **10 项会影响取舍的主张**检查来源。实际接触 19 个不同的一手来源对象；其中若干仅查元数据、摘要、指定章节或源码定义，并非 19 篇全文审计。不同 URL 版本、同一论文作者仓库、同一 issue 的网页/API 不算独立验证。
- arXiv 2608.04066、2610.29346 的直接 abs/html/pdf 访问未取得正文；system1 精确标题检索取得 arXiv 主站的题名、作者、日期、摘要索引。前者另读作者仓库结果段；后者 OpenReview PDF 直接访问遇验证页，未绕过，也没有把检索摘要说成正文精读。
- Claude Code #112120 与 greybeard 原文件网页读取失败，改用已连接 GitHub 的只读 `fetch_issue/fetch_file` 成功。该连接器没有返回 web citation ID，另存小型取证记录；不能伪造 ref。
- 无实验复跑、原始轨迹复算、模型调用成本测量、维护者私有基准复核或本项目防偏效果验证。

## 逐项 claim → 原来源 → 实际范围 → 裁定

| 核查项与报告 claim | 原 URL / 来源 | 工具引用 ID | 实际原文范围 | 裁定与对取舍的影响 |
| --- | --- | --- | --- | --- |
| **Q1｜S-01—S-05 五篇论文是否存在、基础数字是否对得上** | https://arxiv.org/abs/2505.02709 ；https://arxiv.org/abs/2603.03258 ；https://arxiv.org/abs/2608.04066 ；https://arxiv.org/abs/2610.29346 ；https://arxiv.org/abs/2605.03228 | `turn959593921view3`、`turn177312007view0`、`turn693310337academia4`、`turn693310337academia5`、`turn177312007view3` | 前两篇与 ShadowMem 的 arXiv 元数据/摘要；中间两篇为 arXiv 主站检索索引，直接正文未取得 | **存在与元数据基本成立**。S-01 的 >100k tokens 同时伴随最强受测 scaffolded Sonnet 近乎完美遵循，不能只保留“所有模型会漂移”而暗示所有模型长了就明显失败。S-04 的论文存在可核，Query Drift / Rabbit Hole 细分措辞、ICML Workshop 标注及“必须设置锚点”未在直接正文中核实。 |
| **Q2｜S-02 + S-07：继承型漂移证明跑偏后绝对不能原地 repair，必须 reset** | https://arxiv.org/html/2603.03258v1 ；https://www.anthropic.com/research/harness-design-long-running-apps ；https://www.anthropic.com/research/managed-agents | `turn681412364view3`、`turn959593921view9`、`turn681412364view4`、`turn959593921view4`、`turn681412364view0`、`turn693310337view1` | 论文 §3、§4.1、§4.3、§5.1—5.2，HTML L86—183；全文词查 reset 无命中。harness L50—58、184—199；managed-agents L44—46 | **风险成立；强制唯一修复不支持**。论文干预是前序轨迹 conditioning、提示强度与目标切换；§4.3 明确有保留历史后的恢复，跨环境效果有差异。官方说明 reset 有编排、token、时延成本；后续模型可能不再需要。可采用“重复偏离、原地纠偏无效或上下文不足时，按证据选择重开”，不能宣称已由论文证明“一律”。 |
| **Q3｜S-08：OpenHands 钉住开场消息导致新任务被旧目标压过** | https://github.com/OpenHands/OpenHands/issues/19337 ；https://raw.githubusercontent.com/OpenHands/software-agent-sdk/main/openhands-sdk/openhands/sdk/context/condenser/llm_summarizing_condenser.py | `turn836059088view0`；源码网页 `turn771678482view2`；连接器 receipt `GH-CONNECTOR-02` | Issue 正文 L144—192；源码前 105 行（定义与注释），blob `08b586ec9c78915130aee51675992a61dd1c36df` | **个案与代码机制成立，因果/普遍率须限定**。用户报告 Canvas 1.35.0 / SDK 1.59.0、deepseek-v4-flash、>10,000 events，摘要已含新目标但仍引用旧消息；代码确有 `keep_first=2`。未做控制复现，不能证明所有模型或所有保留首条实现必触发。足以支持显式标明当前有效目标和已废弃目标，不能自动证明本项目字段能消除回退。 |
| **Q4｜S-09：Claude Code #97117 范围扩张、一天未执行三套测试** | https://github.com/anthropics/claude-code/issues/97117 | `turn836059088view2` | Issue 问题描述 L136—161；未核全部评论或原始 session logs | **按用户自报成立**。5 项有界修改、3 branches、2 worktrees、8+ subagents、误改 production workflow、未重跑 3 suites 均在正文。它是一段特定模型/项目的报障，不能证明痛点“普遍”、多代理本身导致漂移、或“两批 support”阈值有效。可以用作待测负例。 |
| **Q5｜S-09/S-10：持久暂存及零调查契约，证明 Agent 只有相信发现不丢才肯停手** | https://github.com/anthropics/claude-code/issues/112120 ；https://raw.githubusercontent.com/clawnify/greybeard/main/skills/sidenote/SKILL.md | 无 web ref；只读连接器 `GH-CONNECTOR-01` 与 `GH-CONNECTOR-03`；失败 refs `turn394083769view3`、`turn959593921view0`、`turn771678482view1` | #112120 完整 issue body，重点 Problem Statement、Proposed Solution、Alternative Solutions；sidenote 文件全文，blob `deba093262dd61fb356e55d0fb7e43e5535ce3a4` | **机制来源成立；心理根因不支持**。comsky 描述的是用户担心线索丢失而不断答应扩围，不是实证识别模型心理。greybeard 原用途是用户明确标记的 sidenote/暂存输入；禁止为补笔记继续调查确有原文，但把它推广到所有执行中新发现属于本项目设计。暂存不能替代对阻塞主交付的既有问题、真实新指令及必要取证的分辨。未重核 /wrap 或 MIT 许可证。 |
| **Q6｜S-11：Cline 每 6 条消息提醒后来因小模型复读/状态错乱被淘汰** | https://cline.bot/blog/cline-v3-25 ；https://github.com/cline/cline/issues/13216 | `turn959593921view6`、`turn836059088view1` | 官方博客 Focus Chain 段 L116—130；Issue 正文与评论 L143—211 | **6 条默认频次、后来弃用成立；所述淘汰因果不支持**。2026-08-14 Linear bot 转述 renee：新 harness 的 benchmarking 未见额外收益。该页没有“小模型复读循环”证据，也没有公开 A/B 细节。可支持避免默认堆加机制，不能推出本项目批次边界投影已足够。 |
| **Q7｜S-12：OpenClaw 290 次连续 update_plan、27m56s，因此两次 amend 后必须硬停** | https://github.com/openclaw/openclaw/issues/67434 | `turn836059088view3` | Issue 正文 L135—190，补充环境 L205—213 | **数字和故障形态成立；阈值推导不支持**。用户自报总 554、最长连续 290、27m56s，随后 read；同文明确最终恢复并完成，不能描述为永不结束的死循环。它支持检测无实质进展的连改计划，未比较 2、3 或其他阈值，也未证明自有 amend 与宿主 update_plan 完全同构。 |
| **Q8｜S-12：Codex one-shot 边界提醒与里程碑压缩已证明优于其他做法** | https://github.com/openai/codex/issues/19749 ；https://github.com/openai/codex/issues/21777 | `turn959593921view8`、`turn146896576view3`、`turn146896576view2` | #19749 提案/参考实现/关闭理由 L143—237；#21777 原始问题和 propositions L143—179 | **提案内容成立；效果优越性不支持**。#19749 是在 plan 更新、新用户轮、resume 后消费一次的提议；关闭理由是票数不足，非效果否定。#21777 用的是“可浪费”“预期”“建议”，主张可配置边界压缩并在暂停/完成时别自动压缩。没有对照证明，也不是每里程碑强制新协调者的官方要求。 |
| **Q9｜S-06：Manus todo 复诵及保留错误能保证低成本防漂移** | https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus | `turn959593921view5` | Recitation 与 Keep the Wrong Stuff In，L75—100；元数据 L11—16 | **厂商经验叙述成立；保证不支持**。约 50 次工具调用、将 todo 推到末端及保留错误/观察都有原文。未给可复现实验消融，不能推定本项目提醒频次、覆盖率或成本。其保留失败证据建议也提示：即使换上下文，仍应交接失败动作及有效观察，不能把全部负例当噪声丢弃。 |
| **Q10｜S-03/S-04/S-05 能否推出确定性守卫的效果和逐步裁判的成本结论** | https://arxiv.org/abs/2608.04066 ；https://github.com/arjmandi/ARG/blob/main/docs_arg_worksample.md ；https://arxiv.org/abs/2610.29346 ；https://arxiv.org/html/2605.03228v2 | `turn693310337academia4`、`turn531119724view0`、`turn693310337academia5`、`turn531119724view1` | ARG 作者工作样本 §5 L217—226；Deep Search 仅主站摘要索引；ShadowMem §6.2.3 L469—472 及邻近设计/限制相关段 | **分类、0/52 与隔离思想可作候选；确定收益/倍增成本不支持**。ARG 的 52 runs 零完成、每格 3 seeds 与结构性 binding 吸收确由作者披露，未复跑，不能作为任务效率证据。Deep Search 摘要支持过程级错误诊断，不证明必须用本报告锚点。ShadowMem 是安全攻击防御，正文采用本地小模型，并报告额外 token 成本；不能拿它证明裁判成本和时延必然成倍，更不能推导取消裁判后“近乎零成本覆盖主要风险”。 |

## 建议给根协调者的处置

1. **保留目标版本与当前性，删效果保证。** OpenHands 个案能支撑恢复时显式区分当前目标、作废目标、用户改变目的与 AI 自行改目的。设计本身能提供可核对的数据，不等于已经证明 Agent 总会正确遵循。
2. **C6 / E.3 改为有条件恢复选择。** 先保留必要取证、结果保护和停写隔离；根据偏离持续性、上下文余量与先前纠偏结果选择有界原地修复或重派。重派须携带有效输入、已否决路径、失败观察，避免只是把错误结论换个窗口继续传。
3. **C7 可继续不默认固定步频注入，理由改准确。** 本项目缺少宿主消息插入接口、重复提醒的收益未知、新 harness 可能无需额外机制；不再写 Cline 因“复读副作用”已证实淘汰，不以 issue 提案证明一次提醒足够。
4. **“2 次”标成工程默认/待验证参数，允许基于进展证据重核。** 目前没有外部研究或 case 给出 2 的阈值，也不支持零误伤承诺。D-V3 只测试一个 support，尚不能检验三项都必要的前置工作会否被误拦；D-V5 明写尚待对照，更不能在 E 中提前把 reset 优越性当已定事实。
5. **暂存规则增加用途边界。** “不为完善旁支笔记新增调查”可保留；不能将本来阻塞主交付、影响权限、证据真假或原路线可行性的发现，未经判断便全部停放。#112120 与 sidenote 只是规则候选，未证明普适性或遵守率。
6. **逐步裁判暂缓理由使用本项目事实。** 维护复杂度、模型与部署条件、调用预算尚未验证即可支持暂缓；删除“成本/时延成倍”未经测量断言，也不承诺脚本守卫覆盖同等风险。
7. **证据数量不作强度替代。** 多个同源 URL、厂商作者自报与用户 feature request，均不能合并称为独立效果验证；未取得正文的 S-04 不承担关键取舍。

## 根协调者最值得亲自 open 的原 URL

下面五项已足以核对主要取舍，不必重读全部新增链接：

- https://arxiv.org/html/2603.03258v1 ：查 §4.3 与 §5.2；refs `turn681412364view3`、`turn959593921view9`。
- https://www.anthropic.com/research/managed-agents ：查 L44—46；ref `turn693310337view1`。
- https://github.com/cline/cline/issues/13216 ：查 2026-08-14 renee 转述与作者回复；ref `turn836059088view1`。
- https://github.com/openclaw/openclaw/issues/67434 ：查数字与“最终继续完成”同段；ref `turn836059088view3`。
- https://arxiv.org/html/2605.03228v2 ：查 §6.2.3；ref `turn531119724view1`。

补充：#112120 需根协调者自行调用 GitHub `fetch_issue(repository_full_name="anthropics/claude-code", issue_number=112120)`；web open 在本轮失败。其他重点 URL 和精确读取范围见上表。

## 未核查与复用项

- 未重新在线核查 `stuck_detector.py`；复用 R3 `GH-O1`（已钉 commit `fb75ae907585c1634a85fd5168a795dd48eb4d65`）关于重复模式不等于目标核验的证据边界。新报告“539 行”未在本轮重新计数。
- 未核 greybeard /wrap、仓库许可证与创建/更新日期；未核 deepagents 的“主流组合”概括；未读掘金、少数派或知乎全文。
- 未重核 S-16 的 OpenAI/Claude /goal、Automations、LangGraph、SQLite；它们不是本次防偏取舍变化的必要新证据。
- 未读取 Deep Search 论文全文或确认 Query Drift / Rabbit Hole 原词，未确认该文 ICML 2026 Workshop 身份。不得将本轮摘要索引核查写成全文阅读。
- 未复算任何论文数据、报障 logs、Cline 内部 benchmarking 或本项目 D-V1—D-V6；本轮没有机制效果通过率。
