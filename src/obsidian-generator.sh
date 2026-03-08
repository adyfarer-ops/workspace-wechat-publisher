#!/bin/bash
# AI 定时生成原创文案 - 使用 OpenClaw 内置 AI

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
OBSIDIAN="$WORKSPACE/obsidian/03-内容工厂/初稿区"

echo "============================================================"
echo "🤖 AI 定时生成原创文案 - OpenClaw + Obsidian"
echo "============================================================"
echo ""

# 生成选题
echo "🎯 生成选题..."
TOPICS=$(openclaw agent --to +860000000000 --message "
你是一位精通朋友圈爆款文案的专家。

请生成 10 个文案选题，符合以下要求：

【选题方向】
工作吐槽、生活日常、情感感悟、节日热点、自嘲自黑、躺平摆烂、清醒成长

【标题公式】
1. 偷一句去"___"你的朋友圈
2. ___的___文案
3. 你越___，他越___
4. 可以___很久的___文案
5. 句句___，句句___

【要求】
1. 每个选题要有吸引力
2. 符合橘子诗风格
3. 输出格式：编号 + 标题，例如：
1. 偷一句去笑死你的朋友圈
2. 适合周一发的发疯文案

请开始生成：
" 2>&1)

echo "$TOPICS" | grep -E "^[0-9]+\." | head -10
echo ""

# 提取选题
SELECTED=$(echo "$TOPICS" | grep -E "^[0-9]+\." | head -3)

if [ -z "$SELECTED" ]; then
  echo "❌ 生成选题失败"
  exit 1
fi

echo "✅ 选择选题:"
echo "$SELECTED"
echo ""

# 为每个选题创作文案
COUNT=0
while IFS= read -r line; do
  [ -z "$line" ] && continue
  COUNT=$((COUNT + 1))
  TOPIC=$(echo "$line" | sed 's/^[0-9]*\.//g' | xargs)
  
  echo "📝 创作文案 $COUNT: $TOPIC"
  
  # 生成文案
  CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的朋友圈文案写作高手。

请根据以下要求创作文案：

【选题】$TOPIC
【结构】6 句式（6 条）
【情绪】自嘲/幽默/躺平

【写作规范】
1. 每条 20-40 字
2. 口语化表达，像朋友聊天
3. 情绪直接，有共鸣感
4. 最后一句是金句

【输出格式】
【帖子 1】
文字：xxx
时间：1 分钟前

【帖子 2】
文字：xxx
时间：2 分钟前

...

请开始创作：
" 2>&1)

  echo "$CONTENT"
  echo ""
  
  # 保存到文件
  TIMESTAMP=$(date +%Y-%m-%dT%H-%M-%S)
  SAFE_TOPIC=$(echo "$TOPIC" | tr -d '/\:*?"<>|' | cut -c1-20)
  FILENAME="$TIMESTAMP-$SAFE_TOPIC.md"
  FILEPATH="$OBSIDIAN/$FILENAME"
  
  cat > "$FILEPATH" << EOF
---
标题：$TOPIC
阶段：初稿
风格：橘子诗
分类：生活
创建时间：$(date +%Y-%m-%d)
发布时间：
发布平台：朋友圈
标签：[自嘲]
---

# $TOPIC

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
