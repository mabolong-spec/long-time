# GH02旧37文件的恢复地图

对应历史提交：[3306eac3f703dd2edaaae2fe81f42d61407f4d24](https://github.com/mabolong-spec/long-time/tree/3306eac3f703dd2edaaae2fe81f42d61407f4d24)。这些材料只用于历史追溯，不是当前R4任务指令。

为了更新默认入口，本次候选修改根README.md、00_START_HERE.md和MANIFEST.json三个文件。它们的原件逐字保存在entrypoints/同名文件中，其余34个旧文件仍在原仓库相对路径，字节未改。

| 原GH02路径 | 当前原件位置 |
| --- | --- |
| README.md | archive/EXT-DRIFT-GH-02/entrypoints/README.md |
| 00_START_HERE.md | archive/EXT-DRIFT-GH-02/entrypoints/00_START_HERE.md |
| MANIFEST.json | archive/EXT-DRIFT-GH-02/entrypoints/MANIFEST.json |
| 其余34个原相对路径 | 仓库根下原路径，保持原字节 |

要核旧GH02的36载荷清单，应先按上表恢复旧路径视图，再应用entrypoints/MANIFEST.json。不得拿历史清单直接核修改后的根README并误称旧37文件原样未动。历史清单自身也按原字节保留。

当前仓库根MANIFEST是新范围清单；当前R4实质输入使用reviews/PLAN-R4/input/MANIFEST.json。三个范围各有明确身份，没有把历史清单重新算成另一个内容后仍沿用旧身份。
