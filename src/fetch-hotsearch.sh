#!/bin/bash
# 多平台热点源获取脚本

set -e

echo "============================================================"
echo "📈 多平台热点源获取"
echo "============================================================"
echo ""

# 1. 微博热搜（模拟）
echo "🔴 微博热搜 TOP10..."
WEIBO_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取微博热搜榜前 10 名，包含娱乐、社会、科技等领域。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\.")
echo "$WEIBO_HOT"
echo ""

# 2. 抖音热榜（模拟）
echo "🎵 抖音热榜 TOP10..."
DOUYIN_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取抖音热榜前 10 名，包含热门挑战、BGM、话题等。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\.")
echo "$DOUYIN_HOT"
echo ""

# 3. 百度热搜（模拟）
echo "🔍 百度热搜 TOP10..."
BAIDU_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取百度热搜前 10 名，包含新闻、社会、科技等。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\.")
echo "$BAIDU_HOT"
echo ""

# 4. 知乎热榜（模拟）
echo "📖 知乎热榜 TOP10..."
ZHIHU_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取知乎热榜前 10 名，包含讨论度高、有深度的话题。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\.")
echo "$ZHIHU_HOT"
echo ""

# 5. 哔哩哔哩（模拟）
echo "📺 B 站热榜 TOP10..."
BILIBILI_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取 B 站热榜前 10 名，包含热门视频、UP 主、话题等。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\.")
echo "$BILIBILI_HOT"
echo ""

# 6. 小红书（模拟）
echo "📕 小红书热榜 TOP10..."
XIAOHONGSHU_HOT=$(openclaw agent --to +860000000000 --message "
请模拟获取小红书热榜前 10 名，包含种草、生活、美妆、穿搭等。
格式：
1. 热点话题 1
2. 热点话题 2
...
" 2>&1 | grep -E "^[0-9]+\.")
echo "$XIAOHONGSHU_HOT"
echo ""

# 合并所有热点
echo "============================================================"
echo "📊 合并热点源..."
echo "============================================================"

cat > /tmp/all_hotsearch.txt << EOF
【微博热搜】
$WEIBO_HOT

【抖音热榜】
$DOUYIN_HOT

【百度热搜】
$BAIDU_HOT

【知乎热榜】
$ZHIHU_HOT

【B 站热榜】
$BILIBILI_HOT

【小红书热榜】
$XIAOHONGSHU_HOT
EOF

echo "✅ 热点已保存到 /tmp/all_hotsearch.txt"
echo ""
echo "📋 热点摘要（前 20 条）:"
cat /tmp/all_hotsearch.txt | grep -E "^[0-9]+\." | head -20
