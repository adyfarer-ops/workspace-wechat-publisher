#!/bin/bash
# 从封面库随机选择一张图片

COVER_LIBRARY="/root/.openclaw/workspace-wechat-publisher/config/cover-library.json"

# 检查封面库是否存在
if [ ! -f "$COVER_LIBRARY" ]; then
  echo "❌ 封面库不存在：$COVER_LIBRARY"
  exit 1
fi

# 获取封面总数
TOTAL=$(cat "$COVER_LIBRARY" | jq -r '.total')

if [ "$TOTAL" -eq 0 ]; then
  echo "❌ 封面库为空"
  exit 1
fi

# 随机选择一个索引
INDEX=$((RANDOM % TOTAL))

# 获取封面信息
URL=$(cat "$COVER_LIBRARY" | jq -r ".covers[$INDEX].url")

echo "🎲 随机选择封面："
echo "  URL: $URL"
echo ""
echo "✅ 封面库总数：$TOTAL 张"

# 输出 JSON 格式（供其他脚本使用）
echo "{\"url\":\"$URL\"}" | jq -c '.'
