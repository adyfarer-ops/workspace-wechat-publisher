#!/bin/bash
# AI 定时生成原创文案 - 微信公众号版（带反馈）

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
VAULT="$WORKSPACE/obsidian/03-内容工厂/初稿区"
PUBLISHED="$WORKSPACE/obsidian/04-已发布归档/公众号"

echo "============================================================"
echo "🔥 AI 多平台热点文案生成器 - 微信公众号版"
echo "============================================================"
echo ""

# 获取多平台热点
echo "📈 获取多平台热点源..."

WEIBO_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取微博热搜榜前 10 名，包含娱乐、社会、科技等领域。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\." | head -10)

DOUYIN_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取抖音热榜前 10 名，包含热门挑战、BGM、话题等。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\." | head -10)

BILIBILI_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取 B 站热榜前 10 名，包含热门视频、UP 主、动画、游戏等。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\." | head -10)

XIAOHONGSHU_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取小红书热榜前 10 名，包含种草、生活、美妆、穿搭、美食等。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\." | head -10)

DATE_INFO=$(openclaw agent --to +860000000000 --message "
请告诉我：
1. 今天是什么日期（月/日）
2. 是什么节日或节气（如果有）
3. 距离下一个重要节日还有几天
4. 今天的星期几

简洁回答即可。
" 2>&1)

echo "✅ 热点源获取完成"
echo ""

# 生成选题
echo "🎯 生成热点选题..."
TOPICS=$(openclaw agent --to +860000000000 --message "
你是一位精通朋友圈爆款文案的专家。

请基于以下信息生成 15 个文案选题：

【多平台热点】
【微博】$WEIBO_HOT
【抖音】$DOUYIN_HOT
【B 站】$BILIBILI_HOT
【小红书】$XIAOHONGSHU_HOT

【日期信息】
$DATE_INFO

【选题方向】
工作吐槽、生活日常、情感感悟、节日热点、自嘲自黑、躺平摆烂、清醒成长

【选题要求】
1. 至少 10 个选题要结合热点（标注来源：微博/抖音/B 站/小红书/节日/常规）
2. 至少 3 个选题要结合节日/日期
3. 其余可以是常规选题
4. 输出格式：编号 + 标题 + (来源)

请开始生成：
" 2>&1)

SELECTED=$(echo "$TOPICS" | grep -E "^[0-9]+\." | head -5)

echo "$SELECTED"
echo ""

# 为每个选题创作文案
COUNT=0
while IFS= read -r line; do
  [ -z "$line" ] && continue
  COUNT=$((COUNT + 1))
  
  TOPIC=$(echo "$line" | sed 's/^[0-9]*\.//g' | sed 's/(微博)//g' | sed 's/(抖音)//g' | sed 's/(B 站)//g' | sed 's/(小红书)//g' | sed 's/(节日)//g' | sed 's/(常规)//g' | xargs)
  TYPE=$(echo "$line" | grep -oE '\(微博\)|\(抖音\)|\(B 站\)|\(小红书\)|\(节日\)|\(常规\)' | tr -d '()')
  [ -z "$TYPE" ] && TYPE="常规"
  
  echo "📝 创作文案 $COUNT: $TOPIC ($TYPE)"
  
  case "$TYPE" in
    "微博") HOT_REF="$WEIBO_HOT" ;;
    "抖音") HOT_REF="$DOUYIN_HOT" ;;
    "B 站") HOT_REF="$BILIBILI_HOT" ;;
    "小红书") HOT_REF="$XIAOHONGSHU_HOT" ;;
    "节日") HOT_REF="$DATE_INFO" ;;
    *) HOT_REF="综合热点" ;;
  esac
  
  # 创作文案（微信公众号格式）
  CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的微信公众号文案写作高手。

请根据以下要求创作文案：

【选题】$TOPIC
【类型】$TYPE
【热点参考】$HOT_REF
【结构】6 句式（6 条）

【重要要求】
1. 文案中不要出现任何平台名字（微博/抖音/B 站/小红书等）
2. 用'热搜/热榜/火了/刷屏'等通用词代替
3. 每条 20-50 字
4. 巧妙结合热点，不要生硬
5. 口语化表达，像朋友聊天
6. 情绪直接，有共鸣感
7. 最后一句是金句
8. 输出格式严格按照：

【帖子 1】
文字：xxx

【帖子 2】
文字：xxx

...

请开始创作：
" 2>&1)

  # 保存到文件
  TIMESTAMP=$(date +%Y-%m-%dT%H-%M-%S)
  SAFE_TOPIC=$(echo "$TOPIC" | tr -d '/\:*?"<>|' | cut -c1-20)
  FILENAME="$TIMESTAMP-$SAFE_TOPIC-[$TYPE].md"
  FILEPATH="$VAULT/$FILENAME"
  
  cat > "$FILEPATH" << EOF
---
标题：$TOPIC
类型：$TYPE
阶段：待审核
风格：橘子诗
分类：生活
创建时间：$(date +%Y-%m-%d)
发布时间：
发布平台：微信公众号
标签：[$TYPE]
---

# $TOPIC

## 日期信息
$DATE_INFO

## 文案内容

$CONTENT

## 发布记录
- 发布时间：
- 阅读量：
- 点赞数：
- 在看数：

EOF

  echo "✅ 已保存：$FILENAME"
  echo ""
  
done <<< "$SELECTED"

echo "============================================================"
echo "✅ 今日生成完成 - 共$COUNT 条文案"
echo "============================================================"
echo ""

# 展示生成的文案（供审核）
echo "📋 生成的文案预览（请审核）："
echo "============================================================"
echo ""

for file in $(ls -t "$VAULT"/*.md 2>/dev/null | head -$COUNT); do
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  cat "$file"
  echo ""
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo ""
done

echo "============================================================"
echo "💡 使用说明："
echo "1. 检查文案结构和风格是否符合微信公众号要求"
echo "2. 如需修改，直接编辑对应 .md 文件"
echo "3. 审核通过后，状态改为'已发布'并移动到归档"
echo "============================================================"
