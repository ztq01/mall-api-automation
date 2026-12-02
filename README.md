# mall-api-automation

针对开源电商系统 [macrozheng/mall](https://github.com/macrozheng/mall) 前台商城接口（mall-portal）的接口自动化测试框架。Python + Pytest + Requests + Allure，数据驱动，分层设计。

> 被测系统来自 GitHub 开源项目，仓库地址与接口源码出处见 `docs/API_EVIDENCE.md`。本项目只做接口自动化测试练习，不复制被测系统源码。

## 实测结果

本地部署 `mall-portal` 后真实执行：**23 条用例全部通过**（`23 passed in 2.05s`）。
原始输出见 `reports/pytest-run.txt`，调试记录见 `docs/PRACTICE_LOG.md`。

## 技术栈

| 用途 | 工具 |
|---|---|
| 语言 | Python 3.9+ |
| 测试框架 | pytest |
| HTTP 客户端 | requests |
| 测试数据 | YAML（PyYAML） |
| 报告 | Allure（pytest-allure-adaptor / allure-pytest） |
| 配置 | YAML + 环境变量 |

## 目录结构

```
mall-api-automation/
├── config/                 # 配置读取与 YAML 配置
│   ├── config.yaml         # 环境地址、账号、超时（敏感值用环境变量覆盖）
│   └── settings.py
├── common/                 # 通用能力
│   ├── http_client.py      # 统一请求封装：base_url、token 注入、日志、断言入口
│   └── utils.py            # 时间、随机数据等
├── api/                    # 接口对象层：每个业务模块一个文件
│   ├── home_api.py         # 首页 / 推荐 / 分类
│   ├── member_api.py       # 注册 / 登录 / 会员信息
│   ├── product_api.py      # 商品搜索 / 详情
│   ├── cart_api.py         # 购物车增删查改
│   └── order_api.py        # 下单 / 订单查询 / 取消
├── data/                   # YAML 数据驱动文件
│   ├── home.yaml
│   ├── member.yaml
│   └── product.yaml
├── testcases/              # 测试用例
│   ├── conftest.py         # 全局 fixture：登录 token、用例前置
│   ├── test_home.py
│   ├── test_member.py
│   ├── test_product.py
│   ├── test_cart.py
│   └── test_order.py
├── docs/
│   ├── API_EVIDENCE.md      # 接口来源证据（逐条对应开源仓库源码）
│   └── PRACTICE_LOG.md      # 实操记录
└── reports/                 # Allure 报告输出目录
```

## 快速开始

### 1. 准备被测系统

按 [mall 官方文档](https://www.macrozheng.com) 部署 `mall-portal` 模块（本地 Docker 或服务器均可），确认接口可访问，例如：

```bash
curl http://localhost:8085/home/content
```

### 2. 安装依赖

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. 配置环境

编辑 `config/config.yaml`，把 `base_url` 指向你的 mall-portal 地址，账号填测试账号。
敏感信息建议用环境变量覆盖：

```bash
export MALL_BASE_URL=http://localhost:8085
export MALL_USERNAME=your_test_account
export MALL_PASSWORD=your_test_password
```

### 4. 运行

```bash
pytest -v
# 生成 Allure 报告
pytest --alluredir=./reports/allure-results
allure serve ./reports/allure-results
```

## 设计说明

- **三层分离**：`api/` 只封装接口请求，`testcases/` 只写用例，`common/` 提供通用能力，配置与代码解耦。
- **数据驱动**：测试数据放 YAML，通过 `pytest.mark.parametrize` 一次覆盖多组正常/异常入参。
- **全局登录**：`conftest.py` 中用 session 级 fixture 完成登录并注入 token，用例不重复登录。
- **可验证**：所有接口路径与参数均来自被测开源项目源码，见 `docs/API_EVIDENCE.md`。

## 说明

本项目为个人接口自动化实操作品，用于练习与展示，不包含任何真实业务数据。被测系统版权归其原作者所有（Apache-2.0）。
