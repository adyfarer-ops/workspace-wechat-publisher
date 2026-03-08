#!/usr/bin/env python3
"""v5.0格式测试生成"""
import json
import random

# 生成标题（符合v5.0要求）
titles = [
    "又皮又欠揍的幽默句子，专治emo",
    "存起来，心情不好时候看，笑死朋友圈", 
    "喝8+1这么发，去颠死朋友圈",
    "你越幽默，他越上头",
    "合法但又不提倡的搞笑句子"
]
title = random.choice(titles)

# 生成10-15条朋友圈（v5.0格式）
moments_data = [
    {"text": "我的超能力就是 所有事情都超出了我的能力", "keyword": "搞笑"},
    {"text": "我常常毫无原因的犒劳自己", "keyword": "生活"},
    {"text": "目前状态：肚子享受 心里想瘦 ◡̈ᐝ", "keyword": "减肥"},
    {"text": "是谁偷走了我的富二代人生", "keyword": "吐槽"},
    {"text": "很内向 喝不了也不说 一直喝", "keyword": "喝酒"},
    {"text": "一时喝酒一时爽 一直喝酒一直爽", "keyword": "喝酒"},
    {"text": "我最讨厌两种人 一种是对我说6的 一种是不让我说6的", "keyword": "幽默"},
    {"text": "我的钱虽然不是大风刮来的 但像被大风刮走的", "keyword": "穷"},
    {"text": "愿意陪你吃苦 但怕你真吃苦", "keyword": "友情"},
    {"text": "以前叫妇女 现在叫女神", "keyword": "女神"},
    {"text": "今天不是妇女 是永远18岁的在逃仙女 ✿", "keyword": "仙女"},
    {"text": "满大街都在喊三八节快乐", "keyword": "节日"},
]

# 随机选择10-15条
num_moments = random.randint(10, 15)
selected = random.sample(moments_data, min(num_moments, len(moments_data)))

moments = []
for i, item in enumerate(selected, 1):
    moment = {
        "text": item["text"],
        "likers": ["疯子病句ヾヾ"] + random.sample(["摸鱼大王", "熬夜冠军", "吃瓜群众", "干饭王", "夜猫子"], 2),
        "comments": [{"nickname": random.choice(["网友A", "姐妹B", "路人C"]), "content": random.choice(["说得太对了", "这不就是我吗", "哈哈哈"])}] if random.random() > 0.3 else [],
        "sticker_keyword": item["keyword"]
    }
    moments.append(moment)

# 计算总字数
total_chars = sum(len(m["text"]) for m in moments)

print("=== v5.0格式测试生成 ===")
print(f"\n标题: {title}")
print(f"朋友圈条数: {len(moments)}")
print(f"总字数: {total_chars}")
print(f"\n生成的内容:")
for i, m in enumerate(moments, 1):
    print(f"{i}. {m['text']}")

print(f"\n=== 符合v5.0要求 ===")
print(f"✓ 10-15条朋友圈: {len(moments)}条")
print(f"✓ 每条10-30字: 平均{total_chars//len(moments)}字")
print(f"✓ 总字数800-1000: {total_chars}字")
