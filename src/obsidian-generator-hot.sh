#!/bin/bash
# AI 定时生成原创文案 - 热点结合版

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
OBSIDIAN="$WORKSPACE/obsidian/03-内容工厂/初稿区"

echo "============================================================"
echo "🔥 AI 热点文案生成器 - OpenClaw + Obsidian"
echo "============================================================"
echo ""

# 获取微博热搜
echo "📈 获取实时热点..."
HOTSEARCH=$(openclaw agent --to +860000000000 --message "
请模拟获取微博热搜榜前 10 名，格式：
1. 热点话题 1
2. 热点话题 2
...

要求：
1. 包含娱乐、社会、科技等多领域
2. 话题要有讨论度
3. 适合朋友圈文案创作
" 2>&1 | grep -E "^[0-9]+\." | head -10)

echo "$HOTSEARCH"
echo ""

# 获取节日/节气信息
echo "📅 获取节日/节气信息..."
DATE_INFO=$(openclaw agent --to +860000000000 --message "
请告诉我：
1. 今天是什么日期（月/日）
2. 是什么节日或节气（如果有）
3. 距离下一个重要节日还有几天
4. 今天的星期几

简洁回答即可。
" 2>&1)

echo "$DATE_INFO"
echo ""

# 生成选题（结合热点）
echo "🎯 生成热点选题..."
TOPICS=$(openclaw agent --to +860000000000 --message "
你是一位精通朋友圈爆款文案的专家。

请基于以下信息生成 10 个文案选题：

【实时热点】
$HOTSEARCH

【日期信息】
$DATE_INFO

【选题方向】
工作吐槽、生活日常、情感感悟、节日热点、自嘲自黑、躺平摆烂、清醒成长

【选题要求】
1. 至少 5 个选题要结合热点
2. 至少 2 个选题要结合节日/日期
3. 其余可以是常规选题
4. 输出格式：编号 + 标题 + (热点/节日/常规)

例如：
1. 偷一句去笑死你的朋友圈 (常规)
2. 春节返程路上的打工人 (节日)
3. 看完 XX 热搜我沉默了 (热点)

请开始生成：
" 2>&1)

echo "$TOPICS" | grep -E "^[0-9]+\." | head -10
echo ""

# 选择选题（优先热点）
SELECTED=$(echo "$TOPICS" | grep -E "^[0-9]+\." | head -5)

if [ -z "$SELECTED" ]; then
  echo "❌ 生成选题失败"
  exit 1
fi

echo "✅ 选择选题:"
echo "$SELECTED"
echo ""

# 为每个选题创作文案
COUNT=0
HOT_COUNT=0
while IFS= read -r line; do
  [ -z "$line" ] && continue
  COUNT=$((COUNT + 1))
  
  # 提取选题和类型
  TOPIC=$(echo "$line" | sed 's/^[0-9]*\.//g' | sed 's/(热点)//g' | sed 's/(节日)//g' | sed 's/(常规)//g' | xargs)
  TYPE=$(echo "$line" | grep -oE '\(热点\)|\(节日\)|\(常规\)' | tr -d '()')
  
  [ -z "$TYPE" ] && TYPE="常规"
  
  echo "📝 创作文案 $COUNT: $TOPIC ($TYPE)"
  
  # 根据类型生成文案
  if [ "$TYPE" = "热点" ]; then
    CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的朋友圈文案写作高手。

请根据以下要求创作文案：

【选题】$TOPIC
【类型】热点结合
【热点参考】$HOTSEARCH
【结构】6 句式（6 条）

【写作规范】
1. 每条 20-40 字
2. 巧妙结合热点，不要生硬
3. 口语化表达，像朋友聊天
4. 情绪直接，有共鸣感
5. 最后一句是金句

【参考示例】
【帖子 1】
文字：看完热搜我沉默了，原来大家都在装，只有我是真穷。
时间：1 分钟前

【帖子 2】
文字：别人热搜挂一天，我热搜没上过，穷搜倒是天天上。
时间：2 分钟前

请开始创作：
" 2>&1)
  elif [ "$TYPE" = "节日" ]; then
    CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的朋友圈文案写作高手。

请根据以下要求创作文案：

【选题】$TOPIC
【类型】节日/日期结合
【日期信息】$DATE_INFO
【结构】6 句式（6 条）

【写作规范】
1. 每条 20-40 字
2. 结合节日/日期氛围
3. 口语化表达，像朋友聊天
4. 情绪直接，有共鸣感
5. 最后一句是金句

请开始创作：
" 2>&1)
  else
    CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的朋友圈文案写作高手。

请根据以下要求创作文案：

【选题】$TOPIC
【类型】常规选题
【结构】6 句式（6 条）
【情绪】自嘲/幽默/躺平

【写作规范】
1. 每条 20-40 字
2. 口语化表达，像朋友聊天
3. 情绪直接，有共鸣感
4. 最后一句是金句

请开始创作：
" 2>&1)
  fi

  echo "$CONTENT"
  echo ""
  
  # 保存到文件
  TIMESTAMP=$(date +%Y-%m-%dT%H-%M-%S)
  SAFE_TOPIC=$(echo "$TOPIC" | tr -d '/\:*?"<>|' | cut -c1-20)
  FILENAME="$TIMESTAMP-$SAFE_TOPIC-[$TYPE].md"
  FILEPATH="$OBSIDIAN/$FILENAME"
  
  cat > "$FILEPATH" << EOF
---
标题：$TOPIC
类型：$TYPE
阶段：初稿
风格：橘子诗
分类：生活
创建时间：$(date +%Y-%m-%d)
发布时间：
发布平台：朋友圈
标签：[$TYPE]
热点：$HOTSEARCH
---

# $TOPIC [$TYPE]

## 日期信息

$DATE_INFO

## 文案内容

$CONTENT

## 发布记录

- 发布时间：
- 阅读量：
- 点赞数：
- 评论数：

## 备注

EOF

  echo "✅ 已保存：$FILEPATH"
  echo ""
  
done <<< "$SELECTED"

echo "============================================================"
echo "✅ 今日生成完成"
echo "共生成$COUNT 条文案"
echo "============================================================"
