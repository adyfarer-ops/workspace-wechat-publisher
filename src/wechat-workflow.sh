#!/bin/bash
# 微信公众号发布工作流脚本

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
cd "$WORKSPACE"

echo "============================================================"
echo "📱 微信公众号发布工作流"
echo "============================================================"
echo ""

# 步骤 1: 生成文案
echo "📝 步骤 1: 生成文案..."
bash src/juzishi-moments.sh
echo ""

# 步骤 2: 选择封面
echo "🖼️ 步骤 2: 选择封面..."
COVER_URL=$(bash src/select-cover.sh 2>&1 | grep "https://" | head -1 | sed 's/.*URL: //')
echo "✅ 封面 URL: $COVER_URL"
echo ""

# 步骤 3: 获取 Access Token
echo "🔑 步骤 3: 获取 Access Token..."
APP_ID="wx2722cd65f495ce57"
APP_SECRET="af39a2d6537e2f4318a1e2fabeabeb2f"

TOKEN_RESPONSE=$(curl -s -G "https://api.weixin.qq.com/cgi-bin/token" \
  --data-urlencode "grant_type=client_credential" \
  --data-urlencode "appid=$APP_ID" \
  --data-urlencode "secret=$APP_SECRET" --noproxy "*")

ACCESS_TOKEN=$(echo "$TOKEN_RESPONSE" | jq -r '.access_token // empty')

if [ -z "$ACCESS_TOKEN" ]; then
  echo "❌ 获取 Access Token 失败"
  echo "响应：$TOKEN_RESPONSE"
  exit 1
fi

echo "✅ Access Token: ${ACCESS_TOKEN:0:20}..."
echo ""

# 步骤 4: 显示待审核文案
echo "📋 步骤 4: 待审核文案..."
LATEST_MD=$(ls -t obsidian/03-内容工厂/初稿区/*.md 2>/dev/null | head -1)

if [ -n "$LATEST_MD" ]; then
  echo "文件：$LATEST_MD"
  echo ""
  cat "$LATEST_MD" | head -50
else
  echo "❌ 未找到文案文件"
  exit 1
fi

echo ""
echo "============================================================"
echo "✅ 工作流完成（待审核）"
echo "============================================================"
echo ""
echo "📊 摘要："
echo "  文案：$(basename "$LATEST_MD")"
echo "  封面：$COVER_URL"
echo "  Access Token: ${ACCESS_TOKEN:0:20}..."
echo ""
echo "💡 下一步："
echo "  1. 在 Obsidian 中审核文案"
echo "  2. 移动到 终稿区"
echo "  3. 运行发布脚本：bash src/wechat-publish-final.sh"
echo "============================================================"
