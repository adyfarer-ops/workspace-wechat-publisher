#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号快速发布脚本
使用本地生成内容，不调用AI
"""

import json
import random
import subprocess
import tempfile
import os
import sys
import datetime
import requests

# 配置
APP_ID = "wx2722cd65f495ce57"
APP_SECRET = "af39a2d6537e2f4318a1e2fabeabeb2f"
COVER_LIBRARY = "/root/.openclaw/workspace-wechat-publisher/config/cover-library.json"
AVATAR_PATH = "/root/.openclaw/workspace-wechat-publisher/config/avatar.jpg"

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

def download_image(url, suffix=".jpg"):
    """下载图片"""
    try:
        resp = requests.get(url, timeout=30)
        if resp.status_code == 200:
            temp = tempfile.NamedTemporaryFile(suffix=suffix, delete=False)
            temp.write(resp.content)
            temp.close()
            return temp.name
    except Exception as e:
        print(f"❌ 下载图片失败: {e}")
    return None

def upload_image(access_token, image_path, image_type="image", return_url=False):
    """上传图片到微信"""
    url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={access_token}&type={image_type}"
    try:
        result = subprocess.run([
            "curl", "-s", "-F", f"media=@{image_path}", "--noproxy", "*", url
        ], capture_output=True, text=True, timeout=30)
        result_json = json.loads(result.stdout)
        return result_json.get("url" if return_url else "media_id", "")
    except Exception as e:
        print(f"❌ 上传图片失败: {e}")
    return ""

def upload_cover(access_token, image_path):
    """上传封面"""
    return upload_image(access_token, image_path, "thumb", return_url=False)

def generate_local_content():
    """本地生成内容（不使用AI）"""
    
    title = '"²⁰²⁶/₀₃.₀₈女神节这样发，去笑死朋友圈"'
    summary = "以前叫妇女现在叫女神，今天不是妇女是永远18岁的在逃仙女！◡̈ᐝ"
    
    moments = [
        {
            "text": "橘子诗 ◡̈ᐝ\n以前叫妇女 现在叫女神\n三七是中药 三九是西药 ◡̈ᐝ\n满大街都在喊三八节快乐\n终于到了我这个\"仙女\"的节日 ✿\n今天不是妇女 是永远18岁的在逃仙女!",
            "likers": ["疯子病句ヾヾ", "小仙女", "女神大人"],
            "comments": [
                {"nickname": "路人甲", "content": "这不就是我吗"},
                {"nickname": "姐妹乙", "content": "啊啊啊啊啊太真实了"}
            ]
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n目前状态：听歌没有VIP\n愿意陪你吃苦 但怕你真吃苦 ◡̈ᐝ\n好朋友都脱单了 而我就比较厉害了 我脱发\n真羡慕你们这些在今天过节的 ✿",
            "likers": ["疯子病句ヾヾ", "搞笑女", "打工人"],
            "comments": [
                {"nickname": "网友丙", "content": "救命太真实了"},
                {"nickname": "闺蜜丁", "content": "姐妹懂我"}
            ]
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n²⁰²⁶/₀₃.₀₈ 女神节快乐 ♡\n愿所有的美好都如约而至 ✿\n做自己的女王 不卑不亢 ◡̈ᐝ\n要长大 要坚强 要不负众望",
            "likers": ["疯子病句ヾヾ", "女王大人", "公主殿下"],
            "comments": [
                {"nickname": "粉丝A", "content": "女神节快乐！"},
                {"nickname": "粉丝B", "content": "说得好"}
            ]
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n看似在上班 实则在摸鱼\n表面光鲜亮丽 背后加班到吐 ◡̈ᐝ\n这就是当代\"仙女\"的日常 ✿\n节日快乐 我的姐妹们!",
            "likers": ["疯子病句ヾヾ", "社畜", "打工人"],
            "comments": [
                {"nickname": "同事甲", "content": "监控拆了"},
                {"nickname": "同事乙", "content": "过于真实"}
            ]
        },
        {
            "text": "橘子诗 ◡̈ᐝ\n存起来 明天用\n去笑死你的朋友圈 ◡̈ᐝ\n女神节就要这样发 ✿\n拿捏你的快乐!",
            "likers": ["疯子病句ヾヾ", "文案控", "朋友圈达人"],
            "comments": [
                {"nickname": "网友X", "content": "收藏了"},
                {"nickname": "网友Y", "content": "明天就用"}
            ]
        }
    ]
    
    return title, moments, summary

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
            comments_html += f'<div style="margin: 5px 0; color: #576b95; font-size: 14px;"><strong>{comment["nickname"]}</strong>：{comment["content"]}</div>'
        
        html_parts.append(f'''
        <div style="margin-bottom: 40px; padding: 20px; background: #fafafa; border-radius: 8px;">
            <div style="display: inline-block; width: 30px; height: 30px; line-height: 30px; text-align: center; background: #ff6b6b; color: #fff; border-radius: 50%; font-size: 14px; font-weight: 600; margin-bottom: 15px;">{i+1}</div>
            <div style="font-size: 16px; color: #333; line-height: 1.8; margin-bottom: 20px; padding: 15px; background: #fff; border-radius: 8px; border-left: 4px solid #ff6b6b;">{text}</div>
            <div style="margin: 15px 0; text-align: center;"><img src="{avatar_url}" style="max-width: 100%; max-height: 300px; border-radius: 8px;"></div>
            <div style="color: #576b95; font-size: 14px; margin: 10px 0;">❤️ {likers_text}</div>
            <div style="background: #f0f0f0; padding: 10px; border-radius: 4px; margin-top: 10px;">{comments_html}</div>
        </div>
        ''')
    
    return "\n".join(html_parts)

def main():
    print("=== 微信公众号快速发布（数据驱动版 v2.0）===\n")
    
    # 生成内容
    print("📝 生成内容...")
    title, moments, summary = generate_local_content()
    print(f"✅ 标题：{title}")
    print(f"✅ 生成 {len(moments)} 条朋友圈\n")
    
    # 获取token
    print("🔑 获取Access Token...")
    access_token = get_access_token()
    if not access_token:
        print("❌ 获取Token失败")
        return
    print(f"✅ Token获取成功\n")
    
    # 上传封面
    print("🖼️ 上传封面...")
    with open(COVER_LIBRARY, "r") as f:
        covers = json.load(f).get("covers", [])
    
    cover_url = random.choice(covers).get("url", "") if covers else ""
    cover_path = download_image(cover_url)
    if not cover_path:
        print("❌ 下载封面失败")
        return
    
    cover_media_id = upload_cover(access_token, cover_path)
    if not cover_media_id:
        print("❌ 上传封面失败")
        return
    print(f"✅ 封面上传成功\n")
    
    # 上传头像
    print("👤 上传头像...")
    avatar_url = upload_image(access_token, AVATAR_PATH, "image", return_url=True)
    if not avatar_url:
        print("❌ 上传头像失败")
        return
    print(f"✅ 头像上传成功\n")
    
    # 构建HTML
    print("🏗️ 构建HTML...")
    html_content = build_html(moments, avatar_url)
    print(f"✅ HTML构建完成（{len(html_content)} 字符）\n")
    
    # 创建草稿
    print("📤 创建微信草稿...")
    
    # 处理标题长度
    title_clean = title.strip('"')
    if len(title_clean.encode('utf-8')) > 64:
        while len(title_clean.encode('utf-8')) > 64:
            title_clean = title_clean[:-1]
    
    # 处理摘要长度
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
            print(f"✅ 草稿创建成功！")
            print(f"📌 Media ID: {result_json['media_id']}")
            print(f"\n🎉 请登录微信公众号后台查看草稿")
        else:
            print(f"❌ 创建草稿失败: {result_json.get('errmsg', '未知错误')}")
            print(f"返回: {result.stdout[:500]}")
    except Exception as e:
        print(f"❌ 解析响应失败: {e}")
        print(f"返回: {result.stdout[:500]}")

if __name__ == "__main__":
    main()
