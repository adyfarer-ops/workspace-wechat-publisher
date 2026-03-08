#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试生成内容"""

import json
import random
import datetime

# 模拟AI调用
def call_ai_mock(prompt, timeout=60):
    """模拟AI生成内容"""
    
    # 基于优化后的指令词生成内容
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
        }
    ]
    
    summary = "以前叫妇女现在叫女神，今天不是妇女是永远18岁的在逃仙女！◡̈ᐝ"
    
    return json.dumps({
        "moments": moments,
        "summary": summary
    })

def generate_content_test():
    """测试生成内容"""
    
    # 模拟标题生成
    title_candidates = [
        '"²⁰²⁶/₀₃.₀₈女神节这样发，去笑死朋友圈"',
        '"存起来，明天女神节用，去笑死朋友圈"',
        '"²⁰²⁶/₀₃.₀₇女神节前夜，这样发太有感觉了"'
    ]
    
    title = random.choice(title_candidates)
    
    # 调用模拟AI
    ai_output = call_ai_mock("")
    
    data = json.loads(ai_output)
    moments = data.get("moments", [])
    summary = data.get("summary", "橘子诗风格朋友圈文案")
    
    return title, moments, summary

if __name__ == "__main__":
    print("=== 测试生成内容（数据驱动版 v2.0）===\n")
    
    title, moments, summary = generate_content_test()
    
    print(f"📌 标题：{title}")
    print(f"📝 摘要：{summary}")
    print(f"\n📊 生成 {len(moments)} 条朋友圈\n")
    
    print("=" * 50)
    for i, moment in enumerate(moments, 1):
        print(f"\n【朋友圈 {i}】")
        print(f"{moment['text']}")
        print(f"\n👍 点赞：{', '.join(moment['likers'])}")
        print(f"💬 评论：")
        for c in moment['comments']:
            print(f"  {c['nickname']}：{c['content']}")
        print(f"🎭 表情包关键词：{moment['sticker_keyword']}")
        print("-" * 50)
    
    print("\n✅ 生成完成！")
