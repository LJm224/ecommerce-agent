# 电商客服与售后智能体系统

三人毕设的开发起点，不是最终成品。一个 FastAPI 后端、一套 Vue 工作台、一个数据库；知识、对话、售后按业务分目录，各有可单独运行的测试。默认离线规则和模拟数据，不需要 LLM 或 Embedding 密钥。

**从 GitHub 克隆后？** 先看[团队接手指南](docs/handoff.md)，从同一个 Git 提交创建分支。Windows 可运行 `scripts/bootstrap.ps1` 一次性准备依赖和种子库。

## 首次运行（本地热更新）

从仓库根目录执行。需要 Python 3.12、Node.js 22.12+ 和 npm。以下为 Windows PowerShell；已有本项目虚拟环境时，可直接从数据库迁移开始。

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -c constraints.txt -r requirements-dev.in
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m server.seed
.\.venv\Scripts\python.exe -m uvicorn server.main:app --reload
~~~

第二个终端（同一仓库根目录）：

~~~powershell
npm.cmd --prefix web ci
npm.cmd --prefix web run dev
~~~

打开 http://localhost:5173 ，接口文档在 http://localhost:8000/docs 。macOS/Linux 对应使用 `.venv/bin/python` 和 `npm`。单做后端不必装 Node。默认数据库是仓库根目录下的 `demo.db`，重启保留会话；种子脚本只补缺失记录。切勿连接生产数据库。

**三步联调**：在客服对话发送「查物流」→ 收到追问后发送「DEMO-1001」→ 应看到分拨中心；再问「陶瓷杯包邮吗」应看到 `POL-SHIP-01 · v1`。订单页换成 `DEMO-2002` 应无法访问。发送「我要退款」不会创建申请。

## Docker 联调（PostgreSQL + pgvector）

~~~sh
docker compose up --build
~~~

端口与本地开发相同，二者不要同时运行。Compose 会等待数据库、迁移并填充种子，网页通过代理访问 API。该模式使用构建时的源码，修改后需重新构建；日常开发建议用上面的热更新模式。停止用 `docker compose down`，命名卷保留数据。Docker Desktop 须先启动 Linux 引擎。SQLite 用于快速开发，不支持向量实验；需要 pgvector 的任务使用 Compose。

## 从哪里开工

| 负责人 | 后端 / 前端（web/src/features 下） | 第一项可独立验收的改动 |
| --- | --- | --- |
| 练子豪 · A | server/knowledge / knowledge | 导入一条政策并更新版本；检索只命中新版，展示来源 |
| 吕建铭 · B | server/dialogue / dialogue | 用假工具验证订单更正和任务切换，再接入 SSE 与会话恢复 |
| 彭达 · C | server/aftersales / aftersales | 实现只读资格判断和按分计算的退款预估，覆盖越权及部分退款 |

详细的工具边界、数据约定、合并顺序和第二阶段待办见 [并行开发手册](docs/parallel-development.md)。

## 提交前验证

~~~powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m alembic check
npm.cmd --prefix web run build
docker compose config --quiet
~~~

按模块调试：将 pytest 参数改为 `-q tests/knowledge`、`-q tests/dialogue` 或 `-q tests/aftersales`；跨模块检查在 `tests/integration`。迁移检查需先执行 upgrade。CI 配置还包含 PostgreSQL 订单查询与 vector 扩展冒烟步骤。

**使用边界**：仅供本机模拟联调，固定演示买家不是账号认证；没有管理权限系统。当前检索是关键词基线，对话是单会话顺序请求/响应，不是模型推理或流式输出。未接通的售后和人工动作明确返回“未提交/未创建”。不要将本基座直接对公网开放。
