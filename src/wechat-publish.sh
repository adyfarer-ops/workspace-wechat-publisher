#!/bin/bash
# 微信公众号发布脚本

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
CONFIG_FILE="$WORKSPACE/config/wechat.json"

# 读取配置
APP_ID=$(cat "$CONFIG_FILE" | jq -r '.wechat.appId')
APP_SECRET=$(cat "$CONFIG_FILE" | jq -r '.wechat.appSecret')

echo "============================================================"
echo "📱 微信公众号发布工具"
echo "============================================================"
echo ""
echo "AppID: $APP_ID"
echo ""

# 获取 Access Token
echo "🔑 获取 Access Token..."
TOKEN_RESPONSE=$(curl -s --noproxy "*" -G "https://api.weixin.qq.com/cgi-bin/token" \
  --data-urlencode "grant_type=client_credential" \
  --data-urlencode "appid=$APP_ID" \
  --data-urlencode "secret=$APP_SECRET")

ACCESS_TOKEN=$(echo "$TOKEN_RESPONSE" | jq -r '.access_token // empty')

if [ -z "$ACCESS_TOKEN" ]; then
  echo "❌ 获取 Access Token 失败"
  echo "响应：$TOKEN_RESPONSE"
  exit 1
fi

echo "✅ Access Token: ${ACCESS_TOKEN:0:20}..."
echo ""

# 检查素材管理权限
echo "📋 检查素材管理权限..."
MEDIA_RESPONSE=$(curl -s --noproxy "*" -G "https://api.weixin.qq.com/cgi-bin/material/get_materialcount" \
  --data-urlencode "access_token=$ACCESS_TOKEN")

echo "素材统计：$MEDIA_RESPONSE"
echo ""

# 列出最新文案
echo "📝 最新文案："
LATEST_MD=$(ls -t "$WORKSPACE/obsidian/03-内容工厂/初稿区"/*.md 2>/dev/null | head -1)

if [ -n "$LATEST_MD" ]; then
  echo "文件：$LATEST_MD"
  echo ""
  cat "$LATEST_MD"
else
  echo "❌ 未找到文案文件"
  exit 1
fi

echo ""
echo "============================================================"
echo "💡 下一步操作："
echo "1. 检查文案内容是否正确"
echo "2. 下载表情包图片到本地"
echo "3. 上传到微信素材库"
echo "4. 创建图文消息"
echo "5. 发布或定时群发"
echo "============================================================"
