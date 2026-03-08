#!/bin/bash
# AI 文案生成 - 橘子诗风格（表情包 + 真热点）

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
VAULT="$WORKSPACE/obsidian/03-内容工厂/初稿区"

echo "============================================================"
echo "🍊 橘子诗风格文案生成器 - 表情包 + 真热点版"
echo "============================================================"
echo ""

# 获取详细热点（带描述）
echo "📈 获取详细热点..."
WEIBO_HOT=$(openclaw agent --to +860000000000 --message "
请模拟微博热搜前 8 名，每条包含话题和简短描述：
1. #话题# - 描述发生了什么
2. #话题# - 描述
...
" 2>&1 | grep -E "^[0-9]+\." | head -8)

DOUYIN_HOT=$(openclaw agent --to +860000000000 --message "
请模拟抖音热榜前 8 名，每条包含挑战和描述：
1. #挑战名# - 描述怎么玩
2. #挑战名# - 描述
...
" 2>&1 | grep -E "^[0-9]+\." | head -8)

BILIBILI_HOT=$(openclaw agent --to +860000000000 --message "
请模拟 B 站热榜前 8 名，每条包含视频类型和描述：
1. [视频类型] 标题 - 描述内容
2. [类型] 标题 - 描述
...
" 2>&1 | grep -E "^[0-9]+\." | head -8)

XIAOHONGSHU_HOT=$(openclaw agent --to +860000000000 --message "
请模拟小红书热榜前 8 名，每条包含种草类型和描述：
1. [种草类型] 标题 - 描述
2. [类型] 标题 - 描述
...
" 2>&1 | grep -E "^[0-9]+\." | head -8)

DATE_INFO=$(openclaw agent --to +860000000000 --message "今天日期、星期、节日、距离下个节日几天" 2>&1)

echo "✅ 热点获取完成"
echo ""

# 生成选题（必须结合具体热点）
echo "🎯 生成热点选题..."
TOPICS=$(openclaw agent --to +860000000000 --message "
基于以下详细热点生成 10 个文案选题：

【微博】$WEIBO_HOT
【抖音】$DOUYIN_HOT
【B 站】$BILIBILI_HOT
【小红书】$XIAOHONGSHU_HOT
【日期】$DATE_INFO

【选题要求】
1. 必须结合具体热点内容（不是只蹭热点词）
2. 使用标题公式：偷一句去___你的朋友圈/___的文案/看完这个___我沉默了
3. 标注热点来源（微博/抖音/B 站/小红书/节日）

输出格式：编号 + 标题 + (来源 + 具体热点)
例如：1. 看完这个热搜我沉默了 (微博 - 明星恋情)
" 2>&1)

SELECTED=$(echo "$TOPICS" | grep -E "^[0-9]+\." | head -5)
echo "$SELECTED"
echo ""

# 创作文案
COUNT=0
while IFS= read -r line; do
  [ -z "$line" ] && continue
  COUNT=$((COUNT + 1))
  
  # 提取标题和热点信息
  TITLE=$(echo "$line" | sed 's/^[0-9]*\.//g' | sed 's/([^)]*)//g' | xargs)
  HOT_INFO=$(echo "$line" | grep -oE '\([^)]*\)' | tr -d '()')
  HOT_SOURCE=$(echo "$HOT_INFO" | cut -d'-' -f1 | xargs)
  HOT_DETAIL=$(echo "$HOT_INFO" | cut -d'-' -f2- | xargs)
  
  echo "📝 创作文案 $COUNT: $TITLE"
  echo "   热点：$HOT_SOURCE - $HOT_DETAIL"
  
  # 根据热点来源获取详细热点内容
  case "$HOT_SOURCE" in
    "微博") HOT_REF="$WEIBO_HOT" ;;
    "抖音") HOT_REF="$DOUYIN_HOT" ;;
    "B 站") HOT_REF="$BILIBILI_HOT" ;;
    "小红书") HOT_REF="$XIAOHONGSHU_HOT" ;;
    "节日") HOT_REF="$DATE_INFO" ;;
    *) HOT_REF="$WEIBO_HOT" ;;
  esac
  
  # 生成正宗橘子诗风格文案（带表情包）
  CONTENT=$(openclaw agent --to +860000000000 --message "
你是一位精通'橘子诗'风格的公众号文案写作高手。

【橘子诗风格核心要素】
1. 标题：有吸引力，使用标题公式
2. 结构：6 句式（6 段，每段 1-3 行）
3. 每句：30-50 字，一句一行
4. 编号：用带圈数字 ①②③④⑤⑥
5. 表情包：每段后面必须加表情包描述
6. 情绪：幽默/自嘲/清醒/治愈
7. 金句：最后一段必须是金句
8. 总字数：250-350 字

【选题】$TITLE
【热点来源】$HOT_SOURCE
【具体热点】$HOT_DETAIL
【热点参考】$HOT_REF

【表情包规范 - 必须遵守】
每条文案后必须加表情包描述，格式：
🖼️ 表情包：[图片描述]「表情包文字」

表情包文字要求：
- 2-4 个字
- 情绪化：命苦/累了/笑死/真实/完了/摆烂/无语/破防
- 与文案内容匹配
- 图片描述要具体（什么人物/动物/表情）

【输出格式 - 必须严格遵守】
"[标题]"

**①**
[第一句，30-50 字，结合热点$HOT_DETAIL]
🖼️ 表情包：[图片描述]「表情包文字」

**②**
[第二句，30-50 字]
🖼️ 表情包：[图片描述]「表情包文字」

**③**
[第三句，30-50 字]
🖼️ 表情包：[图片描述]「表情包文字」

**④**
[第四句，30-50 字]
🖼️ 表情包：[图片描述]「表情包文字」

**⑤**
[第五句，30-50 字]
🖼️ 表情包：[图片描述]「表情包文字」

**⑥**
[金句收尾，30-50 字]
🖼️ 表情包：[图片描述]「表情包文字」

【参考示例 - 学习这个风格】
"偷一句去笑死你的朋友圈"

**①**
一年的成功只有：支付成功 登录成功 验证成功
🖼️ 表情包：[苦瓜脸小孩]「命苦」

**②**
骂骂咧咧的干了很多活，犹犹豫豫的花了很多钱
🖼️ 表情包：[无奈摊手]「累了」

**③**
接下来的工作计划：等过年
🖼️ 表情包：[躺平的猫]「摆烂」

**④**
间歇性踌躇满志，持续性混吃等死
🖼️ 表情包：[咸鱼翻身失败]「算了」

**⑤**
小时候以为长大能拯救世界，长大后发现能拯救自己的只有外卖和快递
🖼️ 表情包：[哭泣小人]「破防」

**⑥**
别问我为什么单身，我们仙女下凡是来体验生活的
🖼️ 表情包：[仙女叉腰]「傲娇」

请开始创作（必须结合热点$HOT_DETAIL，不要出现平台名字）：
" 2>&1)

  # 保存
  TIMESTAMP=$(date +%Y-%m-%dT%H-%M-%S)
  SAFE_TITLE=$(echo "$TITLE" | tr -d '/\:*?"<>|' | cut -c1-25)
  FILENAME="$TIMESTAMP-$SAFE_TITLE.md"
  FILEPATH="$VAULT/$FILENAME"
  
  cat > "$FILEPATH" << EOF
---
标题：$TITLE
热点：$HOT_SOURCE - $HOT_DETAIL
阶段：待审核
风格：橘子诗
创建时间：$(date +%Y-%m-%d)
---

# $TITLE

## 日期信息
$DATE_INFO

## 文案内容

$CONTENT

EOF

  echo "✅ 已保存：$FILENAME"
  echo ""
  
done <<< "$SELECTED"

echo "============================================================"
echo "✅ 生成完成 - 共$COUNT 条文案"
echo "============================================================"
echo ""

# 展示最新文案
echo "📋 最新生成的文案（请审核）："
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
LATEST=$(ls -t "$VAULT"/*.md 2>/dev/null | head -1)
if [ -n "$LATEST" ]; then
  cat "$LATEST"
fi
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
