#!/bin/bash
# 使用 stable_token 接口发布到微信公众号

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
MD_FILE="$WORKSPACE/publish-html-final.md"

# 微信配置
APP_ID="wx2722cd65f495ce57"
APP_SECRET="af39a2d6537e2f4318a1e2fabeabeb2f"

echo "========================================"
echo "📱 发布 HTML 到微信公众号（stable_token）"
echo "========================================"
echo ""

# 1. 使用 stable_token 接口获取 Token
echo "🔑 获取 Access Token（stable_token 接口）..."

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

# 2. 读取 Markdown 内容
echo "📄 读取 Markdown 内容..."
MD_CONTENT=$(cat "$MD_FILE")
echo "✅ Markdown 内容已读取"
echo ""

# 3. 创建草稿
echo "📝 创建草稿..."

# 提取标题和内容
TITLE=$(echo "$MD_CONTENT" | grep "^title:" | sed 's/title: //')
CONTENT=$(echo "$MD_CONTENT" | sed '1,/^---/d')

RESPONSE=$(curl -s -X POST \
  "https://api.weixin.qq.com/cgi-bin/draft/add?access_token=$TOKEN" \
  -H "Content-Type: application/json" \
  --noproxy "*" \
  -d "{
    \"title\": \"$TITLE\",
    \"author\": \"疯子病句ヾヾ\",
    \"digest\": \"一年的成功只有：支付成功、登录成功、验证成功...\",
    \"content\": $(echo "$CONTENT" | jq -Rs '.'),
    \"thumb_media_id\": \"\",
    \"show_cover_pic\": 1,
    \"need_open_comment\": 0,
    \"only_fans_can_comment\": 0
  }")

echo "响应：$RESPONSE"

# 4. 检查结果
ERR_CODE=$(echo "$RESPONSE" | jq -r '.errcode // 0')

if [ "$ERR_CODE" = "0" ]; then
  MEDIA_ID=$(echo "$RESPONSE" | jq -r '.media_id')
  echo ""
  echo "========================================"
  echo "✅ 发布成功！"
  echo "========================================"
  echo ""
  echo "📊 信息："
  echo "  标题：偷一句去吐槽你的朋友圈"
  echo "  作者：疯子病句ヾヾ"
  echo "  Media ID: $MEDIA_ID"
  echo ""
  echo "📱 查看方式："
  echo "  1. 登录微信公众平台"
  echo "  2. 进入 草稿箱"
  echo "  3. 找到文章《偷一句去吐槽你的朋友圈》"
  echo "  4. 检查后点击 发表"
  echo ""
else
  ERR_MSG=$(echo "$RESPONSE" | jq -r '.errmsg')
  echo ""
  echo "❌ 发布失败"
  echo "错误码：$ERR_CODE"
  echo "错误信息：$ERR_MSG"
  exit 1
fi
