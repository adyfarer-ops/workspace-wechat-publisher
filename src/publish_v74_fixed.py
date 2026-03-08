#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号发布脚本 v74-fixed
修复AI调用和prompt格式问题
"""

import json
import random
import subprocess
import tempfile
import os
import sys
import datetime
import requests

# ========== 配置 ==========
AI_BASE_URL = "https://dashscope.aliyuncs.com/v1"
AI_API_KEY = "sk-sp-98b5c4aab2d340ffba84bc0c98ab0fdc"
AI_MODEL = "qwen3.5-plus"

APP_ID = "wx2722cd65f495ce57"
APP_SECRET = "af39a2d6537e2f4318a1e2fabeabeb2f"

CONFIG_DIR = os.path.expanduser("~/.openclaw/workspace-wechat-publisher/config")
COVER_LIBRARY = os.path.join(CONFIG_DIR, "cover-library.json")
AVATAR_PATH = os.path.join(CONFIG_DIR, "avatar.jpg")

# 代理配置
PROXIES = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

def call_ai(prompt, timeout=45, max_retries=2):
    """调用AI生成内容"""
    import time
    
    for attempt in range(max_retries):
        print(f"  调用AI (尝试{attempt+1}/{max_retries}, timeout={timeout}s)...")
        try:
            import urllib3
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            
            resp = requests.post(
                f"{AI_BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {AI_API_KEY}", "Content-Type": "application/json"},
                json={
                    "model": AI_MODEL,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.8,
                    "max_tokens": 600
                },
                timeout=timeout,
                verify=False
            )
            if resp.status_code == 200:
                result = resp.json()["choices"][0]["message"]["content"]
                print(f"  ✅ AI响应成功 ({len(result)} 字符)")
                return result
            else:
                print(f"  ❌ AI失败: {resp.status_code}")
        except Exception as e:
            print(f"  ❌ AI异常: {type(e).__name__}")
        
        if attempt < max_retries - 1:
            time.sleep(2)
    
    return None

def generate_title_with_ai():
    """使用AI生成标题"""
    prompt = '''生成一个橘子诗风格的公众号标题。
要求：
1. 使用日期格式如²⁰²⁶/₀₃.₈
2. 包含节日或热点
3. 15-20字
4. 用中文引号包裹
5. 直接输出标题，不要解释

示例："²⁰²⁶/₀₃.₈女神节这样发，去笑死朋友圈"'''
    
    result = call_ai(prompt, timeout=30)
    if result:
        title = result.strip().strip('"')
        if len(title.encode('utf-8')) <= 60:
            return f'"{title}"'
    return None

def generate_content():
    """生成内容"""
    print("=== 生成内容 ===")
    
    # 生成标题
    print("\n1. 生成标题...")
    title = generate_title_with_ai()
    if not title:
        title = '"²⁰²⁶/₀₃.₀₈女神节这样发，去笑死朋友圈"'
    print(f"   标题: {title}")
    
    # 生成文案
    print("\n2. 生成文案...")
    prompt = f'''根据标题生成5条朋友圈文案，严格按JSON格式输出。

标题：{title}

要求：
1. 短句5-15字，用空格断句
2. 每2句一个emoji（◡̈ᐝ ✿）
3. 开头：橘子诗 ◡̈ᐝ
4. 含身份词：仙女/女神/公主

输出格式：
{{"moments":[{{"text":"...","likers":["疯子病句ヾヾ","..."],"comments":[{{"nickname":"...","content":"..."}}],"sticker_keyword":"..."}}],"summary":"..."}}'''
    
    ai_output = call_ai(prompt, timeout=60)
    
    moments = []
    summary = "橘子诗风格朋友圈文案"
    
    if ai_output:
        try:
            # 清理markdown代码块
            ai_output = ai_output.strip()
            if ai_output.startswith("```json"):
                ai_output = ai_output[7:]
            if ai_output.startswith("```"):
                ai_output = ai_output[3:]
            if ai_output.endswith("```"):
                ai_output = ai_output[:-3]
            ai_output = ai_output.strip()
            
            data = json.loads(ai_output)
            moments = data.get("moments", [])
            summary = data.get("summary", summary)
            print(f"   ✅ 生成 {len(moments)} 条文案")
        except Exception as e:
            print(f"   ⚠️ 解析失败: {e}")
    
    # 如果AI失败，使用默认内容
    if not moments:
        print("   使用默认文案...")
        moments = [
            {
                "text": "橘子诗 ◡̈ᐝ\n以前叫妇女 现在叫女神\n三七是中药 三九是西药 ◡̈ᐝ\n满大街都在喊三八节快乐\n终于到了我这个\"仙女\"的节日 ✿\n今天不是妇女 是永远18岁的在逃仙女!",
                "likers": ["疯子病句ヾヾ", "小仙女", "女神大人"],
                "comments": [{"nickname": "路人甲", "content": "这不就是我吗"}],
                "sticker_keyword": "女神"
            }
        ]
    
    return title, moments, summary

def get_access_token():
    """获取微信access_token"""
    try:
        result = subprocess.run([
            "curl", "-s", "-X", "POST", "https://api.weixin.qq.com/cgi-bin/stable_token",
            "-H", "Content-Type: application/json", "--noproxy", "*",
            "-d", json.dumps({"grant_type": "client_credential", "appid": APP_ID, "secret": APP_SECRET})
        ], capture_output=True, text=True, timeout=30)
        return json.loads(result.stdout).get("access_token", "")
    except Exception as e:
        print(f"❌ 获取token失败: {e}")
        return ""

def download_image(url):
    """下载图片"""
    try:
        resp = requests.get(url, timeout=30)
        if resp.status_code == 200:
            temp = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
            temp.write(resp.content)
            temp.close()
            return temp.name
    except Exception as e:
        print(f"❌ 下载图片失败: {e}")
    return None

def upload_image(access_token, image_path, image_type="image", return_url=False):
    """上传图片"""
    url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={access_token}&type={image_type}"
    try:
        result = subprocess.run([
            "curl", "-s", "-F", f"media=@{image_path}", "--noproxy", "*", url
        ], capture_output=True, text=True, timeout=30)
        return json.loads(result.stdout).get("url" if return_url else "media_id", "")
    except Exception as e:
        print(f"❌ 上传图片失败: {e}")
    return ""

def build_html(moments, avatar_url):
    """构建HTML"""
    html_parts = []
    for i, moment in enumerate(moments):
        text = moment.get("text", "").replace("\n", "<br>")
        likers = moment.get("likers", ["疯子病句ヾヾ"])
        comments = moment.get("comments", [])
        
        likers_text = "、".join(likers)
        
        comments_html = ""
        for comment in comments:
            nickname = comment.get('nickname', '网友') if isinstance(comment, dict) else '网友'
            content = comment.get('content', '') if isinstance(comment, dict) else str(comment)
            comments_html += f'<div style="color:#576b95;font-size:14px;margin:5px 0;"><strong>{nickname}</strong>：{content}</div>'
        
        html_parts.append(f'''
        <div style="margin-bottom:40px;padding:20px;background:#fafafa;border-radius:8px;">
            <div style="display:inline-block;width:30px;height:30px;line-height:30px;text-align:center;background:#ff6b6b;color:#fff;border-radius:50%;font-size:14px;font-weight:600;margin-bottom:15px;">{i+1}</div>
            <div style="font-size:16px;color:#333;line-height:1.8;margin-bottom:20px;padding:15px;background:#fff;border-radius:8px;border-left:4px solid #ff6b6b;">{text}</div>
            <div style="margin:15px 0;text-align:center;"><img src="{avatar_url}" style="max-width:100%;max-height:300px;border-radius:8px;"></div>
            <div style="color:#576b95;font-size:14px;margin:10px 0;">❤️ {likers_text}</div>
            <div style="background:#f0f0f0;padding:10px;border-radius:4px;margin-top:10px;">{comments_html}</div>
        </div>
        ''')
    return "\n".join(html_parts)

def main():
    print("=== 微信公众号发布（修复版）===\n")
    
    # 生成内容
    title, moments, summary = generate_content()
    
    print(f"\n📌 标题: {title}")
    print(f"📝 摘要: {summary}")
    print(f"📊 文案: {len(moments)} 条\n")
    
    # 获取token
    print("🔑 获取Access Token...")
    access_token = get_access_token()
    if not access_token:
        print("❌ 获取Token失败")
        return
    print("✅ Token获取成功\n")
    
    # 上传封面
    print("🖼️ 上传封面...")
    with open(COVER_LIBRARY, "r") as f:
        covers = json.load(f).get("covers", [])
    cover_url = random.choice(covers).get("url", "") if covers else ""
    cover_path = download_image(cover_url)
    if not cover_path:
        print("❌ 下载封面失败")
        return
    cover_media_id = upload_image(access_token, cover_path, "thumb")
    if not cover_media_id:
        print("❌ 上传封面失败")
        return
    print("✅ 封面上传成功\n")
    
    # 上传头像
    print("👤 上传头像...")
    avatar_url = upload_image(access_token, AVATAR_PATH, "image", return_url=True)
    if not avatar_url:
        print("❌ 上传头像失败")
        return
    print("✅ 头像上传成功\n")
    
    # 构建HTML
    print("🏗️ 构建HTML...")
    html_content = build_html(moments, avatar_url)
    print(f"✅ HTML构建完成 ({len(html_content)} 字符)\n")
    
    # 创建草稿
    print("📤 创建微信草稿...")
    title_clean = title.strip('"')
    if len(title_clean.encode('utf-8')) > 64:
        while len(title_clean.encode('utf-8')) > 64:
            title_clean = title_clean[:-1]
    
    if len(summary.encode('utf-8')) > 54:
        while len(summary.encode('utf-8')) > 54:
            summary = summary[:-1]
    
    url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}"
    articles = [{
        "title": title_clean,
        "content": html_content,
        "thumb_media_id": cover_media_id,
        "author": "橘子诗",
        "digest": summary,
        "content_source_url": "",
        "need_open_comment": 1,
        "only_fans_can_comment": 0
    }]
    
    result = subprocess.run([
        "curl", "-s", "-X", "POST", "--noproxy", "*",
        "-H", "Content-Type: application/json",
        "-d", json.dumps({"articles": articles}, ensure_ascii=False),
        url
    ], capture_output=True, text=True, timeout=30)
    
    try:
        result_json = json.loads(result.stdout)
        if "media_id" in result_json:
            print(f"✅ 草稿创建成功!")
            print(f"📌 Media ID: {result_json['media_id']}")
            print(f"\n🎉 请登录微信公众号后台查看草稿")
        else:
            print(f"❌ 创建失败: {result_json.get('errmsg', '未知错误')}")
    except Exception as e:
        print(f"❌ 解析失败: {e}")

if __name__ == "__main__":
    main()
