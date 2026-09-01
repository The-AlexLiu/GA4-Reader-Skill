# GA4 Reader Skill

> **项目已合并：** GA4、Google Search Console 与 Google Ads 已统一迁移到 [Growth Data Reader Skill](https://github.com/The-AlexLiu/Growth-Data-Reader-Skill)。本仓库仅保留历史版本，不再单独维护；新安装请使用统一项目的 [Release](https://github.com/The-AlexLiu/Growth-Data-Reader-Skill/releases/latest)。

> 让飞书 Aily 与 WorkBuddy 通过自然语言读取 GA4，并输出可直接用于投放、产品和转化优化的数据结论。

[![GA4](https://img.shields.io/badge/Google%20Analytics-GA4-E37400)](https://developers.google.com/analytics/devguides/reporting/data/v1)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)](https://www.python.org/)
[![Cloud Run](https://img.shields.io/badge/Google%20Cloud-Cloud%20Run-4285F4)](https://cloud.google.com/run)
[![Platforms](https://img.shields.io/badge/Skill-%E9%A3%9E%E4%B9%A6%20Aily%20%7C%20WorkBuddy-00A870)](#双平台安装)
[![License](https://img.shields.io/badge/License-MIT-black.svg)](LICENSE)

## 项目简介

GA4 Reader Skill 是一个面向增长团队、广告投手和产品经理的只读 GA4 数据能力包。用户可以直接提问：

- 最近 30 天哪些渠道的用户质量最高？
- 某个落地页每天的自然流量是多少？
- `view_item → add_to_cart → begin_checkout → purchase` 的主要流失点在哪里？
- 某个 Campaign 的 CVR、AOV 和 Revenue per Session 表现如何？
- 移动端与桌面端的转化差距是否异常？

项目提供一个固定 Property 的只读 Reader API，以及分别适配 **飞书 Aily** 和 **腾讯 WorkBuddy** 的 Skill 安装包。

## 为什么这样设计

Skill 文件负责理解问题、生成 GA4 查询和解释数据，但不保存 Google 凭证。真正的 GA4 授权由独立 Reader API 承担：

```mermaid
flowchart LR
    U[团队成员] --> S[飞书 Aily / WorkBuddy Skill]
    S -->|HTTPS + Reader Token| R[GA4 Reader API]
    R -->|只读服务身份| G[GA4 Data API]
    G --> R --> S
```

这样可以避免每位成员安装 `gcloud`、配置 ADC 或单独完成 Google OAuth，同时不会把服务账号私钥打包进 Skill。

## 核心能力

| 场景 | 支持内容 |
|---|---|
| 网站健康度 | Users、Sessions、Engagement、Revenue、Purchases |
| 渠道分析 | Default Channel Group、Source / Medium、Campaign |
| 落地页分析 | Sessions、Bounce Rate、Engagement、CVR、Revenue / Session |
| 电商漏斗 | View Item、Add to Cart、Checkout、Purchase |
| 商品分析 | Item Views、ATC、Purchases、Item Revenue |
| 广告数据 | GA4 已导入的 Google Ads Cost、Clicks、Impressions |
| 设备与地区 | Mobile / Desktop、Country、Region |
| 输出格式 | 中文结论、Markdown 表格、TSV、可行动建议 |

## 双平台安装

前往 [Releases](https://github.com/The-AlexLiu/GA4-Reader-Skill/releases/latest) 下载：

| 平台 | 安装包 | 文档 |
|---|---|---|
| 飞书 Aily | `ga4-reader-aily-v1.0.0.skill` | [安装说明](docs/feishu-aily.md) |
| WorkBuddy | `ga4-reader-workbuddy-v1.0.0.zip` | [安装说明](docs/workbuddy.md) |

### 飞书 Aily

飞书版适合发布为团队共享 Aily 应用。管理员在应用中配置一次 Reader API 地址与私密 Header，团队成员直接对话使用，不需要接触 Google 凭证。

### WorkBuddy

WorkBuddy 版是标准 ZIP Skill，压缩包根目录包含 `SKILL.md`、查询脚本和参考文档。导入后配置 Reader Token，即可通过自然语言查询 GA4。

## 快速开始

### 1. 准备 GA4

1. 在 Google Cloud 启用 Google Analytics Data API。
2. 创建只读服务账号，并将其添加为目标 GA4 Property 的 Viewer。
3. 准备 `properties/你的PropertyID`。

### 2. 部署 Reader API

完整步骤见 [Reader API 部署](docs/deployment.md)。运行环境需要配置：

```text
GA4_PROPERTY_NAME=properties/123456789
GA4_READER_TOKEN=<随机生成的团队访问 Token>
GA4_TIMEZONE=America/Los_Angeles
GA4_CURRENCY=USD
```

### 3. 安装 Skill

根据平台安装飞书 Aily 或 WorkBuddy 版本，再尝试：

```text
请查询最近 7 个完整日的 sessions、totalUsers、transactions 和 purchaseRevenue，
按 date 拆分，并计算 CVR、AOV 和 Revenue per Session。
```

## 示例输出

| 日期 | Sessions | Users | Transactions | Revenue | CVR | AOV |
|---|---:|---:|---:|---:|---:|---:|
| 2026-08-01 | 1,240 | 1,086 | 31 | $7,986 | 2.50% | $257.61 |

> 上表仅展示输出结构，不代表任何真实网站数据。

## 项目结构

```text
.
├── services/ga4-reader-api/       # 固定 Property 的只读 API
├── skills/ga4-reader-aily/        # 飞书 Aily Skill 源文件
├── skills/ga4-reader-workbuddy/   # WorkBuddy Skill 源文件与客户端
├── docs/                          # 部署和双平台安装说明
├── examples/                      # 首次配置 Prompt
├── scripts/build_packages.py      # 可复现打包脚本
└── dist/                          # 发布安装包
```

## 安全边界

- 不在仓库、Skill 或 Prompt 中保存 ADC、Refresh Token、服务账号私钥和 Reader Token。
- Reader API 固定一个 GA4 Property，调用方不能覆盖 Property。
- API 仅暴露 `runReport` 和 Metadata 读取能力，不提供管理或写入操作。
- Token 通过 Secret Manager、Aily 私密凭据或 WorkBuddy 私密配置提供。
- 单次查询限制请求大小、日期范围数量和返回行数。

更多说明见 [安全设计](docs/security.md)。

## 作品集亮点

- 从本机 OAuth / MCP 配置演进到团队共享的无个人授权架构。
- 同一份 GA4 读数能力适配飞书 Aily 与 WorkBuddy 两个平台。
- 使用服务身份和 Secret Manager，Skill 包中不携带 Google 私钥。
- 提供真实 API 测试、离线单元测试、可复现打包和发布流程。
- 将 GA4 原始指标转换为渠道质量、落地页承接和购买漏斗判断。

## License

[MIT](LICENSE)
