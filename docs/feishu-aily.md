# 飞书 Aily 安装说明

## 安装包

从 Releases 下载：

```text
ga4-reader-aily-v1.0.0.skill
```

## 管理员一次性配置

1. 创建或打开团队共享的 Aily 应用。
2. 新建 HTTP 操作或 Workflow HTTP 节点。
3. 配置：

| 字段 | 值 |
|---|---|
| Method | `POST` |
| URL | `<Reader API URL>/v1/report` |
| Header | `Content-Type: application/json` |
| 私密 Header | `X-GA4-READER-TOKEN: <Token>` |
| Timeout | `120s` |

4. 导入 `.skill`。
5. 将 HTTP 操作提供给 Skill 使用。
6. 发布应用并设置团队可用范围。

团队成员使用同一个已发布应用时，不需要 Google 登录、`gcloud`、ADC 或服务账号 JSON。

## 验证问题

```text
请查询最近 7 个完整日按 date 拆分的 sessions 和 totalUsers，并说明 GA4 时区。
```

Skill 文件不会携带 API Token。复制或重新安装 Aily 应用时，平台可能要求管理员重新配置凭据。
