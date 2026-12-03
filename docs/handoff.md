# 发给队友前后怎么做

## 同一个起点，而不是三套独立仓库

发给写代码的同学 **.bundle**（保留 main 与提交历史）；只看源码则发 **.zip**。两者内容来自同一个本地提交，不包含虚拟环境、数据库、聊天记录、微信附件或密钥。解压 zip 后不要各自 git init 再合并。

收到 bundle 后，在存放项目的父目录执行（将路径换成收到的实际文件）：

~~~sh
git clone -b main "路径/deskline-短SHA.bundle" ecommerce-agent
cd ecommerce-agent
git rev-parse --short HEAD
~~~

核对 SHA 与发送方相同。从 bundle 克隆的 origin 指向本地文件，不能当共享远端使用。有团队仓库后由负责人统一分配地址，再自行设置远端；也可以先用 git format-patch main..HEAD 交换自己的改动。不要把数据库、依赖目录或个人环境提交给队友。

## 第一天

1. Windows 安装 Python 3.12 与 Node.js 22.12+。运行 `.\scripts\bootstrap.ps1` 安装前后端依赖并创建本地模拟库；如执行策略不允许脚本，使用 README 的等价逐行命令。安装有多个 Python 时，可给脚本 `-Python` 传入 3.12 解释器路径。首次安装需要联网。日常运行不需要模型密钥。
2. 按脚本最后提示分两个终端启动服务。打开工作台，验证「查询物流 → DEMO-1001」、知识检索「包邮」、订单档案「¥39.90」。手机尺寸与桌面尺寸使用同一组 API。
3. 从 main 创建自己的分支（例如 feat/kb-version、feat/chat-correction 或 feat/refund-preview）。任务划分与接口变更办法见 [并行开发手册](parallel-development.md)。
4. 只修改负责的 feature 和后端模块。共享色彩、排版、按钮、空状态样式在 web/src/ui/workspace.css；功能页通过 PanelTitle 统一标题层级。不要给单个页面另起一套侧栏。三个页面可以通过 #dialogue、#knowledge、#aftersales 直接打开，帮助复现问题。

## 独立验收

- 后端：根目录运行虚拟环境的 python -m pytest -q；迁移后运行 python -m alembic check。
- 前端：在 web 目录运行 npm run format:check、npm run build。
- 浏览器：在 web 目录首次执行 npx playwright install chromium，再运行 npm run test:e2e。测试会独占 17431/18431 端口，自启 Vite 和独立内存数据库，不需要手动开服务，不写日常 demo.db。已有本机 Chrome 可用环境变量 CHROMIUM_PATH 指定其绝对路径；TEST_PYTHON 可指定其他安装了后端依赖的解释器。
- Docker：运行 docker compose up --build 后，从订单页验证订单与物流。CI 还会验证 PostgreSQL vector 扩展。此项须在已启动 Docker 引擎的机器执行，不能用配置校验代替运行验收。

## 还留给三人的正式开发项

这版跑通了只读模拟链路，不是假装业务都做完：A 继续做知识导入/版本/混合检索；B 继续做状态更正、模型编排、SSE 恢复；C 继续做售后规则、确定性退款、确认幂等和工单流转。登录授权和发布部署需另行验收；默认仅在本机运行。
