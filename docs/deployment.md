# Reader API 部署

## 前置条件

- 已启用 Google Analytics Data API；
- 一个拥有目标 GA4 Property Viewer 权限的服务账号；
- 可运行容器的服务，例如 Google Cloud Run；
- Secret Manager 中保存的随机 Reader Token。

## Cloud Run

启用服务：

```bash
gcloud services enable \
  run.googleapis.com \
  cloudbuild.googleapis.com \
  artifactregistry.googleapis.com \
  secretmanager.googleapis.com \
  analyticsdata.googleapis.com
```

创建 Reader Token：

```bash
python3 -c 'import secrets; print(secrets.token_urlsafe(48), end="")' \
  | gcloud secrets create ga4-reader-token \
      --replication-policy=automatic \
      --data-file=-
```

部署：

```bash
gcloud run deploy ga4-reader \
  --source services/ga4-reader-api \
  --region us-central1 \
  --service-account <GA4_VIEWER_SERVICE_ACCOUNT> \
  --set-env-vars GA4_PROPERTY_NAME=properties/123456789,GA4_TIMEZONE=America/Los_Angeles,GA4_CURRENCY=USD \
  --set-secrets GA4_READER_TOKEN=ga4-reader-token:latest \
  --no-invoker-iam-check \
  --max-instances 3
```

Cloud Run 网络入口允许 HTTPS 请求，但 `/v1/report` 和 `/v1/metadata` 仍要求 Reader Token。

## 验证

1. `GET /health` 应返回 `status: ok`。
2. 不带 Token 的 `POST /v1/report` 应返回 `401`。
3. 带 Token 的查询应返回目标 Property 的 GA4 数据。
