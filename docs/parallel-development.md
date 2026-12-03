# 三人并行开发手册

以补充版小组任务书为姓名和职责依据，吕建铭开题报告用于细化对话边界。早期分析报告与后续分工不同之处按任务书处理：**检索归练子豪，使用检索结果回答归吕建铭；售后规则、金额、工单归彭达**。本文的接口和演示数据是本仓库的起步约定，不代表论文功能已完成。

## 先固定交接点

前端 → /api/v1 路由；对话 → ToolRegistry → 业务服务。三方同仓、同进程，但 B 不导入 A/C 的表或算法。server/main.py 是装配点，server/contracts/tools.py 是跨模块参数和结果的唯一来源。在 /docs 可直接尝试 HTTP 示例，/openapi.json 为实时机器契约。

| 已跑通的只读工具 | HTTP 对应接口（前缀 /api/v1） | 输入 → 输出 |
| --- | --- | --- |
| search_knowledge | POST /knowledge/search | query，可选 product、category、limit → hits，每条含 source、version、snippet、score；无匹配为空数组 |
| query_order | GET /orders/{order_id} | DEMO-1001 → order_id、product、status、paid_fen（人民币分） |
| query_logistics | GET /orders/{order_id}/logistics | 同上 → order_id、progress |

会话：POST /sessions 创建 → POST /sessions/{id}/messages 传 {"text":"查物流"} → 返回 role/content；GET 同一路径按写入顺序读取记录。缺少/不可访问返回 404，输入不合法返回 422。身份由服务端注入，不允许通过用户消息或工具参数指定买家；网页仅模拟一个买家，不是鉴权演示。

## 独立工作与联调验收

- **练子豪**：修改知识表和服务，不必启动对话界面。用 tests/knowledge 和检索调试页验证结果。下一步增加资料版本、条款切分/索引重建，再加入关键词与向量融合。用相同题集对比 Recall@5、MRR、耗时，另留未调优测试集。负责公共种子入口，订单字段与 C 核对。
- **吕建铭**：对着 tests/dialogue 的注入式假工具编排，不依赖 A 的索引或 C 的售后实现。当前每轮最多一次只读调用、带超时，无自动重试；后续引入多步时必须增加总预算。为“换订单/改数量使旧预估与确认失效”写回归；设计 SSE 的进度、结束、错误与恢复语义，保证重连不会触发写入。多端并发时需补会话版本控制。
- **彭达**：直接构造订单测试数据，用 tests/aftersales 覆盖权限、超期、优惠分摊、部分退款和金额上下界。先交付纯函数预估，再做服务端确认快照、复核及幂等、防非法流转和操作日志；最后接商家人工处理和统计。金额不得来自模型。政策调整需同步 A 的政策版本。

**预留名称，不可调用**：check_after_sales_eligibility、calculate_refund、create_after_sales_request、create_human_ticket。C 先同 B 约定结构化输入/输出与拒绝原因；涉及政策依据的字段与 A 核定。后两项写操作不得直接接入当前只读注册表：必须有真实身份、权限、服务端阶段检查及幂等设计。超时不能被当作失败后直接重试写入。

## 合并办法

1. 从同一个 main 提交各开短分支，例如 feat/kb-version、feat/chat-correction、feat/refund-preview。每人优先只改本模块的后端、页面、测试与迁移。
2. 先约定一个成功样例和一个失败样例，再变更公共契约。新增可选字段优先；破坏性改动先更新调用方假工具及集成测试。涉及 main.py、前端导航、公共依赖时指定一人合并。
3. 模块负责人提交自己的 Alembic revision，不改已合并的迁移；合并前检查 alembic heads，出现分叉由 A 协调（未共享分支可重基，共享迁移需评审 merge revision）。新表用 kb_ / chat_ / biz_ 前缀。基于空库和已有库均须能升级。
4. 先跑本模块测试，再跑根目录 pytest 与前端 build。跨模块完成的定义是同一组示例能从页面走到服务层，而不是仅返回 200。最终评估语料、统计口径、结果报告由各人单独维护。
