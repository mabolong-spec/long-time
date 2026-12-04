# Codex 本地迁移配置

这份说明用于把本技能迁移到 Codex 本地文件技能。它不代表已经在用户的 Codex 中安装或验证自动调用。

## 当前已知限制

2026-11-05 核对了 OpenAI Codex 的 `rust-v0.166.0-alpha.5.1` 源码：`products` 按产品枚举解析，该版本不接受 `api`。这个值会使可选元数据解析失败，并让本地加载器使用默认空元数据。`SKILL.md` 仍可能被发现，不能据此认定界面与调用配置已生效。

本平台先后把“省略 products”和“明确列出 chatgpt、codex、atlas”两种改法还原为含 `api` 的默认名单。因此，本平台生成的 `agents/openai.yaml` 仍有此兼容限制，不能把原样导出当成已修复。随附兼容文件只在迁移目标中使用，不会改变本平台当前读取的元数据。

## 由负责迁移的 AI 完成

1. 沿用用户已经给出的安装意图、目标位置和已有版本；只要求审查或讨论时，不执行安装。不要把本平台的托管来源目录当成 Codex 迁移目标。
2. 在已授权的 Codex 本地技能目录放入本技能正文、引用文件和图标，保留相对路径。用本目录的 `codex-openai.yaml` 作为目标技能的 `agents/openai.yaml`。它省略可选的产品限制，保留允许隐式调用的设置。
3. 核对正文名称 `advance-with-evidence`、默认提示、布尔值、引用文件与两个图标路径。目标工具具备真实加载入口时，记录实际版本和目标条目路径，逐项核对目标配置中已设置的界面字段：返回的显示名、短简介、默认提示与目标配置一致，图标路径解析到预期文件；在 app-server 中对应 `interface.displayName`、`interface.shortDescription`、`interface.defaultPrompt`、`interface.iconSmall` 和 `interface.iconLarge`。同时查看该目标的元数据解析警告。仅有技能名称、`enabled:true` 或 `errors:[]` 不能证明可选元数据已加载；按所用入口实际可见的字段记录，无法验证的层面保留未验证。允许隐式调用也不等于实际自动匹配。
4. 给用户说明哪些步骤实际完成、哪些仍缺目标环境证据。无需用户逐行编辑 YAML；没有目标环境访问时，完成兼容文件准备并说明安装尚未执行。

已完成的依据包括对应版本源码、通用文件检查，以及2026-11-05 [Codex独立复审报告](https://chatgpt.com/library?file_id=libfile_7b4d1bc024d0819188d3b3c1bf06b66a&account_id=personal)附录一提供的同版Windows app-server隔离加载记录：原样配置仍能列出技能，但缺少界面字段并报告 `api` 枚举错误；兼容配置返回预期界面字段。作者已核对所附记录，未在当前环境复跑。用户目标安装、实际界面显示和自动匹配仍未验证；其他版本以其实际结果为准。执行迁移无需先取得这份历史报告，按上述步骤检查目标环境即可。

## 一手依据

- [产品枚举](https://github.com/openai/codex/blob/rust-v0.166.0-alpha.5.1/codex-rs/protocol/src/protocol.rs#L4074-L4106)
- [元数据解析](https://github.com/openai/codex/blob/rust-v0.166.0-alpha.5.1/codex-rs/skills/src/metadata.rs#L26-L57)
- [加载失败处理](https://github.com/openai/codex/blob/rust-v0.166.0-alpha.5.1/codex-rs/ext/skills/src/loader/metadata.rs#L79-L87)
- [默认调用与产品筛选](https://github.com/openai/codex/blob/rust-v0.166.0-alpha.5.1/codex-rs/skills/src/model.rs)
