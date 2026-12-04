# PLAN-R5 独立审核（Claude）

入口为 [00_START_HERE.md](00_START_HERE.md)，对应的[完整审核提示词](00_本渠道完整提示词.txt)已随目录提供。全部正文、原需求、既有证据和 Gemini 两份补件均可直接按路径读取。

收到仓库指令时，先解析所给仓库/分支到含本目录的完整 commit SHA，用该 SHA 读本次全部资料，在报告开头列出固定提交及实际阅读范围。若宿主已有一个固定提交链接则优先用该固定提交。README、目录和文件名可用于定位，读正文才能审查。

- 分发标识为 EXT-R5-01-整合版02。
- `MANIFEST.json` 的 SHA-256 为 `53062f13c94ace7a179550683ab5cd91b491a535230fa2b7ce41f608524b2d81`。
- `00_本渠道完整提示词.txt` 的 SHA-256 为 `a1524ada7e712032a20567fb2a606cca1624306db4e9c76b250d0985bf116343`。
- `CHANNEL_MANIFEST.json` 的 SHA-256 为 `298f9d889face55d718998e32cf89d7976c3caf0a58f5f5c0c1a1d47eac854e1`。

本目录的 401 个审核文件与发给 Claude 的附件 ZIP 完全相同。README、.gitattributes 和 .gitignore 三份是仓库页面及 Git 传输配置。旧 R4 提交 0655c7c1d3a747755499607e2ce7542da4fe4074 只作来源定位，R5 报告请使用含本目录的实际提交号。GitHub 只给到文件片段时，按固定提交分段补读或转用完整渠道 ZIP／文本分册。
