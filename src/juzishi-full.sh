#!/bin/bash
# 文案生成 + 表情包自动匹配 - 完整版

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
VAULT="$WORKSPACE/obsidian/03-内容工厂/初稿区"
STICKER_API="http://101.35.2.25/api/img/apihzbqbbaidu.php"
STICKER_ID="10013414"
STICKER_KEY="140c1cdcf38b59ea16c80aee03a3a152"

echo "============================================================"
echo "🍊 橘子诗文案生成器 - 带表情包自动匹配"
echo "============================================================"
echo ""

# 生成选题
echo "🎯 生成选题..."
TOPICS=$(openclaw agent --to +860000000000 --message "
生成 5 个朋友圈文案选题，纯情绪/生活主题。

【选题方向】
自嘲、躺平、清醒、治愈、吐槽、成长、单身、工作、生活

【标题公式】
1. 偷一句去"___"你的朋友圈
2. ___的___文案
3. 可以___很久的___文案
4. 句句___，句句___

输出格式：编号 + 标题
" 2>&1 | grep -E "^[0-9]+\." | head -5)

echo "$TOPICS"
echo ""

# 创作文案
COUNT=0
while IFS= read -r line; do
  [ -z "$line" ] && continue
  COUNT=$((COUNT + 1))
  
  TITLE=$(echo "$line" | sed 's/^[0-9]*\.//g' | xargs)
  
  echo "📝 创作文案 $COUNT: $TITLE"
  
  # 生成文案
  CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的朋友圈文案写作高手。

【要求】
1. 6 句式结构，用带圈数字 ①②③④⑤⑥
2. 每句 30-50 字
3. 每段后加表情包描述：🖼️ 表情包：[图片描述]「表情包文字」
4. 表情包文字：命苦/累了/摆烂/破防/无语/孤独/治愈/和解/日常/硬撑/真实
5. 金句收尾

【选题】$TITLE

【输出格式】
"[标题]"

**①**
[内容]
🖼️ 表情包：[描述]「文字」

**②**
[内容]
🖼️ 表情包：[描述]「文字」

...（共 6 段）

请开始创作：
" 2>&1)

  # 保存
  TIMESTAMP=$(date +%Y-%m-%dT%H-%M-%S)
  SAFE_TITLE=$(echo "$TITLE" | tr -d '/\:*?"<>|' | cut -c1-25)
  FILENAME="$TIMESTAMP-$SAFE_TITLE.md"
  FILEPATH="$VAULT/$FILENAME"
  
  cat > "$FILEPATH" << EOF
---
标题：$TITLE
阶段：待审核
风格：橘子诗
创建时间：$(date +%Y-%m-%d)
---

# $TITLE

$CONTENT

EOF

  echo "✅ 已保存：$FILENAME"
  echo ""
  
done <<< "$TOPICS"

echo "============================================================"
echo "✅ 生成完成 - 共$COUNT 条文案"
echo "============================================================"
echo ""

# 展示最新文案（带表情包 URL）
echo "📋 最新文案（表情包已匹配）："
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

LATEST=$(ls -t "$VAULT"/*.md 2>/dev/null | head -1)
if [ -n "$LATEST" ]; then
  cat "$LATEST"
  
  echo ""
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
  
  # 提取表情包关键词并搜索
  echo "🖼️ 表情包 URL 匹配："
  echo ""
  
  CONTENT=$(cat "$LATEST")
  
  # 提取所有表情包文字
  EMOTIONS=$(echo "$CONTENT" | grep -oP '「\K[^\"]+' | tr -d '」' || true)
  
  if [ -n "$EMOTIONS" ]; then
    i=1
    while IFS= read -r emotion; do
      [ -z "$emotion" ] && continue
      
      echo "表情包 $i: $emotion"
      
      # 调用 API
      response=$(curl -s -G "$STICKER_API" \
        --data-urlencode "id=$STICKER_ID" \
        --data-urlencode "key=$STICKER_KEY" \
        --data-urlencode "words=$emotion" \
        --data-urlencode "page=1" \
        --data-urlencode "limit=3")
      
      # 展示 URL
      echo "$response" | jq -r '.res[]' 2>/dev/null | head -3 || echo "  未找到"
      echo ""
      
      i=$((i + 1))
    done <<< "$EMOTIONS"
  fi
fi

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 使用说明："
echo "1. 检查文案内容"
echo "2. 选择合适的表情包 URL"
echo "3. 复制 URL 替换表情包描述"
echo "4. 发布到微信公众号"
echo "============================================================"
