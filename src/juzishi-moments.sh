#!/bin/bash
# 橘子诗风格 - 朋友圈真实发布格式（优化版）

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
VAULT="$WORKSPACE/obsidian/03-内容工厂/初稿区"

# 表情包 API 配置
BAIDU_API="http://101.35.2.25/api/img/apihzbqb.php"
BAIDU_ID="10013414"
BAIDU_KEY="140c1cdcf38b59ea16c80aee03a3a152"

# 备选 API
SOUGOU_API="http://101.35.2.25/api/img/apihzbqbsougou.php"



# 检查图片是否有水印
check_watermark() {
  local url="$1"
  local size=$(curl -sI "$url" 2>/dev/null | grep -i "content-length" | awk '{print $2}' | tr -d '\r')
  if [ -n "$size" ] && [ "$size" -lt 10240 ]; then
    return 1
  fi
  return 0
}

# 获取表情包（单一关键词，优先 GIF）
get_sticker() {
  local keyword="$1"
  
  echo "🔍 搜索表情包：$keyword"
  
  # 调用百度 API（主要）
  local response=$(curl -s -G "$BAIDU_API" \
    --data-urlencode "id=$BAIDU_ID" \
    --data-urlencode "key=$BAIDU_KEY" \
    --data-urlencode "type=1" \
    --data-urlencode "words=$keyword" \
    --data-urlencode "limit=10" 2>/dev/null)
  
  # 解析所有图片 URL
  local urls=$(echo "$response" | jq -r '.res[]' 2>/dev/null)
  
  if [ -z "$urls" ]; then
    echo "  ⚠️ 百度 API 无结果，尝试备选 API..."
    # 备选：搜狗 API
    response=$(curl -s -G "$SOUGOU_API" \
      --data-urlencode "id=$BAIDU_ID" \
      --data-urlencode "key=$BAIDU_KEY" \
      --data-urlencode "words=$keyword" \
      --data-urlencode "limit=10" 2>/dev/null)
    urls=$(echo "$response" | jq -r '.res[]' 2>/dev/null)
  fi
  
  if [ -z "$urls" ]; then
    echo "  ❌ 未找到表情包"
    return 1
  fi
  
  # 优先选择 GIF 动图
  local gif_url=$(echo "$urls" | grep -i "\.gif$" | head -1)
  if [ -n "$gif_url" ]; then
    if check_watermark "$gif_url"; then
      echo "  ✅ 找到 GIF：$gif_url"
      echo "$gif_url"
      return 0
    fi
  fi
  
  # 没有 GIF，选择 JPG
  local jpg_url=$(echo "$urls" | grep -i "\.jpg$" | head -1)
  if [ -n "$jpg_url" ]; then
    if check_watermark "$jpg_url"; then
      echo "  ✅ 找到 JPG：$jpg_url"
      echo "$jpg_url"
      return 0
    fi
  fi
  
  echo "  ❌ 未找到合适的表情包"
  return 1
}

echo "============================================================"
echo "🍊 橘子诗风格 - 朋友圈真实发布格式（优化版）"
echo "============================================================"
echo ""

# 生成选题
echo "🎯 生成选题..."
TOPIC=$(openclaw agent --to +860000000000 --message "
生成 1 个朋友圈文案选题。
【选题方向】自嘲、躺平、清醒、治愈、吐槽
【标题公式】偷一句去___你的朋友圈/___的___文案
输出：只要标题
" 2>&1 | tail -1)

echo "选题：$TOPIC"
echo ""

# 随机生成条数（6-10 条）
POST_COUNT=$((RANDOM % 5 + 6))

# 创作文案
echo "📝 创作文案..."
CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的朋友圈文案写作高手。

【重要】输出格式必须严格按照真实朋友圈格式：

每条朋友圈包含：
1. 文字（20-40 字，1-2 句）
2. 表情包关键词（2-4 字，只能使用：命苦/累了/摆烂/无语/孤独/治愈/和解/日常/硬撑/真实/笑死/算了/躺平/等过年）
3. 时间戳（1 分钟前、2 分钟前...递增）

【选题】$TOPIC
【条数】$POST_COUNT 条朋友圈（6-10 条之间）
【情绪】自嘲/幽默/躺平

【输出格式】
---
朋友圈 1
文字：[20-40 字]
表情包关键词：[2-4 字]
时间：1 分钟前

朋友圈 2
文字：[20-40 字]
表情包关键词：[2-4 字]
时间：2 分钟前

...（共$POST_COUNT 条）
---

请开始创作：
" 2>&1)

# 保存文案
TIMESTAMP=$(date +%Y-%m-%dT%H-%M-%S)
SAFE_TOPIC=$(echo "$TOPIC" | tr -d '/\:*?"<>|' | cut -c1-20)
FILENAME="$TIMESTAMP-$SAFE_TOPIC.md"
FILEPATH="$VAULT/$FILENAME"

cat > "$FILEPATH" << EOF
---
标题：$TOPIC
阶段：待审核
风格：橘子诗
创建时间：$(date +%Y-%m-%d)
---

# $TOPIC

$CONTENT

EOF

echo "✅ 已保存：$FILENAME"
echo ""

# 展示朋友圈格式
echo "============================================================"
echo "📱 朋友圈发布预览"
echo "============================================================"
echo ""

POST_NUM=1
while IFS= read -r line; do
  if [[ "$line" =~ ^朋友圈 ]]; then
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "👤 疯子病句ヾヾ"
    echo ""
  elif [[ "$line" =~ ^文字： ]]; then
    TEXT=$(echo "$line" | sed 's/文字：//g' | xargs)
    echo "$TEXT"
    echo ""
  elif [[ "$line" =~ ^表情包关键词： ]]; then
    KEYWORD=$(echo "$line" | sed 's/表情包关键词：//g' | xargs)
    
    # 获取表情包（优先 GIF，检查水印）
    IMG_URL=$(get_sticker "$KEYWORD" | tail -1)
    
    if [[ "$IMG_URL" == http* ]]; then
      echo ""
      echo "🖼️ 表情包:"
      echo "$IMG_URL"
      echo ""
    else
      echo "❌ 未找到表情包"
    fi
  elif [[ "$line" =~ ^时间： ]]; then
    TIME=$(echo "$line" | sed 's/时间：//g' | xargs)
    echo "$TIME                    ••"
    echo ""
    POST_NUM=$((POST_NUM + 1))
  fi
done <<< "$CONTENT"

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 发布说明："
echo "1. 每条朋友圈独立发布"
echo "2. 文字 + 图片一起复制"
echo "3. 时间间隔 1 分钟发布"
echo "============================================================"
