# WorkBuddy 首次配置

## 本地版

在 Skill 目录运行：

```bash
python3 scripts/configure.py
```

依次输入 Reader API 地址和 Token。Token 输入时不会显示，配置保存在：

```text
~/.workbuddy/secrets/ga4-reader.json
```

## 企业版

也可以在 WorkBuddy 企业凭据管理中保存 API URL 和 Token，再由管理员绑定到 Agent。不要把 Token 写入 Skill、GitHub 或普通 Prompt。

配置后运行 `python3 scripts/ga4_reader.py --health` 验证连接。
