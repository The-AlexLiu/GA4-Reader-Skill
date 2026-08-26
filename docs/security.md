# 安全设计

## 不进入仓库的内容

- `application_default_credentials.json`
- OAuth Access Token / Refresh Token
- 服务账号私钥 JSON
- Reader Token
- Cookie、密码和个人登录信息

## 权限边界

Reader API 使用只读 GA4 Viewer 身份，只暴露报表和 Metadata 查询。Property 由服务端环境变量固定，客户端请求中的 `property` 会被删除。

## Token 管理

- 服务端 Token 保存在 Secret Manager；
- 飞书 Aily 使用私密 Header；
- WorkBuddy 使用企业凭据或权限为 `0600` 的本地配置文件；
- Token 泄露时创建新版本、更新运行环境并停用旧版本。

## 公开部署说明

为了让飞书或 WorkBuddy 调用，Cloud Run 可以允许公网 HTTPS 访问，但应用层 Token 校验不能删除。公开 URL 不等于公开 GA4 数据。
