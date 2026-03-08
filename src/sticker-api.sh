#!/bin/bash
# 表情包 API 调用 - 根据文案关键词匹配

set -e

# 表情包 API 配置
API_BASE="http://101.35.2.25/api/img/apihzbqbbaidu.php"
API_ID="10013414"
API_KEY="140c1cdcf38b59ea16c80aee03a3a152"

# 从文案中提取表情包关键词
extract_keywords() {
  local content="$1"
  local keywords=()
  
  # 从表情包描述中提取关键词
  if echo "$content" | grep -q "命苦"; then
    keywords+=("命苦" "哭" "难过")
  fi
  if echo "$content" | grep -q "累了"; then
    keywords+=("累了" "疲惫" "困")
  fi
  if echo "$content" | grep -q "摆烂"; then
    keywords+=("摆烂" "躺平" "咸鱼")
  fi
  if echo "$content" | grep -q "破防"; then
    keywords+=("破防" "哭" "崩溃")
  fi
  if echo "$content" | grep -q "无语"; then
    keywords+=("无语" "无奈" "摊手")
  fi
  if echo "$content" | grep -q "孤独"; then
    keywords+=("孤独" "一个人" "寂寞")
  fi
  if echo "$content" | grep -q "治愈"; then
    keywords+=("治愈" "温暖" "阳光")
  fi
  if echo "$content" | grep -q "和解"; then
    keywords+=("和解" "微笑" "释然")
  fi
  if echo "$content" | grep -q "日常"; then
    keywords+=("日常" "普通" "生活")
  fi
  if echo "$content" | grep -q "硬撑"; then
    keywords+=("硬撑" "坚持" "累")
  fi
  if echo "$content" | grep -q "真实"; then
    keywords+=("真实" "扎心" "现实")
  fi
  
  # 返回第一个关键词
  echo "${keywords[0]:-无奈}"
}

# 调用表情包 API
search_sticker() {
  local keyword="$1"
  local limit="${2:-5}"
  
  echo "🔍 搜索表情包：$keyword"
  
  # 调用 API
  local response=$(curl -s -G "$API_BASE" \
    --data-urlencode "id=$API_ID" \
    --data-urlencode "key=$API_KEY" \
    --data-urlencode "words=$keyword" \
    --data-urlencode "page=1" \
    --data-urlencode "limit=$limit")
  
  # 解析响应
  local code=$(echo "$response" | jq -r '.code // 0')
  
  if [ "$code" = "200" ]; then
    echo "✅ 找到表情包"
    echo "$response" | jq -r '.res[]' | head -$limit
  else
    echo "❌ 未找到表情包 (code: $code)"
    echo "返回：$response"
  fi
}

# 处理文案文件，添加表情包 URL
process_content() {
  local filepath="$1"
  local content=$(cat "$filepath")
  
  echo "📝 处理文案：$filepath"
  echo ""
  
  # 提取所有表情包描述
  local descriptions=$(echo "$content" | grep -oP '表情包：\[\K[^\]]+' || true)
  
  if [ -z "$descriptions" ]; then
    echo "⚠️ 未找到表情包描述"
    return
  fi
  
  echo "📋 表情包描述："
  echo "$descriptions"
  echo ""
  
  # 为每个表情包搜索
  local sticker_urls=()
  while IFS= read -r desc; do
    [ -z "$desc" ] && continue
    
    # 从描述中提取关键词
    local keyword=$(extract_keywords "$desc")
    
    # 搜索表情包
    local urls=$(search_sticker "$keyword" 3)
    sticker_urls+=("$urls")
    
    echo ""
  done <<< "$descriptions"
  
  echo ""
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "✅ 表情包搜索结果"
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  # 展示结果
  local i=1
  for urls in "${sticker_urls[@]}"; do
    echo ""
    echo "表情包 $i:"
    echo "$urls"
    i=$((i + 1))
  done
}

# 主函数
main() {
  echo "============================================================"
  echo "🖼️ 表情包 API 调用工具"
  echo "============================================================"
  echo ""
  
  # 获取最新文案
  local latest=$(ls -t /root/.openclaw/workspace-wechat-publisher/obsidian/03-内容工厂/初稿区/*.md 2>/dev/null | head -1)
  
  if [ -z "$latest" ]; then
    echo "❌ 未找到文案文件"
    exit 1
  fi
  
  echo "📄 最新文案：$latest"
  echo ""
  
  # 处理文案
  process_content "$latest"
  
  echo ""
  echo "============================================================"
  echo "💡 使用说明："
  echo "1. 检查表情包是否匹配"
  echo "2. 复制 URL 到文案中"
  echo "3. 或手动选择其他表情包"
  echo "============================================================"
}

# 测试 API
test_api() {
  echo "🧪 测试表情包 API..."
  echo ""
  
  local keywords=("命苦" "累了" "摆烂" "破防" "无语")
  
  for keyword in "${keywords[@]}"; do
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "关键词：$keyword"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    search_sticker "$keyword" 3
    echo ""
  done
}

# 命令行参数
case "${1:-}" in
  "test")
    test_api
    ;;
  "file")
    if [ -n "$2" ]; then
      process_content "$2"
    else
      echo "❌ 请指定文件路径"
      exit 1
    fi
    ;;
  *)
    main
    ;;
esac
