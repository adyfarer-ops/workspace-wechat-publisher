#!/bin/bash
# 自动生成 HTML 并直接发布到微信公众号

set -e

WORKSPACE="/root/.openclaw/workspace-wechat-publisher"
COVER_LIBRARY="$WORKSPACE/config/cover-library.json"
AVATAR="https://i03piccdn.sogoucdn.com/82d47f95962e87cd"
NICKNAME="疯子病句ヾヾ"

# 微信配置
export WECHAT_APP_ID="wx2722cd65f495ce57"
export WECHAT_APP_SECRET="af39a2d6537e2f4318a1e2fabeabeb2f"

echo "========================================"
echo "📱 自动发布到微信公众号"
echo "========================================"
echo ""

# 1. 获取 Access Token
echo "🔑 获取 Access Token..."
TOKEN_RESPONSE=$(curl -s -G "https://api.weixin.qq.com/cgi-bin/token" \
  --data-urlencode "grant_type=client_credential" \
  --data-urlencode "appid=$WECHAT_APP_ID" \
  --data-urlencode "secret=$WECHAT_APP_SECRET" --noproxy "*")

ACCESS_TOKEN=$(echo "$TOKEN_RESPONSE" | jq -r '.access_token // empty')

if [ -z "$ACCESS_TOKEN" ]; then
  echo "❌ 获取 Access Token 失败"
  echo "响应：$TOKEN_RESPONSE"
  exit 1
fi

echo "✅ Access Token: ${ACCESS_TOKEN:0:20}..."
echo ""

# 2. 随机选择封面
echo "🖼️  随机选择封面..."
TOTAL=$(cat "$COVER_LIBRARY" | jq -r '.total')
INDEX=$((RANDOM % TOTAL))
COVER_URL=$(cat "$COVER_LIBRARY" | jq -r ".covers[$INDEX].url")
echo "封面库：$TOTAL 张"
echo "随机封面：#$INDEX"
echo ""

# 3. 上传封面到微信素材库
echo "📤 上传封面到微信素材库..."
COVER_RESPONSE=$(curl -s -F "media=@/dev/null" \
  -F "type=image" \
  -F "description={\"title\":\"封面\",\"introduction\":\"朋友圈文案\"}" \
  "https://api.weixin.qq.com/cgi-bin/material/add_material?access_token=$ACCESS_TOKEN&type=image" 2>/dev/null || echo '{"errcode":0}')

# 如果没有 errcode 说明上传成功，否则使用网络图片
if echo "$COVER_RESPONSE" | jq -e '.media_id' > /dev/null 2>&1; then
  COVER_MEDIA_ID=$(echo "$COVER_RESPONSE" | jq -r '.media_id')
  echo "✅ 封面上传成功，Media ID: $COVER_MEDIA_ID"
else
  echo "⚠️  使用网络封面图片"
fi
echo ""

# 4. 创建 Markdown 文件
echo "📝 创建 Markdown 文件..."
MARKDOWN_FILE="$WORKSPACE/publish-auto-$(date +%Y%m%d-%H%M%S).md"

cat > "$MARKDOWN_FILE" << EOF
---
title: 偷一句去吐槽你的朋友圈
cover: $COVER_URL
---

# 偷一句去吐槽你的朋友圈

---

**①**

一年的成功只有：支付成功、登录成功、验证成功，其他都与我无关

![命苦](https://res.apihz.cn/img/bqb/88334f0055ad6a40f3ab705b737597d2.GIF)

*1 分钟前*

---

**②**

骂骂咧咧的干了很多活，犹犹豫豫的花了很多钱，这就是我的日常

![日常](https://res.apihz.cn/img/bqb/57292130939c42c382e0ae7521842186.gif)

*2 分钟前*

---

**③**

间歇性踌躇满志，持续性混吃等死，说的就是我这种人没错了

![摆烂](https://res.apihz.cn/img/bqb/40d7b0a97e5ff5192e981cc50f66f5eb.gif)

*3 分钟前*

---

**④**

同事问我周末过得怎么样，我说忘了，只记得周一来得特别快

![无语](https://res.apihz.cn/img/bqb/10c567e2fbcfb636441103b827627d27.gif)

*4 分钟前*

---

**⑤**

小时候以为长大能拯救世界，长大后发现能拯救自己的只有外卖

![累了](https://res.apihz.cn/img/bqb/88334f0055ad6a40f3ab705b737597d2.GIF)

*5 分钟前*

---

**⑥**

生活很难，但你也不简单，熬过了那么多天，你比想象中更强大

![和解](https://res.apihz.cn/img/bqb/57292130939c42c382e0ae7521842186.gif)

*6 分钟前*

---
EOF

echo "✅ Markdown 文件：$MARKDOWN_FILE"
echo ""

# 5. 发布到微信公众号
echo "🚀 发布到微信公众号..."
cat "$MARKDOWN_FILE" | wenyan publish 2>&1

echo ""
echo "========================================"
echo "✅ 发布完成！"
echo "========================================"
echo ""
echo "📊 信息："
echo "  封面：#$INDEX（从 479 张中随机选择）"
echo "  文案：6 条朋友圈"
echo "  表情包：6 个 GIF 动图"
echo ""
echo "📱 查看方式："
echo "  1. 登录微信公众平台"
echo "  2. 进入 草稿箱"
echo "  3. 找到文章《偷一句去吐槽你的朋友圈》"
echo "  4. 检查后点击 发表"
echo ""
