# GA4 查询指南

标准请求示例：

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
  "orderBys": [
    {"dimension": {"dimensionName": "date"}}
  ],
  "limit": 1000
}
```

常用维度：`date`、`landingPagePlusQueryString`、`sessionDefaultChannelGroup`、`sessionSourceMedium`、`sessionCampaignName`、`deviceCategory`、`country`、`region`、`eventName`、`itemName`。

常用指标：`totalUsers`、`newUsers`、`sessions`、`engagedSessions`、`engagementRate`、`bounceRate`、`userEngagementDuration`、`screenPageViews`、`eventCount`、`transactions`、`purchaseRevenue`、`totalRevenue`、`advertiserAdCost`。
