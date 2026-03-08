#!/usr/bin/env python3
import subprocess
import json
import tempfile

AI_BASE_URL = "https://coding.dashscope.aliyuncs.com/v1"
AI_API_KEY = "sk-sp-98b5c4aab2d340ffba84bc0c98ab0fdc"
AI_MODEL = "qwen3.5-plus"

prompt = "生成一个朋友圈文案"

request_data = {
    "model": AI_MODEL,
    "messages": [{"role": "user", "content": prompt}],
    "temperature": 0.8,
    "max_tokens": 1500
}

temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
json.dump(request_data, temp_file)
temp_file.close()

print(f"临时文件: {temp_file.name}")
print("调用curl...")

result = subprocess.run([
    "curl", "-s", "-X", "POST",
    f"{AI_BASE_URL}/chat/completions",
    "-H", f"Authorization: Bearer {AI_API_KEY}",
    "-H", "Content-Type: application/json",
    "--noproxy", "*",
    "-d", f"@{temp_file.name}"
], capture_output=True, text=True, timeout=60)

print(f"Return code: {result.returncode}")
print(f"Stdout length: {len(result.stdout)}")
print(f"Stderr: {result.stderr[:200]}")
print(f"Response: {result.stdout[:500]}")
