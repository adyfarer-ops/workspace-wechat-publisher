#!/bin/bash
# 微信公众号发布配置脚本

set -e

echo "============================================================"
echo "📱 微信公众号发布配置"
echo "============================================================"
echo ""

# 1. 检查 wenyan-cli
echo "📦 检查 wenyan-cli..."
if command -v wenyan &> /dev/null; then
  echo "✅ wenyan-cli 已安装"
  wenyan --version
else
  echo "❌ wenyan-cli 未安装"
  echo "正在安装..."
  npm install -g @wenyan-md/cli
  echo "✅ wenyan-cli 安装完成"
fi

echo ""

# 2. 配置环境变量
echo "⚙️  配置环境变量..."

WECHAT_APP_ID="wx2722cd65f495ce57"
WECHAT_APP_SECRET="af39a2d6537e2f4318a1e2fabeabeb2f"

# 添加到 ~/.bashrc
if ! grep -q "WECHAT_APP_ID" ~/.bashrc 2>/dev/null; then
  echo "" >> ~/.bashrc
  echo "# 微信公众号配置" >> ~/.bashrc
  echo "export WECHAT_APP_ID=$WECHAT_APP_ID" >> ~/.bashrc
  echo "export WECHAT_APP_SECRET=$WECHAT_APP_SECRET" >> ~/.bashrc
  echo "✅ 环境变量已添加到 ~/.bashrc"
else
  echo "✅ 环境变量已存在"
fi

# 添加到 TOOLS.md
TOOLS_MD="$HOME/.openclaw/workspace/TOOLS.md"
if [ -f "$TOOLS_MD" ]; then
  if ! grep -q "WECHAT_APP_ID" "$TOOLS_MD" 2>/dev/null; then
    echo "" >> "$TOOLS_MD"
    echo "# 微信公众号配置" >> "$TOOLS_MD"
    echo "export WECHAT_APP_ID=$WECHAT_APP_ID" >> "$TOOLS_MD"
    echo "export WECHAT_APP_SECRET=$WECHAT_APP_SECRET" >> "$TOOLS_MD"
    echo "✅ TOOLS.md 已更新"
  else
    echo "✅ TOOLS.md 已配置"
  fi
else
  echo "⚠️  TOOLS.md 不存在，跳过"
fi

echo ""

# 3. IP 白名单提醒
echo "🌐 IP 白名单配置提醒"
echo ""
echo "需要在微信公众平台后台添加以下 IP 到白名单："
echo "  - 118.25.1.87（服务器公网 IP）"
echo "  - 183.179.43.252（实际出口 IP）"
echo ""
echo "配置方法："
echo "  1. 登录微信公众平台"
echo "  2. 进入 设置与开发 → IP 白名单"
echo "  3. 添加上述 IP"
echo ""

# 4. 使环境变量生效
source ~/.bashrc

# 5. 测试配置
echo "🧪 测试配置..."
echo "WECHAT_APP_ID: $WECHAT_APP_ID"
echo "WECHAT_APP_SECRET: ${WECHAT_APP_SECRET:0:10}..."

echo ""
echo "============================================================"
echo "✅ 配置完成！"
echo "============================================================"
echo ""
echo "📝 使用方法："
echo ""
echo "方式 1: 使用发布脚本"
echo "  cd ~/.openclaw/workspace/skills/wechat-publisher"
echo "  ./scripts/publish.sh /path/to/article.md"
echo ""
echo "方式 2: 使用 OpenClaw 指令"
echo '  "帮我发布这篇文章到微信公众号：/path/to/article.md"'
echo ""
echo "📖 详细文档："
echo "  cat /root/.openclaw/workspace-wechat-publisher/docs/wechat-publish-guide.md"
echo ""
echo "⚠️  注意事项："
echo "  1. Markdown 文件必须包含 frontmatter（title 和 cover 必填）"
echo "  2. 图片会自动上传到微信图床"
echo "  3. 文章先发布到草稿箱，检查后可正式发布"
echo "============================================================"
