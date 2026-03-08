#!/bin/bash
# 生成微信朋友圈 HTML（从封面库随机选择封面）

set -e

OUTPUT_FILE="${1:-/root/.openclaw/workspace-wechat-publisher/wechat-moments-auto.html}"
COVER_LIBRARY="/root/.openclaw/workspace-wechat-publisher/config/cover-library.json"
AVATAR="https://i03piccdn.sogoucdn.com/82d47f95962e87cd"
NICKNAME="疯子病句ヾヾ"

echo "========================================"
echo "📱 生成微信朋友圈 HTML（自动封面）"
echo "========================================"
echo ""

# 检查封面库
if [ ! -f "$COVER_LIBRARY" ]; then
  echo "❌ 封面库不存在：$COVER_LIBRARY"
  exit 1
fi

# 获取封面总数
TOTAL=$(cat "$COVER_LIBRARY" | jq -r '.total')
echo "封面库总数：$TOTAL 张"

# 随机选择封面
INDEX=$((RANDOM % TOTAL))
COVER_URL=$(cat "$COVER_LIBRARY" | jq -r ".covers[$INDEX].url")
echo "随机选择封面 #$INDEX:"
echo "$COVER_URL"
echo ""

# 生成 HTML
cat > "$OUTPUT_FILE" << EOF
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>朋友圈文案</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Helvetica Neue", Arial, sans-serif;
            background-color: #f5f5f5;
            padding: 20px;
            max-width: 600px;
            margin: 0 auto;
        }
        .moment {
            background: #fff;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 8px;
        }
        .moment-header {
            display: flex;
            align-items: flex-start;
            margin-bottom: 12px;
        }
        .avatar {
            width: 40px;
            height: 40px;
            border-radius: 6px;
            margin-right: 12px;
            object-fit: cover;
        }
        .nickname {
            font-size: 16px;
            color: #f5746b;
            font-weight: 500;
            margin-top: 2px;
        }
        .content {
            font-size: 16px;
            color: #333;
            line-height: 1.6;
            margin-bottom: 12px;
            padding-left: 52px;
        }
        .sticker {
            margin: 12px 0 12px 52px;
            max-width: 300px;
            border-radius: 8px;
            overflow: hidden;
        }
        .sticker img {
            width: 100%;
            display: block;
        }
        .footer {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding-top: 12px;
            margin-left: 52px;
            border-top: 1px solid #f0f0f0;
        }
        .time {
            font-size: 13px;
            color: #b2b2b2;
        }
        .menu {
            width: 32px;
            height: 32px;
            background: #f7f7f7;
            border-radius: 6px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
        }
        .menu-dots {
            display: flex;
            gap: 3px;
        }
        .menu-dots span {
            width: 4px;
            height: 4px;
            background: #666;
            border-radius: 50%;
        }
    </style>
</head>
<body>
    
    <!-- 朋友圈 ① -->
    <div class="moment">
        <div class="moment-header">
            <img src="$AVATAR" alt="头像" class="avatar">
            <div class="nickname">$NICKNAME</div>
        </div>
        <div class="content">
            一年的成功只有：支付成功、登录成功、验证成功，其他都与我无关
        </div>
        <div class="sticker">
            <img src="https://res.apihz.cn/img/bqb/88334f0055ad6a40f3ab705b737597d2.GIF" alt="命苦">
        </div>
        <div class="footer">
            <div class="time">1 分钟前</div>
            <div class="menu">
                <div class="menu-dots">
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    </div>
    
    <!-- 朋友圈 ② -->
    <div class="moment">
        <div class="moment-header">
            <img src="$AVATAR" alt="头像" class="avatar">
            <div class="nickname">$NICKNAME</div>
        </div>
        <div class="content">
            骂骂咧咧的干了很多活，犹犹豫豫的花了很多钱，这就是我的日常
        </div>
        <div class="sticker">
            <img src="https://res.apihz.cn/img/bqb/57292130939c42c382e0ae7521842186.gif" alt="日常">
        </div>
        <div class="footer">
            <div class="time">2 分钟前</div>
            <div class="menu">
                <div class="menu-dots">
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    </div>
    
    <!-- 朋友圈 ③ -->
    <div class="moment">
        <div class="moment-header">
            <img src="$AVATAR" alt="头像" class="avatar">
            <div class="nickname">$NICKNAME</div>
        </div>
        <div class="content">
            间歇性踌躇满志，持续性混吃等死，说的就是我这种人没错了
        </div>
        <div class="sticker">
            <img src="https://res.apihz.cn/img/bqb/40d7b0a97e5ff5192e981cc50f66f5eb.gif" alt="摆烂">
        </div>
        <div class="footer">
            <div class="time">3 分钟前</div>
            <div class="menu">
                <div class="menu-dots">
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    </div>
    
    <!-- 朋友圈 ④ -->
    <div class="moment">
        <div class="moment-header">
            <img src="$AVATAR" alt="头像" class="avatar">
            <div class="nickname">$NICKNAME</div>
        </div>
        <div class="content">
            同事问我周末过得怎么样，我说忘了，只记得周一来得特别快
        </div>
        <div class="sticker">
            <img src="https://res.apihz.cn/img/bqb/10c567e2fbcfb636441103b827627d27.gif" alt="无语">
        </div>
        <div class="footer">
            <div class="time">4 分钟前</div>
            <div class="menu">
                <div class="menu-dots">
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    </div>
    
    <!-- 朋友圈 ⑤ -->
    <div class="moment">
        <div class="moment-header">
            <img src="$AVATAR" alt="头像" class="avatar">
            <div class="nickname">$NICKNAME</div>
        </div>
        <div class="content">
            小时候以为长大能拯救世界，长大后发现能拯救自己的只有外卖
        </div>
        <div class="sticker">
            <img src="https://res.apihz.cn/img/bqb/88334f0055ad6a40f3ab705b737597d2.GIF" alt="累了">
        </div>
        <div class="footer">
            <div class="time">5 分钟前</div>
            <div class="menu">
                <div class="menu-dots">
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    </div>
    
    <!-- 朋友圈 ⑥ -->
    <div class="moment">
        <div class="moment-header">
            <img src="$AVATAR" alt="头像" class="avatar">
            <div class="nickname">$NICKNAME</div>
        </div>
        <div class="content">
            生活很难，但你也不简单，熬过了那么多天，你比想象中更强大
        </div>
        <div class="sticker">
            <img src="https://res.apihz.cn/img/bqb/57292130939c42c382e0ae7521842186.gif" alt="和解">
        </div>
        <div class="footer">
            <div class="time">6 分钟前</div>
            <div class="menu">
                <div class="menu-dots">
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    </div>
    
</body>
</html>
EOF

echo ""
echo "✅ HTML 已生成：$OUTPUT_FILE"
echo ""
echo "📊 信息："
echo "  封面库：$TOTAL 张"
echo "  随机封面：#$INDEX"
echo "  封面 URL: $COVER_URL"
echo ""
echo "🚀 使用方法："
echo "  1. 在浏览器中打开预览"
echo "  2. 复制 HTML 到微信公众号编辑器"
echo ""
echo "🔗 预览链接："
echo "  file://$OUTPUT_FILE"
echo ""