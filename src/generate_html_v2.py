#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成微信公众号文章HTML（测试版）"""

import json
import random
import datetime

def generate_content():
    """生成内容"""
    
    # 标题
    title = '"²⁰²⁶/₀₃.₀₈女神节这样发，去笑死朋友圈"'
    
    # 摘要
    summary = "以前叫妇女现在叫女神，今天不是妇女是永远18岁的在逃仙女！◡̈ᐝ"
    
    # 生成6条朋友圈
    moments = [
        {
            "text": "橘子诗 ◡̈ᐝ\n以前叫妇女 现在叫女神\n三七是中药 三九是西药 ◡̈ᐝ\n满大街都在喊三八节快乐\n终于到了我这个\"仙女\"的节日 ✿\n今天不是妇女 是永远18岁的在逃仙女!",
            "likers": ["疯子病句ヾヾ", "小仙女", "女神大人"],
            "comments": [
                {"nickname": "路人甲", "content": "这不就是我吗"},
                {"nickname": "姐妹乙", "content": "啊啊啊啊啊太真实了"}
            ],
            "sticker_keyword": "女神"
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n目前状态：听歌没有VIP\n愿意陪你吃苦 但怕你真吃苦 ◡̈ᐝ\n好朋友都脱单了 而我就比较厉害了 我脱发\n真羡慕你们这些在今天过节的 ✿",
            "likers": ["疯子病句ヾヾ", "搞笑女", "打工人"],
            "comments": [
                {"nickname": "网友丙", "content": "救命太真实了"},
                {"nickname": "闺蜜丁", "content": "姐妹懂我"}
            ],
            "sticker_keyword": "搞笑"
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n²⁰²⁶/₀₃.₀₈ 女神节快乐 ♡\n愿所有的美好都如约而至 ✿\n做自己的女王 不卑不亢 ◡̈ᐝ\n要长大 要坚强 要不负众望",
            "likers": ["疯子病句ヾヾ", "女王大人", "公主殿下"],
            "comments": [
                {"nickname": "粉丝A", "content": "女神节快乐！"},
                {"nickname": "粉丝B", "content": "说得好"}
            ],
            "sticker_keyword": "女王"
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n看似在上班 实则在摸鱼\n表面光鲜亮丽 背后加班到吐 ◡̈ᐝ\n这就是当代\"仙女\"的日常 ✿\n节日快乐 我的姐妹们!",
            "likers": ["疯子病句ヾヾ", "社畜", "打工人"],
            "comments": [
                {"nickname": "同事甲", "content": "监控拆了"},
                {"nickname": "同事乙", "content": "过于真实"}
            ],
            "sticker_keyword": "上班"
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n存起来 明天用\n去笑死你的朋友圈 ◡̈ᐝ\n女神节就要这样发 ✿\n拿捏你的快乐!",
            "likers": ["疯子病句ヾヾ", "文案控", "朋友圈达人"],
            "comments": [
                {"nickname": "网友X", "content": "收藏了"},
                {"nickname": "网友Y", "content": "明天就用"}
            ],
            "sticker_keyword": "拿捏"
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n以前觉得\n女人是麻烦\n现在觉得\n女人就是麻烦\n但我是仙女 ◡̈ᐝ\n麻烦一点怎么了 ✿",
            "likers": ["疯子病句ヾヾ", "仙女本仙", "麻烦精"],
            "comments": [
                {"nickname": "路人", "content": "哈哈哈"},
                {"nickname": "姐妹", "content": "仙女麻烦点怎么了"}
            ],
            "sticker_keyword": "仙女"
        }
    ]
    
    return title, moments, summary

def build_html(moments):
    """构建HTML"""
    html_parts = []
    
    for i, moment in enumerate(moments):
        text = moment.get("text", "").replace("\n", "<br>")
        likers = moment.get("likers", ["疯子病句ヾヾ"])
        comments = moment.get("comments", [])
        
        likers_text = "、".join(likers)
        
        comments_html = ""
        for comment in comments:
            comments_html += f'<div style="margin: 5px 0; color: #576b95; font-size: 14px;"><strong>{comment["nickname"]}</strong>：{comment["content"]}</div>'
        
        html_parts.append(f'''
        <div style="margin-bottom: 40px; padding: 20px; background: #fafafa; border-radius: 8px;">
            <div style="display: inline-block; width: 30px; height: 30px; line-height: 30px; text-align: center; background: #ff6b6b; color: #fff; border-radius: 50%; font-size: 14px; font-weight: 600; margin-bottom: 15px;">{i+1}</div>
            <div style="font-size: 16px; color: #333; line-height: 1.8; margin-bottom: 20px; padding: 15px; background: #fff; border-radius: 8px; border-left: 4px solid #ff6b6b;">
                {text}
            </div>
            <div style="margin: 15px 0; text-align: center;">
                <img src="https://picsum.photos/300/200?random={i}" style="max-width: 100%; max-height: 300px; border-radius: 8px;">
            </div>
            <div style="color: #576b95; font-size: 14px; margin: 10px 0;">
                ❤️ {likers_text}
            </div>
            <div style="background: #f0f0f0; padding: 10px; border-radius: 4px; margin-top: 10px;">
                {comments_html}
            </div>
        </div>
        ''')
    
    return "\n".join(html_parts)

def main():
    print("=== 生成微信公众号文章（数据驱动版 v2.0）===\n")
    
    title, moments, summary = generate_content()
    
    print(f"📌 标题：{title}")
    print(f"📝 摘要：{summary}")
    print(f"📊 生成 {len(moments)} 条朋友圈\n")
    
    # 构建完整HTML
    html_content = f'''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Helvetica Neue", Arial, sans-serif;
            line-height: 1.75;
            font-size: 16px;
            color: #333;
            background-color: #f5f5f5;
            padding: 20px;
            max-width: 677px;
            margin: 0 auto;
        }}
        .container {{
            background: #fff;
            padding: 30px;
            border-radius: 8px;
        }}
        .header {{
            text-align: center;
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 1px solid #eee;
        }}
        .title {{
            font-size: 22px;
            font-weight: 600;
            color: #333;
            margin-bottom: 10px;
        }}
        .meta {{
            font-size: 14px;
            color: #999;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="title">{title}</div>
            <div class="meta">橘子诗 ◡̈ᐝ | {datetime.datetime.now().strftime("%Y-%m-%d")}</div>
        </div>
        {build_html(moments)}
    </div>
</body>
</html>'''
    
    # 保存文件
    output_file = "/root/.openclaw/workspace-wechat-publisher/output_v2.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print(f"✅ HTML文件已生成：{output_file}")
    print(f"📄 文件大小：{len(html_content)} 字符")
    
    # 显示内容预览
    print("\n=== 内容预览 ===\n")
    for i, moment in enumerate(moments, 1):
        print(f"【{i}】{moment['text'][:50]}...")
        print(f"   点赞：{', '.join(moment['likers'])}")
        print(f"   评论：{moment['comments'][0]['content']}")
        print()
    
    return output_file

if __name__ == "__main__":
    main()
