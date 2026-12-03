# Gemini 报告复核：隔离探针预期

本轮只执行已经完整阅读的 1.0 源码副本。所有写入、输入、日志与副本都限定在本目录。不运行附件的既有探针，不实现 1.1。

这些是读过报告和源码后的确认性检查，不是盲测；不能将重现已知描述包装成未见结果前的独立预测。

1. UTF-8 正常输入两脚本应可读取。带 UTF-8 BOM 的任务计划应被 task_state 拒绝；带 BOM 的经验库应可被 experience 读取。
2. task_state 对重复 goal 键预期采用后一个值；experience 对重复顶层键应拒绝。
3. PYTHONIOENCODING=cp1252/gbk 仅模拟管道编码条件：中文输出在 cp1252 可能报编码错误；gbk 输出可能不构成 UTF-8 字节流。此检查不证明任何 Windows 默认环境、PATH 或 python3 别名。
4. 正常 claim 可 resolve running；提交 uncertain 回执后，相同命令预期被 existing receipt 条件拒绝。这里只测试记录转换，不模拟真实 worker 存活。
5. 经验空库存在时可 query；不存在时现有 CLI 不自举。
6. 在独立目录故意将旧锁移开并放入替代锁，task_state 退出时可能删掉替代锁；experience 应保留替代锁。此为故障注入，不代表正常运行一定误删。
7. NaN 在 task_state 初始解析中没有专门拦截，但序列化 allow_nan=False 可能使 init 拒绝；记录实际拒绝阶段，不把解析宽松写成已成功持久化无效数据。
8. v1 reader 对 v2 schema 应拒绝；v1 标签式 retracted 仍可被返回。历史已有 E06，本轮用独立复制种子作机制确认。
9. 提取报告示例 JSON，只核对其内部结构、时间顺序和声明命令计数。不会实现或执行任何未来 v2 状态转换。
