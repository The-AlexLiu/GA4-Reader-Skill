# 首次配置 Prompt

```text
请加载 GA4 Reader Skill，并使用管理员预先配置的 Reader API 读取数据。

要求：
1. 不要安装 gcloud、Google SDK 或 MCP。
2. 不要发起 Google OAuth、设备码登录或浏览器登录。
3. Token 只能通过私密请求头 X-GA4-READER-TOKEN 使用，不得复述或输出。
4. Property 由 Reader API 固定，不要在请求中传入其他 Property。
5. 先验证 /health，再查询最近 7 个完整日按 date 拆分的 sessions。
6. 输出日期、sessions、时区和货币，不输出 Token 或请求头。
```
