# 实操记录

这份记录写清楚「做了什么、验证了什么、还差什么」。面试被追问时，按这份内容回答，不要夸大数据。

## 阶段 1：选项目

- 在 GitHub 搜索商城类开源项目，按星标、许可证、文档完整度筛选。
- 选定 `macrozheng/mall`（Apache-2.0），理由：前台商城接口完整（商品/购物车/订单/会员），文档齐全，部署方式明确，适合做接口自动化练习。
- 备选：`linlinjava/litemall`（MIT）。

## 阶段 2：确认接口

- 从被测项目源码的 Controller 文件逐条提取接口路径、HTTP 方法、请求参数，记录在 `docs/API_EVIDENCE.md`。
- 这一步保证测试用例针对的是真实接口，而不是自己编的 mock。

## 阶段 3：搭框架

- 按 `config / common / api / testcases / data` 分层搭建。
- `config`：环境地址、账号、超时集中管理，支持环境变量覆盖，不把敏感值写死在代码里。
- `common/http_client.py`：封装统一请求入口、token 注入、日志和业务码断言。
- `api/`：按业务模块封装接口，每个模块一个文件。
- `data/`：YAML 数据驱动，正常与异常入参分开组织。
- `testcases/conftest.py`：session 级登录 fixture，购物车用例前置清理。

## 阶段 4：写用例

覆盖 5 个业务模块：首页、会员、商品、购物车、订单。
包含正常场景（登录成功、加购成功、搜索命中）和异常场景（错误密码登录、不存在用户、关键词无结果）。

## 阶段 5：运行与验证（已在本地真实完成）

- 被测服务：`mall-portal` 1.0-SNAPSHOT（Spring Boot 3.5.14 / Java 17 编译，本机 Java 25 运行），监听 8085。
- 依赖服务：本机 MySQL 8.0（独立 `mall` 库，76 张表）+ Docker 启动的 Redis 7、MongoDB 4、RabbitMQ 3.9。
- 测试账号：使用 mall.sql 内置的 `test / 123456`（源码默认会员账号），不再使用虚构账号。
- 执行命令：`pytest -v --alluredir=./reports/allure-results`
- **真实结果：23 条用例全部通过（23 passed in 2.05s）**，原始输出见 `reports/pytest-run.txt`。

调试过程中发现并修正的真实问题（面试可讲）：

1. 测试账号与 mall.sql 内置账号不一致 → 改为 `test / 123456`；登录失败业务码实测为 404（不是 400），按真实返回修正断言。
2. `tokenHead` 自带尾随空格（`"Bearer "`），拼接时又加空格形成双空格导致后续请求 401 → 先 `strip()` 再拼接。
3. 购物车添加时未传 `productSkuId`，确认订单抛 NullPointerException（HTTP 500）→ 从商品详情 `skuStockList` 取真实 skuId 回填。
4. mall 空结果订单分页不返回 `list` 字段，只返回 `total/totalPage` → 断言改为校验 `total` 为整数。

复现步骤（换一台机器时）：

1. 按 mall 官方文档启动 `mall-portal` 模块，导入 `document/sql/mall.sql`。
2. 修改 `config/config.yaml` 或用环境变量配置地址与测试账号。
3. `pip install -r requirements.txt`
4. `pytest -v --alluredir=./reports/allure-results`
5. `allure serve ./reports/allure-results`，查看每个用例的执行结果。

## 可以在面试里讲的点

- 为什么按 api / testcases / data 分层：接口变更只改 api 层，用例不用动。
- YAML 数据驱动怎么接 pytest 参数化：一组数据一条用例，异常场景独立标识。
- token 为什么放 session 级 fixture：登录一次全局复用，减少用例间耦合。
- 购物车用例为什么要前置清理：避免历史数据导致断言不稳定。
- 业务码断言为什么单独封装：mall 返回 HTTP 200 但业务码可能失败，只看状态码会漏掉 Bug。
