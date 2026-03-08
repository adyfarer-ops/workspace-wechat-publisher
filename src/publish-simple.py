#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号发布脚本 - 简化版
使用本地内容库，绕过AI调用
"""

import json
import random
import subprocess
import tempfile
import os
import sys
import re
import datetime
import requests

# 配置
CONFIG_DIR = os.path.expanduser("~/.openclaw/workspace-wechat-publisher/config")
COVER_LIBRARY = os.path.join(CONFIG_DIR, "cover-library.json")
AVATAR_PATH = os.path.join(CONFIG_DIR, "avatar.jpg")
WECHAT_CONFIG = os.path.join(CONFIG_DIR, "wechat-plugin.json")
LEARNING_DIR = os.path.expanduser("~/.openclaw/workspace-wechat-publisher/learning")

# 微信配置
APP_ID = "wx2722cd65f495ce57"
APP_SECRET = "af39a2d6537e2f4318a1e2fabeabeb2f"

# 本地备用内容库
FALLBACK_MOMENTS = [
    {"text": "生活已经够苦了，不如自己加点糖。", "likers": ["疯子病句ヾヾ", "吃瓜群众", "摸鱼大王"], "comments": [{"nickname": "甜品控", "content": "说得对！"}, {"nickname": "乐观派", "content": "共勉"}], "sticker_keyword": "加油"},
    {"text": "今天不想做大人，只想做个快乐的小孩。", "likers": ["疯子病句ヾヾ", "熬夜冠军", "夜猫子"], "comments": [{"nickname": "童心未泯", "content": "带我一个"}], "sticker_keyword": "开心"},
    {"text": "努力不一定成功，但放弃一定很轻松。", "likers": ["疯子病句ヾヾ", "社畜日常", "打工人"], "comments": [{"nickname": "躺平大师", "content": "真实了"}, {"nickname": "咸鱼", "content": "悟了"}], "sticker_keyword": "躺平"},
    {"text": "人生苦短，再来一碗。", "likers": ["疯子病句ヾヾ", "干饭王", "吃货"], "comments": [{"nickname": "美食家", "content": "走起"}], "sticker_keyword": "吃饭"},
    {"text": "我不是胖，我只是瘦得不明显。", "likers": ["疯子病句ヾヾ", "减肥失败者", "微胖界"], "comments": [{"nickname": "同款", "content": "世另我"}], "sticker_keyword": "胖"},
    {"text": "间歇性踌躇满志，持续性混吃等死。", "likers": ["疯子病句ヾヾ", "梦想家", "行动派"], "comments": [{"nickname": "清醒者", "content": "太真实了"}], "sticker_keyword": "无奈"},
    {"text": "世上无难事，只要肯放弃。", "likers": ["疯子病句ヾヾ", "佛系青年", "随缘"], "comments": [{"nickname": "哲学家", "content": "有道理"}], "sticker_keyword": "放弃"},
    {"text": "只要我够废物，就没人能利用我。", "likers": ["疯子病句ヾヾ", "独立女性", "清醒者"], "comments": [{"nickname": "智者", "content": "通透"}], "sticker_keyword": "废物"},
]

# 标题库
TITLE_CANDIDATES = [
    "偷一句笑死朋友圈", "偷一句癫死朋友圈",
    "这样发笑死朋友圈", "赌你不敢发的文案",
    "超有梗搞笑文案", "超有梗发疯文案",
    "大女主文案", "格局打开文案",
    "松弛感文案", "背梗做有梗女人",
    "皮又欠揍幽默句", "胡扯搞笑文学",
    "封神情绪文案", "偷偷背梗",
    "发疯小众文案", "嘎嘎乐搞笑文案",
    "旺自己文案", "为自己而活",
    "任何时候都适用", "让crush心动",
    "清醒通透文案", "抄一句笑死朋友圈",
    "人间清醒文案", "赌你不敢发疯"
]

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
        print(f"获取token失败: {e}")
        return ""

def download_image(url, suffix=".jpg"):
    """下载图片到临时文件"""
    try:
        resp = requests.get(url, timeout=30)
        if resp.status_code == 200:
            temp = tempfile.NamedTemporaryFile(suffix=suffix, delete=False)
            temp.write(resp.content)
            temp.close()
            return temp.name
    except Exception as e:
        print(f"下载图片失败: {e}")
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
        print(f"上传图片失败: {e}")
    return ""

def upload_cover(access_token, image_path):
    """上传封面"""
    return upload_image(access_token, image_path, "thumb", return_url=False)

def get_meme_from_doutu(keyword):
    """从doutupk.com获取表情包"""
    try:
        url = f"https://www.doutupk.com/search?keyword={keyword}"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0'}
        resp = requests.get(url, headers=headers, timeout=10)
        if resp.status_code == 200:
            pattern = r'data-original="(https?://[^"]+)"'
            matches = re.findall(pattern, resp.text)
            if matches:
                return random.choice(matches[:5])
    except Exception as e:
        print(f"获取表情包失败: {e}")
    return None

def generate_content():
    """生成内容 - 使用本地备用库"""
    selected_title = random.choice(TITLE_CANDIDATES)
    
    # 确保标题不超过64字节
    if len(selected_title.encode('utf-8')) > 60:
        while len(selected_title.encode('utf-8')) > 60:
            selected_title = selected_title[:-1]
    
    # 使用本地备用文案
    moments = random.sample(FALLBACK_MOMENTS, min(8, len(FALLBACK_MOMENTS)))
    summary = "专治各种不开心的朋友圈文案"
    
    print(f"\n标题：{selected_title}")
    print(f"摘要：{summary}")
    print(f"生成 {len(moments)} 条朋友圈（使用备用库）")
    
    return selected_title, moments, summary

def build_html(moments, avatar_url):
    """构建135编辑器格式HTML"""
    html_parts = []
    
    for i, moment in enumerate(moments):
        text = moment.get("text", "").replace("\n", "<br>")
        likers = moment.get("likers", ["疯子病句ヾヾ"])
        comments = moment.get("comments", [])
        sticker_url = moment.get("sticker_url", "")
        
        # 点赞昵称
        if likers and len(likers) > 0:
            likers[0] = "疯子病句ヾヾ"
        likers_text = "、".join(likers)
        
        # 评论HTML
        comments_html = ""
        for comment in comments:
            nickname = "网友"
            content = ""
            
            if isinstance(comment, dict):
                nickname = comment.get('nickname', '网友')
                content = comment.get('content', '')
            elif isinstance(comment, str):
                content = comment
            else:
                content = str(comment)
            
            if not nickname or nickname == '网友':
                random_nicknames = ['摸鱼大王', '熬夜冠军', '吃瓜群众', '社畜日常', '干饭王', '夜猫子', '戏精学院', '独立女性']
                nickname = random.choice(random_nicknames)
            
            if not content:
                content = "说得太对了！"
            
            comments_html += f'<section style="font-size: 13px;color: #333;line-height:1.6;margin-top:6px;"><p style="margin: 0px;"><span style="color:#576b95;">{nickname}：</span>{content}</p></section>'
        
        # 时间显示
        minutes = i + 1
        time_text = f"{minutes}分钟前"
        dots_button = '<span style="width:32px;height:20px;background:#f7f7f7;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;"><span style="width:4px;height:4px;background:#576b95;border-radius:50%;margin-right:3px;box-sizing:border-box;"></span><span style="width:4px;height:4px;background:#576b95;border-radius:50%;box-sizing:border-box;"></span></span>'
        spaces = '&nbsp;' * 46
        
        # 表情包部分
        sticker_section = f'<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 0px 0px 8px;"><img src="{sticker_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="300"/></section></section></section>' if sticker_url else ''
        
        # 评论区域
        comments_section = f'<section style="background:#f7f7f7;padding:10px;border-radius:6px;box-sizing:border-box;"><section style="font-size: 12px;color: #576b95;margin-bottom:8px;border-bottom:1px solid #e5e5e5;padding-bottom:8px;box-sizing:border-box;"><p style="margin: 0px;">❤️ {likers_text}</p></section>{comments_html}</section>'
        
        moment_html = f'<section data-role="paragraph" class="_135editor"><section style="box-sizing: border-box;text-align: justify;font-size: 16px;color: #3e3e3e;"><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"><section style="text-align: center;margin: 10px 0px;"><img src="{avatar_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;border-radius: 5px;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="800"/></section></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 14px 0px 0px;"><section style="font-size: 12px;color: #FF441E;"><p style="margin: 0px;"><strong>疯子病句ヾヾ</strong></p></section></section></section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: -15px 0px 5px;"><section style="font-size: 13px;letter-spacing: 0.5px;"><p style="margin: 0px;">{text}</p></section></section></section></section>{sticker_section}<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="font-size: 13px;color: #a0a0a0;"><p style="margin: 0px;">{time_text}{spaces}{dots_button}</p></section></section></section><section style="text-align: left;display: flex;flex-flow: row;margin-top:8px;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;">{comments_section}</section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="height: 1px;background: #f0f0f0;margin: 10px 0px;"></section></section></section></section></section>'
        
        html_parts.append(moment_html)
    
    return "\n".join(html_parts)

def main():
    """主函数"""
    print("="*60)
    print("微信公众号发布 - 简化版")
    print("="*60)
    
    # 生成内容
    print("\n生成内容...")
    title, moments, summary = generate_content()
    
    # 获取access_token
    print("\n获取Access Token...")
    access_token = get_access_token()
    if not access_token:
        print("❌ 获取Access Token失败")
        return
    print(f"✅ Access Token: {access_token[:20]}...")
    
    # 上传封面
    print("\n上传封面...")
    with open(COVER_LIBRARY, "r") as f:
        cover_data = json.load(f)
    covers = cover_data.get("covers", [])
    if not covers:
        print("❌ 封面库为空")
        return
    cover_item = random.choice(covers)
    cover_url = cover_item.get("url", "") if isinstance(cover_item, dict) else cover_item
    cover_path = download_image(cover_url)
    if not cover_path:
        print("❌ 下载封面失败")
        return
    cover_media_id = upload_cover(access_token, cover_path)
    if not cover_media_id:
        print("❌ 上传封面失败")
        return
    print("✅ 封面上传成功")
    
    # 上传头像
    print("\n上传头像...")
    avatar_url = upload_image(access_token, AVATAR_PATH, "image", return_url=True)
    if not avatar_url:
        print("❌ 上传头像失败")
        return
    print("✅ 头像上传成功")
    
    # 上传表情包
    print("\n上传表情包...")
    for i, moment in enumerate(moments):
        keyword = moment.get("sticker_keyword", "搞笑")
        meme_url = get_meme_from_doutu(keyword)
        if meme_url:
            meme_path = download_image(meme_url)
            if meme_path:
                actual_url = upload_image(access_token, meme_path, "image", return_url=True)
                if actual_url:
                    moment["sticker_url"] = actual_url
                    print(f"  表情包 {i+1} 上传成功 (关键词: {keyword})")
    
    # 构建HTML
    print("\n构建HTML...")
    html_content = build_html(moments, avatar_url)
    
    # 创建草稿
    print("\n创建草稿...")
    print(f"调试 - 标题: {repr(title)}")
    print(f"调试 - 标题长度: {len(title)} 字符, {len(title.encode('utf-8'))} 字节")
    print(f"调试 - 摘要: {repr(summary)}")
    print(f"调试 - 摘要长度: {len(summary)} 字符, {len(summary.encode('utf-8'))} 字节")
    
    # 确保标题和摘要不超限
    if len(title.encode('utf-8')) > 64:
        while len(title.encode('utf-8')) > 64:
            title = title[:-1]
    if len(summary.encode('utf-8')) > 54:
        while len(summary.encode('utf-8')) > 54:
            summary = summary[:-1]
    
    url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}"
    articles = [{
        "title": title,
        "content": html_content,
        "thumb_media_id": cover_media_id,
        "author": "橘子",
        "digest": summary,
        "content_source_url": "",
        "need_open_comment": 1,
        "only_fans_can_comment": 0
    }]
    
    # 使用curl调用微信API
    result_proc = subprocess.run([
        "curl", "-s", "-X", "POST",
        f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}",
        "-H", "Content-Type: application/json",
        "--noproxy", "*",
        "-d", json.dumps({"articles": articles}, ensure_ascii=False)
    ], capture_output=True, text=True, timeout=60)
    result = json.loads(result_proc.stdout)
    
    if "media_id" in result:
        media_id = result["media_id"]
        print(f"\n{'='*60}")
        print("发布成功！")
        print(f"{'='*60}")
        print(f"\n标题：{title}")
        print(f"Media ID: {media_id}")
    else:
        print(f"\n❌ 创建草稿失败: {result}")
    
    # 清理临时文件
    for f in [cover_path]:
        if f and os.path.exists(f):
            os.unlink(f)

if __name__ == "__main__":
    main()
