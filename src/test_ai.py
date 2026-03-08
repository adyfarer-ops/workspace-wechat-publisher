#!/usr/bin/env python3
"""测试AI调用"""
import requests

AI_BASE_URL = 'https://coding.dashscope.aliyuncs.com/v1'
AI_API_KEY = 'sk-sp-98b5c4aab2d340ffba84bc0c98ab0fdc'
AI_MODEL = 'qwen3.5-plus'

proxies = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

print("=== 测试AI调用（带代理）===")

prompt = """根据标题生成3条朋友圈文案。
标题："²⁰²⁶/₀₃.₀₈女神节这样发，去笑死朋友圈"
要求：短句，带emoji，JSON格式输出"""

print(f"Prompt长度: {len(prompt)} 字符")
print("调用AI...")

try:
    resp = requests.post(
        f'{AI_BASE_URL}/chat/completions',
        headers={'Authorization': f'Bearer {AI_API_KEY}', 'Content-Type': 'application/json'},
        json={'model': AI_MODEL, 'messages': [{'role': 'user', 'content': prompt}], 'max_tokens': 1000},
        timeout=60,
        proxies=proxies
    )
    print(f"状态码: {resp.status_code}")
    if resp.status_code == 200:
        content = resp.json()['choices'][0]['message']['content']
        print(f"✅ 成功! 响应长度: {len(content)}")
        print(f"内容前200字符: {content[:200]}")
    else:
        print(f"❌ 失败: {resp.text[:200]}")
except Exception as e:
    print(f"❌ 异常: {e}")
