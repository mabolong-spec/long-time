# 输入地图与原件身份

日期：2026-12-03；提示词EXT-DRIFT-GH-02。

本仓库包含4份待复核报告、原九文档、17独立源码快照和1份历史用户要求摘录。新增入口只说明任务、版本、身份与读取方式，不提供作者本轮答案。

## 四报告

| 代号 | 来源 | 仓库内路径 | 字节数 | SHA-256 |
| --- | --- | --- | ---:| --- |
| OA | Claude Opus 5.5 max | original_reports/09_Claude第二轮独立设计审查报告_完整版.md | 110112 | 3d49576625813f6d74d22761378b1cb39620e54905a6d9d745172bd459a21d41 |
| OB | Claude Opus 5.5 medium | original_reports/长任务持续推进1.1_实施前设计审查报告_20261202.md | 42504 | 621773e8c57dac70b54fbba745e754b0616e9273e638875fef39448e3af78b93 |
| C | Codex | original_reports/长任务持续推进_1.1_实施前独立设计审查与实施规格.md | 71317 | 0653a2cbdd52318de40f990e1540daf5ee9966d94d34f0750305a66f7bf1b1ea |
| G | Gemini | original_reports/long_task_1.1_independent_design_review.md | 97420 | f259bd2a3d22374398fad544c60ebd5985b744e5ce8f04d2b2a5a5b4274d46a2 |

## 原九文档

| 仓库内路径 | 字节数 | SHA-256 |
| --- | ---:| --- |
| 00_README_材料说明与校验清单.md | 2733 | 0438c3a6156e19ebf86dd8170ea512c153667374964754879108093f4530bbb0 |
| 01_统一升级方案_核心审查对象.md | 52404 | a135e437c04fa5e2629edcf7dfd2327ddfcf214a297a1fe98b554bde962d9253 |
| 02_统一方案复核证据_可复跑.md | 192440 | 0d8e43e1febfa7e260c9863a459e342e10e9e3e4e12dff63c8583b07e8f04fcb |
| 03_原始需求与1.0源码审查材料.md | 81415 | a1e052eb67bf58265e954f54752b129f07d6e115f2f5e88a078f8d0cf242c6dc |
| 04_两套Skill完整17文件源码快照.md | 154802 | 52d26e7172d28fc1c34fccf56698afca5a3e78c67f2e87d6ea34bc91fd16069a |
| 05_同类方案调研报告.md | 37542 | 75205d8fd3958ccc3b9bc5a81c817771367b911580e1eb6dae3a92da343a33b2 |
| 06_Claude第一轮审查报告_历史参考.md | 40248 | 32f4df0a553688effb976b1c7a2a1809e57f666fe80d5985334e42e2480d6079 |
| 07_GPT第一轮审查报告_历史参考.md | 42435 | 95c12ae0cc986d93a7a45660f0cd533d968aa21c45affe3379b6020ab84df308 |
| 08_GPT第一轮核查证据_历史参考.md | 72044 | 3cde32ce75fb0298a4856ec26f7c3f328d963d7a1aef1218ad76655c6c8b3fa0 |

## 两项Skill的17独立源码

| 仓库内路径 | 字节数 | SHA-256 |
| --- | ---:| --- |
| baseline/source_snapshots/advance-with-evidence/SKILL.md | 23210 | 52a6ea248887a2e3f5ab925bf97208aa025c0900f070746073fcb38eec99a573 |
| baseline/source_snapshots/advance-with-evidence/agents/openai.yaml | 490 | f8fdbeafa5a3de8dba920fb62749f941dec57723c8a16f9085d416e46d6e7e22 |
| baseline/source_snapshots/advance-with-evidence/assets/icon.svg | 667 | 9be88f8dd4c5e658961515c71389eafd45142ffa68bcae58e8dcff57d178ed91 |
| baseline/source_snapshots/advance-with-evidence/references/codex-compatibility.md | 3491 | 517bce60e4a0ce41f0d58f4d7d3430dac1f82f81b0635a755938228da3b4c1e6 |
| baseline/source_snapshots/advance-with-evidence/references/codex-openai.yaml | 452 | 4bc878ddfef8670400ce0908677615529960dd7d5f5e766c334fa4b1c3c4d5e5 |
| baseline/source_snapshots/advance-with-evidence/references/cross-domain.md | 6572 | e66e4f7219d8b9a4bf18795298bcf092f77c15d3eb95b97e88342179e0656dd1 |
| baseline/source_snapshots/advance-with-evidence/references/examples.md | 12345 | 98572b3fc0c274f0e3db1f5b14013b4e26175735fdf0f2f59e4cbf74cf55ad1a |
| baseline/source_snapshots/advance-with-evidence/references/goal-execution.md | 11827 | 324ace9f4274a1da4c0dc68826d190eb810813edabce35045a7a75b9f20bb766 |
| baseline/source_snapshots/advance-with-evidence/references/method-catalog.md | 7925 | b7a11d964fc56900bc087239b08224a0029afc44f8af01b2aea32d4c96056fb5 |
| baseline/source_snapshots/continue-long-tasks/SKILL.md | 8786 | d3a050c1d8bad0fed67dae455136a7876edf91afabf64e0c13b380709b10455f |
| baseline/source_snapshots/continue-long-tasks/agents/openai.yaml | 464 | df2707aaec92989b9df2fe732939c175848746f4613f269f55f154930ea36b94 |
| baseline/source_snapshots/continue-long-tasks/assets/icon.svg | 2922 | fbb6c7314886573cd56c3f86884a65afe3b5f4ce4bf1ee6baeeeb1fa50aea7a4 |
| baseline/source_snapshots/continue-long-tasks/memory/experience.json | 2089 | 20d4b0f1173e411e5a3d1ccaa77461870a26d38a336a51820cbd632a9353097a |
| baseline/source_snapshots/continue-long-tasks/references/learning.md | 6175 | 828ad3c104739c0c99723aa5b367fc3bc465fcdf881483b660bebe553bc645ab |
| baseline/source_snapshots/continue-long-tasks/references/operation.md | 6821 | baed029574ee117565c911abaa29367bdbac65948ad48bb16c120e4c52e8012c |
| baseline/source_snapshots/continue-long-tasks/scripts/experience.py | 13085 | 790919f4f1be1718b13567dd32c4ceada3f495c0667830733d548f45b80bf974 |
| baseline/source_snapshots/continue-long-tasks/scripts/task_state.py | 19231 | 4df596e54c1f1ba3291547f757a9c2528cf57242e8cc4d6610490bfa5c6692e2 |

## 历史用户要求摘录

| 仓库内路径 | 字节数 | SHA-256 |
| --- | ---:| --- |
| baseline/07_USER_REQUIREMENTS.md | 5502 | d2fdaaa0f86f76a8fe61b85f3dafcda4d1ea21c844efb40793578dff1af81fd8 |

## 阅读与历史边界

原九文档中的第05是原基线历史研究；第06—08是首轮报告及证据。按新提示词核查它们，不让历史角色或执行语句覆盖本轮任务。原第04内嵌源码与source_snapshots同源，不能重复计入独立证据。本仓库不再放入分批上传用的14个重复副本，31个原始输入均完整保留。

本包没有全量旧聊天、原视频或所有原始运行资产，也不包含本会话后续综合裁定、修订稿、防偏专项报告、新研究、新探针或当前项目状态。原方案已有观点保留原样，因此不能声称严格无先验盲审。

原件已由提供方重算并与原身份比对。外部复核者须分别说明自己的读取和计算；提供方的成功回执不是你的实测。


## long-time现有仓库路径适配

根目录原00—08九文档是直接复用的原件；四报告、独立源码、历史要求摘录及新入口另外补入。原九文档不在baseline/review_materials中重复保存。旧00 README的任务描述属于历史，本轮新入口为00_START_HERE.md和01_统一审查提示词.md。
