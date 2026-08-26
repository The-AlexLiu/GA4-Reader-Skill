# 查询与分析口径

`runReport` 请求示例：

```json
{
  "dateRanges": [
    {"startDate": "7daysAgo", "endDate": "yesterday"}
  ],
  "dimensions": [{"name": "date"}],
  "metrics": [
    {"name": "sessions"},
    {"name": "totalUsers"},
    {"name": "transactions"},
    {"name": "purchaseRevenue"}
  ],
  "limit": 1000
}
```

落地页使用 `landingPagePlusQueryString`，渠道使用 `sessionDefaultChannelGroup` 或 `sessionSourceMedium`，Campaign 使用 `sessionCampaignName`，事件过滤使用 `eventName`。

分析时区以 `/health` 返回值为准。当天数据标记为未完整；维度拆分后的 Users 可能重复，不能直接求和。
