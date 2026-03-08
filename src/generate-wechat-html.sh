#!/bin/bash
# 生成微信公众号 HTML 文章（带表情包）

set -e

OUTPUT_FILE="${1:-/root/.openclaw/workspace-wechat-publisher/output.html}"
TITLE="${2:-偷一句去吐槽你的朋友圈}"
AUTHOR="${3:-疯子病句ヾヾ}"

echo "========================================"
echo "📱 生成微信公众号 HTML 文章"
echo "========================================"
echo ""
echo "标题：$TITLE"
echo "作者：$AUTHOR"
echo "输出：$OUTPUT_FILE"
echo ""

# 生成 HTML
cat > "$OUTPUT_FILE" << EOF
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>$TITLE</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Helvetica Neue", Arial, sans-serif;
            line-height: 1.75;
            font-size: 16px;
            color: #333;
            background-color: #f5f5f5;
            padding: 20px;
        }
        .container {
            max-width: 677px;
            margin: 0 auto;
            background: #fff;
            padding: 30px;
            border-radius: 8px;
        }
        .header {
            text-align: center;
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 1px solid #eee;
        }
        .title {
            font-size: 22px;
            font-weight: 600;
            color: #333;
            margin-bottom: 10px;
        }
        .meta {
            font-size: 14px;
            color: #999;
        }
        .moment {
            margin-bottom: 40px;
            padding: 20px;
            background: #fafafa;
            border-radius: 8px;
        }
        .moment-number {
            display: inline-block;
            width: 30px;
            height: 30px;
            line-height: 30px;
            text-align: center;
            background: #ff6b6b;
            color: #fff;
            border-radius: 50%;
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 15px;
        }
        .text {
            font-size: 16px;
            color: #333;
            line-height: 1.8;
            margin-bottom: 20px;
            padding: 15px;
            background: #fff;
            border-radius: 8px;
            border-left: 4px solid #ff6b6b;
        }
        .sticker {
            text-align: center;
            margin: 20px 0;
        }
        .sticker img {
            max-width: 100%;
            max-height: 300px;
            border-radius: 8px;
        }
        .time {
            text-align: right;
            font-size: 13px;
            color: #999;
            margin-top: 15px;
        }
        .footer {
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            color: #999;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1 class="title">$TITLE</h1>
            <div class="meta">
                <span>作者：$AUTHOR</span> | 
                <span>发布时间：$(date +%Y-%m-%d)</span>
            </div>
        </div>
        
        <!-- 朋友圈内容 -->
        <div class="moment">
            <div class="moment-number">①</div>
            <div class="text">一年的成功只有：支付成功、登录成功、验证成功，其他都与我无关</div>
            <div class="sticker">
                <img src="https://res.apihz.cn/img/bqb/88334f0055ad6a40f3ab705b737597d2.GIF" alt="命苦">
            </div>
            <div class="time">1 分钟前</div>
        </div>
        
        <div class="moment">
            <div class="moment-number">②</div>
            <div class="text">骂骂咧咧的干了很多活，犹犹豫豫的花了很多钱，这就是我的日常</div>
            <div class="sticker">
                <img src="https://res.apihz.cn/img/bqb/57292130939c42c382e0ae7521842186.gif" alt="日常">
            </div>
            <div class="time">2 分钟前</div>
        </div>
        
        <div class="moment">
            <div class="moment-number">③</div>
            <div class="text">间歇性踌躇满志，持续性混吃等死，说的就是我这种人没错了</div>
            <div class="sticker">
                <img src="https://res.apihz.cn/img/bqb/40d7b0a97e5ff5192e981cc50f66f5eb.gif" alt="摆烂">
            </div>
            <div class="time">3 分钟前</div>
        </div>
        
        <div class="moment">
            <div class="moment-number">④</div>
            <div class="text">同事问我周末过得怎么样，我说忘了，只记得周一来得特别快</div>
            <div class="sticker">
                <img src="https://res.apihz.cn/img/bqb/10c567e2fbcfb636441103b827627d27.gif" alt="无语">
            </div>
            <div class="time">4 分钟前</div>
        </div>
        
        <div class="moment">
            <div class="moment-number">⑤</div>
            <div class="text">小时候以为长大能拯救世界，长大后发现能拯救自己的只有外卖</div>
            <div class="sticker">
                <img src="https://res.apihz.cn/img/bqb/88334f0055ad6a40f3ab705b737597d2.GIF" alt="累了">
            </div>
            <div class="time">5 分钟前</div>
        </div>
        
        <div class="moment">
            <div class="moment-number">⑥</div>
            <div class="text">生活很难，但你也不简单，熬过了那么多天，你比想象中更强大</div>
            <div class="sticker">
                <img src="https://res.apihz.cn/img/bqb/57292130939c42c382e0ae7521842186.gif" alt="和解">
            </div>
            <div class="time">6 分钟前</div>
        </div>
        
        <div class="footer">
            <p>风格：橘子诗（自嘲/幽默/躺平）</p>
            <p>共 6 条朋友圈 | $(date +%Y-%m-%d)</p>
        </div>
    </div>
</body>
</html>
EOF

echo ""
echo "✅ HTML 文章已生成：$OUTPUT_FILE"
echo ""
echo "📱 使用方法："
echo "  1. 在浏览器中打开预览"
echo "  2. 复制 HTML 代码到微信公众号编辑器"
echo "  3. 或使用 wenyan publish 发布"
echo ""
echo "🔗 预览链接："
echo "  file://$OUTPUT_FILE"
echo ""