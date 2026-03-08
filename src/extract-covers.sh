#!/bin/bash
# 从 Excel 文件提取封面 URL 并更新封面库

EXCEL1="/root/.openclaw/workspace-wechat-publisher/data/封面库 1.xlsx"
EXCEL2="/root/.openclaw/workspace-wechat-publisher/data/封面库 2.xlsx"
OUTPUT="/root/.openclaw/workspace-wechat-publisher/config/cover-library.json"

echo "📊 从 Excel 提取封面 URL..."

# 提取所有 URL（包括封面和文章链接）
COVERS=()

# 从两个 Excel 文件提取
for excel in "$EXCEL1" "$EXCEL2"; do
  if [ -f "$excel" ]; then
    echo "处理：$(basename "$excel")"
    
    # 解压并提取所有 http 链接
    urls=$(unzip -p "$excel" 2>/dev/null | grep -oP 'https?://[^"<>\s]+' | sort -u)
    
    while IFS= read -r url; do
      if [[ "$url" == *"qpic.cn"* ]] || [[ "$url" == *"mmbiz"* ]]; then
        COVERS+=("$url")
        echo "  ✅ $url"
      fi
    done <<< "$urls"
  fi
done

echo ""
echo "共提取 ${#COVERS[@]} 个封面 URL"

# 生成 JSON
if [ ${#COVERS[@]} -gt 0 ]; then
  covers_json="["
  first=true
  for url in "${COVERS[@]}"; do
    if [ "$first" = true ]; then
      first=false
    else
      covers_json+=","
    fi
    covers_json+="{\"url\":\"$url\"}"
  done
  covers_json+="]"
  
  cat > "$OUTPUT" << EOF
{
  "name": "微信公众号封面库",
  "description": "从历史文章 Excel 中提取的封面图片",
  "created": "$(date +%Y-%m-%d)",
  "source": "封面库 1.xlsx + 封面库 2.xlsx",
  "total": ${#COVERS[@]},
  "covers": $covers_json
}
EOF
  
  echo ""
  echo "✅ 封面库已更新：$OUTPUT"
  echo "   封面数量：${#COVERS[@]}"
else
  echo "❌ 未找到封面 URL"
fi