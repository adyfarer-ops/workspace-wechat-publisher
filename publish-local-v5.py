#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号发布脚本 - 本地生成版 v5.0
使用本地高质量文案库，不依赖AI生成，速度快
要求：15-20 条朋友圈，总字数 800-1000 字
标题含"朋友圈"+"笑死"/"这样发"
昵称固定：疯子病句ヾヾ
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

# ========== 配置 ==========
WORKSPACE = os.path.expanduser("~/.openclaw/workspace-wechat-publisher")
LEARNING_DIR = os.path.join(WORKSPACE, "learning")
CONFIG_DIR = os.path.join(WORKSPACE, "config")
LOGS_DIR = os.path.join(WORKSPACE, "logs")

TITLES_FILE = os.path.join(LEARNING_DIR, "titles.json")
CONTENTS_FILE = os.path.join(LEARNING_DIR, "contents.json")
COMMENTS_FILE = os.path.join(LEARNING_DIR, "comments.json")
COVER_LIBRARY = os.path.join(CONFIG_DIR, "cover-library.json")
AVATAR_PATH = os.path.join(CONFIG_DIR, "avatar.jpg")
WECHAT_CONFIG = os.path.join(CONFIG_DIR, "wechat-plugin.json")

# 微信配置
APP_ID = "wx2722cd65f495ce57"
APP_SECRET = "af39a2d6537e2f4318a1e2fabeabeb2f"

# ========== 本地高质量文案库 ==========
LOCAL_MOMENTS_LIBRARY = [
    # 搞笑自嘲类 (10-20 字)
    {"text": "早上闹钟响了八百遍\n我还是和床粘在了一起", "style": "搞笑自嘲", "sticker": "睡觉"},
    {"text": "别人二十几岁财务自由\n我二十几岁外卖自由", "style": "搞笑自嘲", "sticker": "外卖"},
    {"text": "我的存款就像我的头发\n看着还有 其实快没了", "style": "搞笑自嘲", "sticker": "穷"},
    {"text": "我不是胖 只是骨架大\n加上肉多而已", "style": "搞笑自嘲", "sticker": "减肥"},
    {"text": "我的减肥计划：\n今天不吃晚饭 夜宵真香", "style": "搞笑自嘲", "sticker": "吃货"},
    {"text": "别人都在谈恋爱\n我在和床谈恋爱 它离不开我", "style": "搞笑自嘲", "sticker": "睡觉"},
    {"text": "今天也是精致的猪猪女孩\n虽然猪都比我自律", "style": "搞笑自嘲", "sticker": "可爱"},
    {"text": "我的社交状态：\n线上话痨 线下哑巴", "style": "搞笑自嘲", "sticker": "社恐"},
    
    # 扎心真实类 (15-25 字)
    {"text": "以前觉得谈钱俗气\n现在发现没钱更俗气", "style": "扎心真实", "sticker": "穷"},
    {"text": "成年人的世界\n除了长胖和脱发 没有容易二字", "style": "扎心真实", "sticker": "脱发"},
    {"text": "上班为了下班\n下班为了第二天上班 这就是人生", "style": "扎心真实", "sticker": "上班"},
    {"text": "生活不止眼前的苟且\n还有前任的请帖", "style": "扎心真实", "sticker": "搞笑"},
    {"text": "别人晒房晒车晒对象\n我晒太阳晒被子晒咸鱼", "style": "扎心真实", "sticker": "躺平"},
    {"text": "小时候以为长大能拯救世界\n长大后发现只能拯救自己的发际线", "style": "扎心真实", "sticker": "脱发"},
    {"text": "曾经梦想仗剑走天涯\n现在只想躺平刷手机", "style": "扎心真实", "sticker": "躺平"},
    
    # 发疯文学类 (10-20 字)
    {"text": "我的精神状态：\n表面岁月静好 内心疯癫咆哮", "style": "发疯文学", "sticker": "发疯"},
    {"text": "别惹我 我今天很疯\n谁惹我我疯给谁看", "style": "发疯文学", "sticker": "发疯"},
    {"text": "我宣布 今天是我的发疯日\n谁都别拦我", "style": "发疯文学", "sticker": "发疯"},
    {"text": "情绪稳定？不存在的\n我选择原地爆炸", "style": "发疯文学", "sticker": "发疯"},
    {"text": "今天不想当正常人了\n我要当快乐的小疯子", "style": "发疯文学", "sticker": "发疯"},
    {"text": "谁说成年人必须情绪稳定\n我偏要撒野给你看", "style": "发疯文学", "sticker": "发疯"},
    
    # 清醒独立类 (15-25 字)
    {"text": "别等王子救场\n你自己就是千军万马", "style": "清醒独立", "sticker": "女神"},
    {"text": "剧本在自己手里\n别总等着别人来救场", "style": "清醒独立", "sticker": "女神"},
    {"text": "不做谁的公主 只做自己的女王\n剧本我写", "style": "清醒独立", "sticker": "女神"},
    {"text": "别困在小事里\n你可是要干大事的人", "style": "清醒独立", "sticker": "励志"},
    {"text": "后半生不长 别委屈自己\n剧本我自己写", "style": "清醒独立", "sticker": "励志"},
    {"text": "我们不需要被定义\n我们就是自己", "style": "清醒独立", "sticker": "女神"},
    {"text": "别转锦鲤了\n你自己就是那个行走的许愿池", "style": "清醒独立", "sticker": "励志"},
    
    # 开场白和结尾 (20-30 字)
    {"text": "橘子诗 ◡̈ᐝ\n今天又是元气满满的一天呢\n虽然实际上困得像条狗", "style": "开场白", "sticker": "可爱"},
    {"text": "橘子诗 ◡̈ᐝ\n存了半年的段子 今日终于营业\n各位请笑纳", "style": "开场白", "sticker": "搞笑"},
    {"text": "橘子诗 ◡̈ᐝ\n心情不好看看这里\n做永远快乐的在逃仙女", "style": "开场白", "sticker": "可爱"},
    {"text": "最后一条送给所有仙女\n我们不需要被定义\n我们就是自己 ✿", "style": "结尾", "sticker": "女神"},
    {"text": "今天的疯就发到这儿\n明天继续当个正常人 (大概) 🍊", "style": "结尾", "sticker": "可爱"},
    {"text": "存好这些文案\n关键时刻能救场也能救笑 💫", "style": "结尾", "sticker": "搞笑"},
]

# 评论库
COMMENTS_LIBRARY = {
    "搞笑自嘲": [
        {"nickname": "起床困难户", "content": "是我没错了"},
        {"nickname": "干饭王", "content": "外卖自由也是自由！"},
        {"nickname": "月光族", "content": "别骂了别骂了"},
        {"nickname": "减肥失败", "content": "人间真实"},
    ],
    "扎心真实": [
        {"nickname": "社畜", "content": "扎心了老铁"},
        {"nickname": "秃头少女", "content": "已经开始泡枸杞了"},
        {"nickname": "加班狗", "content": "破防了"},
        {"nickname": "躺平青年", "content": "至少你晒得起太阳"},
    ],
    "发疯文学": [
        {"nickname": "戏精本精", "content": "建议挂号"},
        {"nickname": "心理医生", "content": "这边建议住院"},
        {"nickname": "吃瓜群众", "content": "发疯带我一个"},
        {"nickname": "闺蜜", "content": "陪你一起疯"},
    ],
    "清醒独立": [
        {"nickname": "大女主", "content": "说得太好了！"},
        {"nickname": "独立女性", "content": "姐妹懂我"},
        {"nickname": "女神大人", "content": "收藏了！"},
        {"nickname": "真爱粉", "content": "永远支持你"},
    ],
    "开场白": [
        {"nickname": "真爱粉", "content": "终于等到更新！"},
        {"nickname": "吃瓜群众", "content": "前排围观"},
        {"nickname": "姐妹", "content": "太可爱了"},
    ],
    "结尾": [
        {"nickname": "收藏党", "content": "已存！"},
        {"nickname": "期待党", "content": "明天见！"},
        {"nickname": "铁粉", "content": "永远支持"},
    ],
}

# 昵称库 (确保"疯子病句ヾヾ"永远是第一个点赞者)
LIKERS_POOL = [
    "小仙女", "熬夜冠军", "干饭王", "社恐患者", "秃头少女",
    "月光族", "摸鱼大师", "单身狗", "减肥失败", "前任再见",
    "戏精本精", "躺平青年", "微胖界", "猪猪女孩", "仙女本仙",
    "女神大人", "起床困难户", "加班狗", "吃瓜群众", "闺蜜",
]

# ========== 工具函数 ==========
def load_json_file(file_path, default=None):
    """加载 JSON 文件"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return default if default else {}

def save_json_file(file_path, data):
    """保存 JSON 文件"""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_title_series(title):
    """识别标题系列"""
    if "偷一句" in title: return "偷一句系列"
    elif "这样发" in title: return "这样发系列"
    elif "赌你" in title: return "赌你系列"
    elif "超有梗" in title: return "超有梗系列"
    elif "大女主" in title: return "大女主系列"
    elif "松弛感" in title: return "松弛感系列"
    elif "清醒" in title: return "清醒通透系列"
    elif "旺自己" in title: return "旺自己系列"
    elif "发疯" in title or "癫" in title: return "发疯癫系列"
    elif "嘎嘎" in title: return "嘎嘎系列"
    elif "背梗" in title: return "背梗系列"
    elif "胡扯" in title: return "胡扯系列"
    elif "封神" in title: return "封神系列"
    elif "抄一句" in title: return "抄一句系列"
    return "其他"

def generate_title_v5():
    """生成 v5.0 风格标题 - 必须含"朋友圈"+"笑死"/"这样发\""""
    titles_data = load_json_file(TITLES_FILE, {})
    used_titles = [t["title"] for t in titles_data.get("used_titles", [])]
    
    # v5.0 标题模板 (必须含"朋友圈"和"笑死"或"这样发")
    title_templates = [
        "\"偷一句去笑死你的，朋友圈\"",
        "\"这样发笑死朋友圈\"",
        "\"存起来，心情不好时候看，笑死朋友圈\"",
        "\"抄一句去笑死你的，朋友圈\"",
        "\"赌你不敢发朋友圈的文案\"",
        "\"²⁰²⁶/₀₃.₈女神节这样发，去笑死朋友圈\"",
        "\"3.8 女神节这样发，句句笑死朋友圈\"",
        "\"超有梗的胡说八道搞笑文案，朋友圈\"",
        "\"法律允许，但纯纯有病的句子，朋友圈\"",
        "\"近期适合发疯的，朋友圈文案\"",
    ]
    
    # 过滤已使用的标题 (最近 10 个)
    available = [t for t in title_templates if t not in used_titles[-10:]]
    if not available:
        available = title_templates
    
    selected = random.choice(available)
    
    # 确保格式正确
    clean_title = selected.replace('"', '').replace('"', '')
    if len(clean_title.encode('utf-8')) > 60:
        while len(clean_title.encode('utf-8')) > 60:
            clean_title = clean_title[:-1]
    
    return '"' + clean_title + '"'

def generate_moments_local(count=18):
    """本地生成朋友圈文案 - 15-20 条，总字数 800-1000 字"""
    moments = []
    
    # 确保条数在范围内
    count = max(15, min(20, count))
    
    # 1. 开场白 (1 条)
    opening = [m for m in LOCAL_MOMENTS_LIBRARY if m["style"] == "开场白"]
    if opening:
        moments.append(random.choice(opening).copy())
    
    # 2. 搞笑自嘲 (4-5 条)
    funny = [m for m in LOCAL_MOMENTS_LIBRARY if m["style"] == "搞笑自嘲"]
    selected_funny = random.sample(funny, min(5, len(funny)))
    moments.extend(selected_funny)
    
    # 3. 扎心真实 (3-4 条)
    real = [m for m in LOCAL_MOMENTS_LIBRARY if m["style"] == "扎心真实"]
    selected_real = random.sample(real, min(4, len(real)))
    moments.extend(selected_real)
    
    # 4. 发疯文学 (3-4 条)
    crazy = [m for m in LOCAL_MOMENTS_LIBRARY if m["style"] == "发疯文学"]
    selected_crazy = random.sample(crazy, min(4, len(crazy)))
    moments.extend(selected_crazy)
    
    # 5. 清醒独立 (3-4 条)
    independent = [m for m in LOCAL_MOMENTS_LIBRARY if m["style"] == "清醒独立"]
    selected_independent = random.sample(independent, min(4, len(independent)))
    moments.extend(selected_independent)
    
    # 6. 结尾 (1-2 条)
    ending = [m for m in LOCAL_MOMENTS_LIBRARY if m["style"] == "结尾"]
    if ending:
        moments.append(random.choice(ending).copy())
    
    # 确保至少 15 条
    while len(moments) < 15:
        extra = random.choice(LOCAL_MOMENTS_LIBRARY).copy()
        if extra["style"] not in ["开场白", "结尾"]:
            moments.insert(len(moments)-1, extra)
    
    # 限制最多 20 条
    moments = moments[:20]
    
    # 为每条添加点赞者和评论
    for i, moment in enumerate(moments):
        # 点赞者 - "疯子病句ヾヾ"永远是第一个
        likers_count = random.randint(2, 4)
        other_likers = random.sample(LIKERS_POOL, likers_count)
        moment["likers"] = ["疯子病句ヾヾ"] + other_likers
        
        # 评论 - 根据风格选择
        style = moment.get("style", "搞笑自嘲")
        comments_list = COMMENTS_LIBRARY.get(style, COMMENTS_LIBRARY["搞笑自嘲"])
        comments_count = random.randint(1, 3)
        moment["comments"] = random.sample(comments_list, min(comments_count, len(comments_list)))
    
    # 计算总字数
    total_chars = sum(len(m["text"].replace("\n", "").replace(" ", "")) for m in moments)
    print(f"✅ 生成 {len(moments)} 条朋友圈，总字数约 {total_chars} 字")
    
    return moments

def get_meme_from_doutu(keyword):
    """从 doutupk.com 获取表情包"""
    try:
        url = f"https://www.doutupk.com/search?keyword={keyword}"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        resp = requests.get(url, headers=headers, timeout=10)
        if resp.status_code == 200:
            pattern = r'data-original="(https?://[^"]+)"'
            matches = re.findall(pattern, resp.text)
            if matches:
                return random.choice(matches[:5])
    except Exception as e:
        print(f"获取表情包失败：{e}")
    return None

def get_access_token():
    """获取微信 access_token"""
    try:
        result = subprocess.run([
            "curl", "-s", "-X", "POST", "https://api.weixin.qq.com/cgi-bin/stable_token",
            "-H", "Content-Type: application/json", "--noproxy", "*",
            "-d", json.dumps({"grant_type": "client_credential", "appid": APP_ID, "secret": APP_SECRET})
        ], capture_output=True, text=True, timeout=30)
        return json.loads(result.stdout).get("access_token", "")
    except Exception as e:
        print(f"获取 token 失败：{e}")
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
        print(f"下载图片失败：{e}")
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
        print(f"上传图片失败：{e}")
    return ""

def build_html(moments, avatar_url):
    """构建 135 编辑器格式 HTML"""
    html_parts = []
    
    for i, moment in enumerate(moments):
        text = moment.get("text", "").replace("\n", "<br>")
        likers = moment.get("likers", ["疯子病句ヾヾ"])
        comments = moment.get("comments", [])
        sticker_url = moment.get("sticker_url", "")
        
        # 确保第一个点赞者是"疯子病句ヾヾ"
        if likers and len(likers) > 0:
            likers[0] = "疯子病句ヾヾ"
        likers_text = "、".join(likers)
        
        # 评论 HTML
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
        
        # 两个点的按钮
        dots_button = '<span style="width:32px;height:20px;background:#f7f7f7;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;"><span style="width:4px;height:4px;background:#576b95;border-radius:50%;margin-right:3px;box-sizing:border-box;"></span><span style="width:4px;height:4px;background:#576b95;border-radius:50%;box-sizing:border-box;"></span></span>'
        
        # 46 个空格
        spaces = '&nbsp;' * 46
        
        # 评论区域
        comments_section = f'<section style="background:#f7f7f7;padding:10px;border-radius:6px;box-sizing:border-box;"><section style="font-size: 12px;color: #576b95;margin-bottom:8px;border-bottom:1px solid #e5e5e5;padding-bottom:8px;box-sizing:border-box;"><p style="margin: 0px;">❤️ {likers_text}</p></section>{comments_html}</section>'
        
        # 表情包
        sticker_section = f'<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 0px 0px 8px;"><img src="{sticker_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="300"/></section></section></section>' if sticker_url else ''
        
        moment_html = f'''<section data-role="paragraph" class="_135editor"><section style="box-sizing: border-box;text-align: justify;font-size: 16px;color: #3e3e3e;"><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"><section style="text-align: center;margin: 10px 0px;"><img src="{avatar_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;border-radius: 5px;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="800"/></section></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 14px 0px 0px;"><section style="font-size: 12px;color: #FF441E;"><p style="margin: 0px;"><strong>疯子病句ヾヾ</strong></p></section></section></section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: -15px 0px 5px;"><section style="font-size: 13px;letter-spacing: 0.5px;"><p style="margin: 0px;">{text}</p></section></section></section></section>{sticker_section}<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="font-size: 13px;color: #a0a0a0;"><p style="margin: 0px;">{time_text}{spaces}{dots_button}</p></section></section></section><section style="text-align: left;display: flex;flex-flow: row;margin-top:8px;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;">{comments_section}</section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="height: 1px;background: #f0f0f0;margin: 10px 0px;"></section></section></section></section></section>'''
        html_parts.append(moment_html)
    
    return "\n".join(html_parts)

def record_to_learning(title, moments, summary):
    """记录到学习系统"""
    titles_data = load_json_file(TITLES_FILE, {"used_titles": [], "title_patterns": {}})
    
    series = get_title_series(title)
    if series not in titles_data["title_patterns"]:
        titles_data["title_patterns"][series] = {"count": 0, "examples": []}
    
    titles_data["title_patterns"][series]["count"] += 1
    titles_data["title_patterns"][series]["examples"].append(title)
    titles_data["used_titles"].append({
        "title": title,
        "series": series,
        "date": datetime.datetime.now().isoformat(),
        "summary": summary
    })
    
    save_json_file(TITLES_FILE, titles_data)
    print(f"✅ 学习系统：已记录标题 (系列：{series})")

def main():
    """主函数"""
    print("="*60)
    print("微信公众号发布 - 本地生成版 v5.0")
    print("要求：15-20 条朋友圈，800-1000 字，v5.0 标题风格")
    print("="*60)
    
    # 1. 生成标题 (v5.0 风格)
    print("\n📝 生成标题 (v5.0 风格)...")
    title = generate_title_v5()
    print(f"标题：{title}")
    
    # 2. 生成朋友圈文案 (本地库)
    print("\n📝 生成朋友圈文案 (本地高质量库)...")
    moments = generate_moments_local(count=18)
    
    # 3. 生成摘要
    summary = f"{len(moments)}条朋友圈文案，涵盖自嘲扎心发疯独立，笑死朋友圈"
    if len(summary.encode('utf-8')) > 54:
        summary = summary[:18] + "..."
    print(f"摘要：{summary}")
    
    # 4. 记录到学习系统
    print("\n🧠 记录到学习系统...")
    record_to_learning(title, moments, summary)
    
    # 5. 获取 access_token
    print("\n🔑 获取 Access Token...")
    access_token = get_access_token()
    if not access_token:
        print("❌ 获取 Access Token 失败")
        return
    print(f"✅ Access Token 获取成功")
    
    # 6. 上传封面
    print("\n🖼️ 上传封面...")
    cover_data = load_json_file(COVER_LIBRARY, {"covers": []})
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
    cover_media_id = upload_image(access_token, cover_path, "thumb")
    if not cover_media_id:
        print("❌ 上传封面失败")
        return
    print(f"✅ 封面上传成功")
    
    # 7. 上传头像
    print("\n👤 上传头像...")
    avatar_url = upload_image(access_token, AVATAR_PATH, "image", return_url=True)
    if not avatar_url:
        print("❌ 上传头像失败")
        return
    print(f"✅ 头像上传成功：{avatar_url[:50]}...")
    
    # 8. 上传表情包
    print("\n😂 上传表情包...")
    for i, moment in enumerate(moments):
        keyword = moment.get("sticker", "搞笑")
        meme_url = get_meme_from_doutu(keyword)
        if meme_url:
            meme_path = download_image(meme_url)
            if meme_path:
                actual_url = upload_image(access_token, meme_path, "image", return_url=True)
                if actual_url:
                    moment["sticker_url"] = actual_url
                    print(f"  ✅ 表情包 {i+1} 上传成功 (关键词：{keyword})")
    
    # 9. 构建 HTML
    print("\n📄 构建 135 编辑器 HTML...")
    html_content = build_html(moments, avatar_url)
    print(f"✅ HTML 构建完成 ({len(html_content)} 字符)")
    
    # 10. 创建草稿
    print("\n📤 上传到微信草稿箱...")
    
    # 确保标题不超过 64 字节
    title_bytes = title.encode('utf-8')
    if len(title_bytes) > 64:
        while len(title.encode('utf-8')) > 64:
            title = title[:-1]
    
    # 确保摘要不超过 54 字节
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
    
    result_proc = subprocess.run([
        "curl", "-s", "-X", "POST", url,
        "-H", "Content-Type: application/json",
        "--noproxy", "*",
        "-d", json.dumps({"articles": articles}, ensure_ascii=False)
    ], capture_output=True, text=True, timeout=60)
    
    result = json.loads(result_proc.stdout)
    
    if "media_id" in result:
        media_id = result["media_id"]
        print(f"\n{'='*60}")
        print("🎉 发布成功！")
        print(f"{'='*60}")
        print(f"\n📌 标题：{title}")
        print(f"📊 条数：{len(moments)} 条朋友圈")
        print(f"📝 Media ID: {media_id}")
        print(f"\n✅ 任务完成！已上传到微信草稿箱")
    else:
        print(f"\n❌ 创建草稿失败：{result}")
    
    # 清理临时文件
    for f in [cover_path]:
        if f and os.path.exists(f):
            os.unlink(f)

if __name__ == "__main__":
    main()
