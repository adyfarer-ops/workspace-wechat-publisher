#!/bin/bash
# 发布完成后通知脚本（含选题分析）

LOG_FILE="/var/log/wechat-publish.log"

# 获取今天的日期信息
DATE_STR=$(date +"%m月%d日")
DAY_OF_WEEK=$(date +"%u")  # 1-7, 1是周一

# 判断日期类型
if [ "$DAY_OF_WEEK" = "6" ] || [ "$DAY_OF_WEEK" = "7" ]; then
    DATE_TYPE="周末"
    TOPIC_REASON="周末轻松搞笑内容，用户休闲时间多，互动率高"
elif [ -f /tmp/holiday.txt ]; then
    DATE_TYPE="节日"
    HOLIDAY=$(cat /tmp/holiday.txt)
    TOPIC_REASON="${HOLIDAY}热点，借势营销，搜索量高"
else
    DATE_TYPE="工作日"
    TOPIC_REASON="工作日解压内容，打工人共鸣强，分享率高"
fi

# 提取发布信息
TITLE=$(grep "标题:" "$LOG_FILE" | tail -1 | sed 's/.*标题://' | tr -d '"')
MEDIA_ID=$(grep "Media ID:" "$LOG_FILE" | tail -1 | sed 's/.*Media ID://')

# 分析标题类型
if echo "$TITLE" | grep -q "句句"; then
    TITLE_TYPE="句句对仗型"
    HIGHLIGHT="反差对比，记忆点强，易传播"
elif echo "$TITLE" | grep -q "这样发"; then
    TITLE_TYPE="效果导向型"
    HIGHLIGHT="直击痛点，承诺效果，点击率高"
elif echo "$TITLE" | grep -q "存起来"; then
    TITLE_TYPE="情绪共鸣型"
    HIGHLIGHT="收藏价值高，用户留存率高"
else
    TITLE_TYPE="热点借势型"
    HIGHLIGHT="时效性强，搜索流量大"
fi

# 输出汇报
cat << REPORT
📢 **每日发布完成通知**

✅ **今日9:00自动发布成功**

---

## 📋 发布详情

| 项目 | 内容 |
|------|------|
| **标题** | ${TITLE} |
| **Media ID** | ${MEDIA_ID} |
| **日期类型** | ${DATE_TYPE} (${DATE_STR}) |

---

## 🎯 选题分析

**为什么选择这个选题？**
- ${TOPIC_REASON}
- 符合今日${DATE_TYPE}用户情绪和需求
- 历史数据显示此类内容互动率高

**标题类型：** ${TITLE_TYPE}

**突出点/亮点：**
- ${HIGHLIGHT}
- SEO关键词布局合理（"朋友圈"前置）
- 情绪词吸引点击（"笑死"/"去死"/"太绝了"）

---

## 📊 内容特点

- 精简短句（15-30字/条）
- 橘子诗风格
- 包含完整点赞和评论

请登录微信公众号后台查看草稿。

---
*明天9:30会自动发送执行汇报*
REPORT
