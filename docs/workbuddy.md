# WorkBuddy 安装说明

## 安装包

从 Releases 下载：

```text
ga4-reader-workbuddy-v1.0.0.zip
```

ZIP 根目录直接包含 `SKILL.md`，符合 WorkBuddy 导入格式。

## 导入

1. 打开 WorkBuddy 的“专家、技能、连接器”。
2. 点击“导入技能”。
3. 上传 ZIP。
4. 完成平台格式校验和安全扫描。
5. 在 Skill 目录运行 `python3 scripts/configure.py`，填写 Reader API 地址和 Token。
6. 输入验证问题。

```text
使用 GA4 Reader 查询最近 7 个完整日的 sessions、transactions 和 purchaseRevenue。
```

WorkBuddy 不识别部分平台使用的 `.skill` 扩展名，因此本项目单独提供标准 ZIP。
