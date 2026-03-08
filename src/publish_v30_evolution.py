#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号发布脚本 v3.0 - 学习进化版
形成独特风格，而非照搬
"""

import json
import random
import subprocess
import tempfile
import os
import datetime
import requests

# 配置
AI_BASE_URL = "https://dashscope.aliyuncs.com/v1"
AI_API_KEY = "sk-sp-98b5c4aab2d340ffba84bc0c98ab0fdc"
AI_MODEL = "qwen3.5-plus"

APP_ID = "wx2722cd65f495ce57"
APP_SECRET = "af39a2d6537e2f4318a1e2fabeabeb2f"

CONFIG_DIR = os.path.expanduser("~/.openclaw/workspace-wechat-publisher/config")
COVER_LIBRARY = os.path.join(CONFIG_DIR, "cover-library.json")
AVATAR_PATH = os.path.join(CONFIG_DIR, "avatar.jpg")

PROXIES = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

def call_ai(prompt, timeout=60):
    """调用AI"""
    print(f"  调用AI...")
    try:
        resp = requests.post(
            f"{AI_BASE_URL}/chat/completions",
            headers={"Authorization": f"Bearer {AI_API_KEY}", "Content-Type": "application/json"},
            json={"model": AI_MODEL, "messages": [{"role": "user", "content": prompt}], "max_tokens": 1500},
            timeout=timeout,
            proxies=PROXIES
        )
        if resp.status_code == 200:
            return resp.json()["choices"][0]["message"]["content"]
        print(f"  AI失败: {resp.status_code}")
        return None
    except Exception as e:
        print(f"  AI异常: {e}")
        return None

def generate_title_with_ai():
    """生成标题 - 学习进化版"""
    prompt = '''你是一个有独特风格的标题创作者。

请生成一个15-20字的公众号标题，要求：
1. 学习技巧：使用日期格式（如²⁰²⁶/₀₃.₈）、结合节日/热点
2. 创新表达：不要照搬"笑死朋友圈"，尝试新表达（治愈/温暖/戳心/承包）
3. 独特风格：形成自己的语气，有辨识度
4. 用中文引号包裹，直接输出标题

示例（学习+创新）：
- "²⁰²⁶/₀₃.₈今晚的朋友圈，被我承包了"（承包 - 新表达）
- "存起来，那些说不出口的话，这样发"（情感角度 - 新视角）
- "²⁰²⁶/₀₃.₀₈不是女神节，是做自己的第一天"（态度 - 新观点）

请生成你的独特风格标题：'''
    
    result = call_ai(prompt, timeout=30)
    if result:
        title = result.strip().strip('"')
        if 10 < len(title) < 25:
            return f'"{title}"'
    return None

def generate_content():
    """生成内容 - 学习进化版"""
    print("=== 生成内容（学习进化版 v3.0）===\n")
    
    # 生成标题
    print("1. 生成标题（学习+创新）...")
    title = generate_title_with_ai()
    if not title:
        # 使用创新版默认标题
        titles = [
            '"²⁰²⁶/₀₃.₀₈今晚的朋友圈，被我承包了"',
            '"存起来，那些说不出口的话，这样发"',
            '"²⁰²⁶/₀₃.₀₈不是女神节，是做自己的第一天"',
            '"治愈系文案，温暖你的朋友圈"',
            '"独立女性的朋友圈，这样发才有态度"'
        ]
        title = random.choice(titles)
    print(f"   标题: {title}\n")
    
    # 生成文案
    print("2. 生成文案（形成独特风格）...")
    prompt = f'''你是一个有独特风格的朋友圈文案创作者。请根据标题生成5-7条文案，展现你的个人风格。

标题：{title}

【你的风格特点】
1. **短句节奏**：5-15字，空格断句，轻盈感
2. **emoji点缀**：每2-3句一个（◡̈ᐝ ✿ ♡）
3. **情绪多元**：搞笑/治愈/励志/文艺/真实，根据主题选择
4. **独特视角**：有自己的思考和态度，不照搬网络流行语
5. **身份认同**：仙女/女神/公主/女王/独立女性
6. **直接开始**：文案内容直接开始，不要加"橘子诗 ◡̈ᐝ"

【创新要求 - 不要照搬】
- 尝试新的情绪词：治愈/温暖/戳心/承包/点亮/治愈
- 探索不同角度：第一人称/对话式/观察者
- 形成独特表达：有自己的语气和风格
- 内容有深度：不只是搞笑，还有态度和思考

【输出格式】JSON：
{{"moments":[{{"text":"橘子诗 ◡̈ᐝ\\n文案内容","likers":["疯子病句ヾヾ","..."],"comments":[{{"nickname":"...","content":"..."}}],"sticker_keyword":"..."}}],"summary":"..."}}

【示例 - 你的独特风格】
治愈系：
{{"moments":[{{"text":"不是公主 也可以做自己的女王 ✿\\n不必完美 但一定要真实 ◡̈ᐝ\\n今天 为自己发光","likers":["疯子病句ヾヾ","独立女性","自信女王"],"comments":[{{"nickname":"姐妹A","content":"说得太对了"}}],"sticker_keyword":"女王"}}],"summary":"做自己的女王，不完美但真实，为自己发光 ✿"}}

直接输出JSON：'''
    
    ai_output = call_ai(prompt, timeout=60)
    
    moments = []
    summary = "橘子诗风格朋友圈文案"
    
    if ai_output:
        try:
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
            print(f"   ✅ AI生成 {len(moments)} 条文案")
        except Exception as e:
            print(f"   ⚠️ 解析失败: {e}")
    
    # 如果AI失败，使用创新版默认内容
    if not moments:
        print("   使用创新版默认文案...")
        moments = [
            {
                "text": "不是公主 也可以做自己的女王 ✿\n不必完美 但一定要真实 ◡̈ᐝ\n今天 为自己发光",
                "likers": ["疯子病句ヾヾ", "独立女性", "自信女王"],
                "comments": [{"nickname": "姐妹A", "content": "说得太对了"}],
                "sticker_keyword": "女王"
            },
            {
                "text": "在成为任何角色之前 ✿\n先成为最好的自己 ◡̈ᐝ\n女神节快乐 致每一个努力的你",
                "likers": ["疯子病句ヾヾ", "努力的人", "追梦女孩"],
                "comments": [{"nickname": "朋友B", "content": "被戳中了"}],
                "sticker_keyword": "努力"
            },
            {
                "text": "今天不想做女神 ✿\n只想做那个 ✿\n可以脆弱 可以休息 可以不那么厉害的自己 ◡̈ᐝ",
                "likers": ["疯子病句ヾヾ", "真实的我", "放松时刻"],
                "comments": [{"nickname": "闺蜜C", "content": "真实了"}],
                "sticker_keyword": "真实"
            }
        ]
    
    return title, moments, summary

def get_access_token():
    """获取微信token"""
    try:
        result = subprocess.run([
            "curl", "-s", "-X", "POST", "https://api.weixin.qq.com/cgi-bin/stable_token",
            "-H", "Content-Type: application/json", "--noproxy", "*",
            "-d", json.dumps({"grant_type": "client_credential", "appid": APP_ID, "secret": APP_SECRET})
        ], capture_output=True, text=True, timeout=30)
        return json.loads(result.stdout).get("access_token", "")
    except:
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
    except:
        pass
    return None

def upload_image(access_token, image_path, image_type="image", return_url=False):
    """上传图片"""
    url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={access_token}&type={image_type}"
    try:
        result = subprocess.run([
            "curl", "-s", "-F", f"media=@{image_path}", "--noproxy", "*", url
        ], capture_output=True, text=True, timeout=30)
        return json.loads(result.stdout).get("url" if return_url else "media_id", "")
    except:
        return ""

def build_html(moments, avatar_url):
    """构建HTML - 135编辑器格式"""
    html_parts = []
    
    for i, moment in enumerate(moments):
        text = moment.get("text", "").replace("\n", "</p><p style='margin: 0px;'>")
        likers = moment.get("likers", ["疯子病句ヾヾ"])
        comments = moment.get("comments", [])
        sticker_url = moment.get("sticker_url", "")
        
        # 确保第一个点赞者是疯子病句ヾヾ
        if likers and len(likers) > 0:
            likers[0] = "疯子病句ヾヾ"
        likers_text = "、".join(likers)
        
        # 构建评论HTML
        comments_html = ""
        for comment in comments:
            nickname = comment.get('nickname', '网友') if isinstance(comment, dict) else '网友'
            content = comment.get('content', '') if isinstance(comment, dict) else str(comment)
            
            # 确保昵称和内容不为空
            if not nickname or nickname == '网友':
                random_nicknames = ['摸鱼大王', '熬夜冠军', '吃瓜群众', '社畜日常', '干饭王', '夜猫子', '戏精学院', '独立女性']
                nickname = random.choice(random_nicknames)
            if not content:
                content = "说得太对了！"
            
            comments_html += f'<section style="font-size: 13px;color: #333;line-height:1.6;margin-top:6px;"><p style="margin: 0px;"><span style="color:#576b95;">{nickname}：</span>{content}</p></section>'
        
        # 时间显示
        minutes = i + 1
        time_text = f"{minutes}分钟前"
        
        # 两个点的按钮
        dots_button = '<span style="width:32px;height:20px;background:#f7f7f7;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;"><span style="width:4px;height:4px;background:#576b95;border-radius:50%;margin-right:3px;box-sizing:border-box;"></span><span style="width:4px;height:4px;background:#576b95;border-radius:50%;box-sizing:border-box;"></span></span>'
        
        # 46个空格 + 按钮
        spaces = '&nbsp;' * 46
        
        # 构建评论区域
        comments_section = f'<section style="background:#f7f7f7;padding:10px;border-radius:6px;box-sizing:border-box;"><section style="font-size: 12px;color: #576b95;margin-bottom:8px;border-bottom:1px solid #e5e5e5;padding-bottom:8px;box-sizing:border-box;"><p style="margin: 0px;">❤️ {likers_text}</p></section>{comments_html}</section>'
        
        # 表情包部分
        sticker_section = f'<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 0px 0px 8px;"><img src="{sticker_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="300"/></section></section></section>' if sticker_url else ''
        
        # 构建完整的moment HTML - 135编辑器格式
        moment_html = f'<section data-role="paragraph" class="_135editor"><section style="box-sizing: border-box;text-align: justify;font-size: 16px;color: #3e3e3e;"><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"><section style="text-align: center;margin: 10px 0px;"><img src="{avatar_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;border-radius: 5px;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="800"/></section></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 14px 0px 0px;"><section style="font-size: 12px;color: #FF441E;"><p style="margin: 0px;"><strong>疯子病句ヾヾ</strong></p></section></section></section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: -15px 0px 5px;"><section style="font-size: 13px;letter-spacing: 0.5px;"><p style="margin: 0px;">{text}</p></section></section></section></section>{sticker_section}<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="font-size: 13px;color: #a0a0a0;"><p style="margin: 0px;">{time_text}{spaces}{dots_button}</p></section></section></section><section style="text-align: left;display: flex;flex-flow: row;margin-top:8px;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;">{comments_section}</section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="height: 1px;background: #f0f0f0;margin: 10px 0px;"></section></section></section></section></section>'
        html_parts.append(moment_html)
    
    return "\n".join(html_parts)

def main():
    print("=== 微信公众号发布（学习进化版 v3.0）===\n")
    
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
            print(f"\n💡 本次生成采用'学习进化版'指令词，形成独特风格")
        else:
            print(f"❌ 创建失败: {result_json.get('errmsg', '未知错误')}")
    except Exception as e:
        print(f"❌ 解析失败: {e}")

if __name__ == "__main__":
    main()
