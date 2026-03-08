#!/bin/bash
# 自动发布 HTML 到微信公众号草稿箱（保持完整样式）

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
HTML_FILE="$WORKSPACE/wechat-moments-inline.html"
COVER_LIBRARY="$WORKSPACE/config/cover-library.json"

# 微信配置
APP_ID="wx2722cd65f495ce57"
APP_SECRET="af39a2d6537e2f4318a1e2fabeabeb2f"

echo "============================================================"
echo "📱 自动发布微信朋友圈到微信公众号草稿箱"
echo "============================================================"
echo ""

# 1. 获取 Access Token
echo "🔑 获取 Access Token..."
TOKEN=$(curl -s -X POST "https://api.weixin.qq.com/cgi-bin/stable_token" \
  -H "Content-Type: application/json" \
  --noproxy "*" \
  -d "{
    \"grant_type\": \"client_credential\",
    \"appid\": \"$APP_ID\",
    \"secret\": \"$APP_SECRET\"
  }" | jq -r '.access_token // empty')

if [ -z "$TOKEN" ] || [ "$TOKEN" = "null" ]; then
  echo "❌ 获取 Access Token 失败"
  exit 1
fi

echo "✅ Access Token: ${TOKEN:0:20}..."
echo ""

# 2. 随机选择封面
echo "🖼️  随机选择封面..."
TOTAL=$(cat "$COVER_LIBRARY" | jq -r '.total')
INDEX=$((RANDOM % TOTAL))
COVER_URL=$(cat "$COVER_LIBRARY" | jq -r ".covers[$INDEX].url")

echo "封面库：$TOTAL 张"
echo "随机封面：#$INDEX"
echo ""

# 3. 读取 HTML 内容并转义
echo "📄 读取 HTML 内容..."
HTML_CONTENT=$(cat "$HTML_FILE" | python3 -c '
import sys, json
content = sys.stdin.read()
# 转义特殊字符
content = content.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n").replace("\r", "").replace("\t", "\\t")
print(content)
')
echo "✅ HTML 内容已读取"
echo ""

# 4. 创建草稿
echo "📝 创建草稿..."

RESPONSE=$(curl -s -X POST \
  "https://api.weixin.qq.com/cgi-bin/draft/add?access_token=$TOKEN" \
  -H "Content-Type: application/json" \
  --noproxy "*" \
  -d "{
    \"title\": \"偷一句去吐槽你的朋友圈\",
    \"author\": \"疯子病句ヾヾ\",
    \"digest\": \"一年的成功只有：支付成功、登录成功、验证成功...\",
    \"content\": \"$HTML_CONTENT\",
    \"thumb_media_id\": \"\",
    \"show_cover_pic\": 1,
    \"need_open_comment\": 0,
    \"only_fans_can_comment\": 0
  }")

ERR_CODE=$(echo "$RESPONSE" | jq -r '.errcode // 0')

if [ "$ERR_CODE" = "0" ]; then
  MEDIA_ID=$(echo "$RESPONSE" | jq -r '.media_id')
  
  echo ""
  echo "============================================================"
  echo "✅ 发布成功！"
  echo "============================================================"
  echo ""
  echo "📊 信息："
  echo "  标题：偷一句去吐槽你的朋友圈"
  echo "  作者：疯子病句ヾヾ"
  echo "  封面：#$INDEX（从 $TOTAL 张中随机选择）"
  echo "  Media ID: $MEDIA_ID"
  echo ""
  echo "📱 查看方式："
  echo "  1. 登录微信公众平台"
  echo "  2. 进入 草稿箱"
  echo "  3. 找到文章《偷一句去吐槽你的朋友圈》"
  echo "  4. 检查格式（包含头像、昵称、表情包）"
  echo "  5. 确认无误后点击 发表"
  echo ""
else
  ERR_MSG=$(echo "$RESPONSE" | jq -r '.errmsg')
  echo ""
  echo "❌ 发布失败"
  echo "错误码：$ERR_CODE"
  echo "错误信息：$ERR_MSG"
  exit 1
fi
