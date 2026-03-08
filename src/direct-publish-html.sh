#!/bin/bash
# 直接发布微信朋友圈样式 HTML 到微信公众号

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
HTML_FILE="$WORKSPACE/wechat-moments-inline.html"
COVER_LIBRARY="$WORKSPACE/config/cover-library.json"

# 微信配置
export WECHAT_APP_ID="wx2722cd65f495ce57"
export WECHAT_APP_SECRET="af39a2d6537e2f4318a1e2fabeabeb2f"

echo "========================================"
echo "📱 直接发布微信朋友圈 HTML 到公众号"
echo "========================================"
echo ""

# 1. 获取 Access Token
echo "🔑 获取 Access Token..."
TOKEN_RESPONSE=$(curl -s -G "https://api.weixin.qq.com/cgi-bin/token" \
  --data-urlencode "grant_type=client_credential" \
  --data-urlencode "appid=$WECHAT_APP_ID" \
  --data-urlencode "secret=$WECHAT_APP_SECRET" --noproxy "*")

ACCESS_TOKEN=$(echo "$TOKEN_RESPONSE" | jq -r '.access_token // empty')

if [ -z "$ACCESS_TOKEN" ]; then
  echo "❌ 获取 Access Token 失败"
  exit 1
fi

echo "✅ Access Token: ${ACCESS_TOKEN:0:20}..."
echo ""

# 2. 随机选择封面
echo "🖼️  随机选择封面..."
TOTAL=$(cat "$COVER_LIBRARY" | jq -r '.total')
INDEX=$((RANDOM % TOTAL))
COVER_URL=$(cat "$COVER_LIBRARY" | jq -r ".covers[$INDEX].url")
echo "封面库：$TOTAL 张"
echo "随机封面：#$INDEX"
echo ""

# 3. 读取 HTML 内容
echo "📄 读取 HTML 内容..."
HTML_CONTENT=$(cat "$HTML_FILE")
echo "✅ HTML 内容已读取"
echo ""

# 4. 创建草稿
echo "📝 创建草稿..."

# 构建 JSON
JSON_DATA=$(jq -n \
  --arg title "偷一句去吐槽你的朋友圈" \
  --arg author "疯子病句ヾヾ" \
  --arg digest "一年的成功只有：支付成功、登录成功、验证成功..." \
  --arg content "$HTML_CONTENT" \
  --arg thumb "" \
  '{
    "title": $title,
    "author": $author,
    "digest": $digest,
    "content": $content,
    "thumb_media_id": $thumb,
    "show_cover_pic": 1,
    "need_open_comment": 0,
    "only_fans_can_comment": 0
  }')

# 创建草稿
DRAFT_RESPONSE=$(curl -s -X POST \
  "https://api.weixin.qq.com/cgi-bin/draft/add?access_token=$ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "$JSON_DATA")

echo "响应：$DRAFT_RESPONSE"

# 检查是否成功
if echo "$DRAFT_RESPONSE" | jq -e '.media_id' > /dev/null 2>&1; then
  MEDIA_ID=$(echo "$DRAFT_RESPONSE" | jq -r '.media_id')
  echo ""
  echo "========================================"
  echo "✅ 发布成功！"
  echo "========================================"
  echo ""
  echo "📊 信息："
  echo "  标题：偷一句去吐槽你的朋友圈"
  echo "  作者：疯子病句ヾヾ"
  echo "  封面：#$INDEX（从 479 张中随机选择）"
  echo "  Media ID: $MEDIA_ID"
  echo ""
  echo "📱 查看方式："
  echo "  1. 登录微信公众平台"
  echo "  2. 进入 草稿箱"
  echo "  3. 找到文章《偷一句去吐槽你的朋友圈》"
  echo "  4. 检查后点击 发表"
  echo ""
else
  echo ""
  echo "❌ 发布失败"
  echo "错误信息：$DRAFT_RESPONSE"
  exit 1
fi
