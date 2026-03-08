#!/bin/bash
# 发布微信朋友圈样式 HTML 到微信公众号（使用 wenyan）

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
HTML_FILE="$WORKSPACE/wechat-moments-inline.html"
COVER_LIBRARY="$WORKSPACE/config/cover-library.json"
OUTPUT_MD="$WORKSPACE/publish-html-auto.md"

# 微信配置
export WECHAT_APP_ID="wx2722cd65f495ce57"
export WECHAT_APP_SECRET="af39a2d6537e2f4318a1e2fabeabeb2f"

echo "========================================"
echo "📱 发布微信朋友圈 HTML 到公众号"
echo "========================================"
echo ""

# 1. 随机选择封面
echo "🖼️  随机选择封面..."
TOTAL=$(cat "$COVER_LIBRARY" | jq -r '.total')
INDEX=$((RANDOM % TOTAL))
COVER_URL=$(cat "$COVER_LIBRARY" | jq -r ".covers[$INDEX].url")
echo "封面库：$TOTAL 张"
echo "随机封面：#$INDEX"
echo "$COVER_URL"
echo ""

# 2. 创建 Markdown（包含 HTML 内容）
echo "📝 创建 Markdown..."

cat > "$OUTPUT_MD" << EOF
---
title: 偷一句去吐槽你的朋友圈
cover: $COVER_URL
---

$(cat "$HTML_FILE")
EOF

echo "✅ Markdown 已创建：$OUTPUT_MD"
echo ""

# 3. 发布
echo "🚀 发布到微信公众号..."
cat "$OUTPUT_MD" | wenyan publish 2>&1

echo ""
echo "========================================"
echo "✅ 发布完成！"
echo "========================================"
echo ""
echo "📱 查看方式："
echo "  1. 登录微信公众平台"
echo "  2. 进入 草稿箱"
echo "  3. 找到文章《偷一句去吐槽你的朋友圈》"
echo "  4. 检查后点击 发表"
echo ""
