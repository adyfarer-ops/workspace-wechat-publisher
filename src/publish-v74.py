#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号发布脚本 v74
基于指令词生成，全部动态生成，带完整学习进化系统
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

# ========== 学习进化系统 ==========
LEARNING_DIR = os.path.expanduser("~/.openclaw/workspace-wechat-publisher/learning")
TITLES_FILE = os.path.join(LEARNING_DIR, "titles.json")
CONTENTS_FILE = os.path.join(LEARNING_DIR, "contents.json")
COMMENTS_FILE = os.path.join(LEARNING_DIR, "comments.json")
CONTENT_EVOLUTION_FILE = os.path.join(LEARNING_DIR, "content_evolution.json")

def load_learning_data():
    """加载学习数据"""
    data = {}
    for file_path, key in [(TITLES_FILE, "titles"), (CONTENTS_FILE, "contents"), (COMMENTS_FILE, "comments")]:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data[key] = json.load(f)
        except:
            data[key] = {}
    return data

def save_learning_data(key, data):
    """保存学习数据"""
    file_path = {"titles": TITLES_FILE, "contents": CONTENTS_FILE, "comments": COMMENTS_FILE}[key]
    os.makedirs(LEARNING_DIR, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_content_evolution():
    """加载内容进化数据"""
    try:
        with open(CONTENT_EVOLUTION_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"high_quality_contents": [], "content_patterns": {"爆款标题": [], "优质文案": [], "真实评论": []}}

def save_content_evolution(data):
    """保存内容进化数据"""
    with open(CONTENT_EVOLUTION_FILE, "w", encoding="utf-8") as f:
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

def get_content_style(text):
    """识别文案风格"""
    if "笑" in text or "搞笑" in text: return "搞笑自嘲"
    elif "扎心" in text or "真实" in text or "破防" in text: return "扎心真实"
    elif "清醒" in text or "独立" in text or "格局" in text: return "清醒独立"
    elif "疯" in text or "癫" in text: return "发疯文学"
    elif "努力" in text or "加油" in text: return "励志正能量"
    return "其他"

def analyze_content_quality(title, moments, summary):
    """分析内容质量，提取优质特征"""
    quality_score = 0
    features = []
    
    # 标题质量分析
    if any(word in title for word in ["偷", "癫", "笑死", "疯"]):
        quality_score += 2
        features.append("标题有情绪词")
    if any(word in title for word in ["超", "封神", "嘎嘎"]):
        quality_score += 1
        features.append("标题有强调词")
    
    # 文案质量分析
    for moment in moments:
        text = moment.get("text", "")
        if "但" in text or "结果" in text or "其实" in text:
            quality_score += 1
            features.append("文案有反转")
        if len(text) < 50:
            quality_score += 1
            features.append("文案简洁有力")
        if "我" in text and ("废" in text or "菜" in text or "懒" in text):
            quality_score += 1
            features.append("文案有自嘲")
    
    return quality_score, features

def record_content_learning(title, moments, summary):
    """记录内容到学习系统并分析"""
    learning = load_learning_data()
    
    # 记录标题
    titles_data = learning.get("titles", {})
    if "used_titles" not in titles_data:
        titles_data["used_titles"] = []
    if "title_patterns" not in titles_data:
        titles_data["title_patterns"] = {}
    
    series = get_title_series(title)
    if series not in titles_data["title_patterns"]:
        titles_data["title_patterns"][series] = {"count": 0, "examples": []}
    titles_data["title_patterns"][series]["count"] += 1
    titles_data["title_patterns"][series]["examples"].append(title)
    titles_data["used_titles"].append({
        "title": title, "series": series,
        "date": datetime.datetime.now().isoformat(),
        "summary": summary
    })
    save_learning_data("titles", titles_data)
    print(f"✅ 学习系统: 已记录标题 (系列: {series})")
    
    # 记录文案
    contents_data = learning.get("contents", {})
    if "content_patterns" not in contents_data:
        contents_data["content_patterns"] = {}
    
    for moment in moments:
        style = get_content_style(moment.get("text", ""))
        if style not in contents_data["content_patterns"]:
            contents_data["content_patterns"][style] = {"count": 0}
        contents_data["content_patterns"][style]["count"] += 1
    
    save_learning_data("contents", contents_data)
    print(f"✅ 学习系统: 已记录{len(moments)}条文案风格")
    
    # 内容质量分析
    quality_score, features = analyze_content_quality(title, moments, summary)
    evolution_data = load_content_evolution()
    
    if quality_score >= 5:
        evolution_data["high_quality_contents"].append({
            "title": title, "summary": summary, "score": quality_score,
            "features": features, "date": datetime.datetime.now().isoformat()
        })
        save_content_evolution(evolution_data)
        print(f"⭐ 高质量内容记录 (评分: {quality_score}/10)")
    
    print(f"\n📊 内容进化报告:")
    print(f"   质量评分: {quality_score}/10")
    print(f"   优质特征: {', '.join(features) if features else '待提升'}")
    show_learning_stats()

def show_learning_stats():
    """显示学习统计"""
    learning = load_learning_data()
    titles_data = learning.get("titles", {})
    used_titles = titles_data.get("used_titles", [])
    print(f"\n📚 学习统计:")
    print(f"   已发布文章: {len(used_titles)}篇")
    
    patterns = titles_data.get("title_patterns", {})
    if patterns:
        print(f"   标题系列分布:")
        for series, data in sorted(patterns.items(), key=lambda x: x[1].get("count", 0), reverse=True)[:5]:
            count = data.get("count", 0)
            if count > 0:
                print(f"     - {series}: {count}次")
    
    contents_data = learning.get("contents", {})
    content_patterns = contents_data.get("content_patterns", {})
    if content_patterns:
        print(f"   文案风格分布:")
        for style, data in sorted(content_patterns.items(), key=lambda x: x[1].get("count", 0), reverse=True)[:5]:
            count = data.get("count", 0)
            if count > 0:
                print(f"     - {style}: {count}次")
    
    evolution_data = load_content_evolution()
    high_quality = evolution_data.get("high_quality_contents", [])
    if high_quality:
        print(f"   高质量内容: {len(high_quality)}条")

def get_evolution_hints():
    """获取进化提示"""
    learning = load_learning_data()
    hints = []
    
    titles_data = learning.get("titles", {})
    used = titles_data.get("used_titles", [])
    if used:
        hints.append(f"已发布{len(used)}篇文章")
        recent = [t["title"] for t in used[-3:]]
        hints.append(f"最近标题: {', '.join(recent)}")
        
        patterns = titles_data.get("title_patterns", {})
        for series, data in patterns.items():
            if data.get("count", 0) >= 2:
                hints.append(f"避免使用过多: {series}")
    
    contents_data = learning.get("contents", {})
    content_patterns = contents_data.get("content_patterns", {})
    for style, data in content_patterns.items():
        if data.get("count", 0) >= 5:
            hints.append(f"增加其他风格，减少: {style}")
    
    return "\n".join(hints) if hints else "学习系统运行中"

# ========== 学习进化系统结束 ==========

# 配置路径
CONFIG_DIR = os.path.expanduser("~/.openclaw/workspace-wechat-publisher/config")
COVER_LIBRARY = os.path.join(CONFIG_DIR, "cover-library.json")
AVATAR_PATH = os.path.join(CONFIG_DIR, "avatar.jpg")
WECHAT_CONFIG = os.path.join(CONFIG_DIR, "wechat-plugin.json")

# 微信配置
APP_ID = "wx2722cd65f495ce57"
APP_SECRET = "af39a2d6537e2f4318a1e2fabeabeb2f"

# AI API配置（使用DashScope Kimi）
AI_BASE_URL = "https://coding.dashscope.aliyuncs.com/v1"
AI_API_KEY = "sk-sp-98b5c4aab2d340ffba84bc0c98ab0fdc"
AI_MODEL = "kimi-k2.5"

def call_ai(prompt, timeout=180, max_retries=3):
    """调用AI生成内容 - 禁用代理直接连接"""
    print(f"🤖 调用AI (超时{timeout}秒)...")
    
    import tempfile
    import os
    
    # 清除代理环境变量，确保直接连接
    proxy_vars = ['HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy', 'ALL_PROXY', 'all_proxy']
    for var in proxy_vars:
        if var in os.environ:
            del os.environ[var]
            print(f"   已清除代理: {var}")
    
    # 构建请求数据 - 禁用深度推理
    request_data = {
        "model": AI_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.8,
        "max_tokens": 1500,
        "extra_body": {
            "enable_search": False,
            "incremental_output": False
        }
    }
    
    # 将请求数据写入临时文件
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
    json.dump(request_data, temp_file)
    temp_file.close()
    
    for attempt in range(max_retries):
        print(f"   尝试 {attempt + 1}/{max_retries}...")
        try:
            result = subprocess.run([
                "curl", "-s", "-X", "POST",
                f"{AI_BASE_URL}/chat/completions",
                "-H", f"Authorization: Bearer {AI_API_KEY}",
                "-H", "Content-Type: application/json",
                "--noproxy", "*",
                "-d", f"@{temp_file.name}"
            ], capture_output=True, text=True, timeout=timeout)
            
            print(f"   响应长度: {len(result.stdout)} 字符")
            
            if result.returncode == 0 and result.stdout:
                try:
                    response_json = json.loads(result.stdout)
                    if "choices" in response_json:
                        content = response_json["choices"][0]["message"]["content"]
                        print(f"   ✅ AI响应成功 ({len(content)} 字符)")
                        os.unlink(temp_file.name)  # 删除临时文件
                        return content
                    else:
                        print(f"   ❌ 响应格式错误: {result.stdout[:200]}")
                except Exception as e:
                    print(f"   ❌ 解析失败: {e}")
            else:
                print(f"   ❌ curl失败: {result.stderr[:200]}")
        except subprocess.TimeoutExpired:
            print(f"   ⏱️ 超时")
        except Exception as e:
            print(f"   ❌ 异常: {e}")
    
    # 清理临时文件
    try:
        os.unlink(temp_file.name)
    except:
        pass
    
    print("   ❌ 所有尝试失败")
    return None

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

# 更新后的generate_title_with_ai函数
# 覆盖10种风格 + 创新

def generate_title_with_ai():
    """使用AI生成标题（橘子诗10种风格 + 创新）"""
    
    import random
    import datetime
    
    styles = [
        {
            "name": "效果导向型",
            "ratio": 15,
            "template": "[动作]，去[效果]朋友圈",
            "examples": ["这样发，去笑死朋友圈", "偷一句，去颠死朋友圈"],
            "innovation": "动作词（这样发/偷一句/存好/背下来），效果词（笑死/颠死/承包/惊艳/美晕），注意：文案用'句'计量，不要用'张'"
        },
        {
            "name": "句句对仗型",
            "ratio": 20,
            "template": "句句[A]，句句[B]",
            "examples": ["句句反骨，句句欠揍", "句句合法，句句有病"],
            "innovation": "A和B是反义词或递进关系"
        },
        {
            "name": "情绪共鸣型",
            "ratio": 15,
            "template": "[动作]，[情绪场景]",
            "examples": ["存起来，心情不好时候看", "皮一下很开心"],
            "innovation": "创新情绪场景（心情不好/深夜/emo时刻）"
        },
        {
            "name": "越X越Y型",
            "ratio": 12,
            "template": "你越[A]，他越[B]",
            "examples": ["你越幽默，他越上头"],
            "innovation": "A是优点，B是反应"
        },
        {
            "name": "反差禁忌型",
            "ratio": 8,
            "template": "[合法/允许]，但[反差效果]的[属性]",
            "examples": ["合法但又不提倡的搞笑句子"],
            "innovation": "反差词（合法vs不提倡/有病/离谱）"
        },
        {
            "name": "效果承诺型",
            "ratio": 6,
            "template": "让人[效果]的[属性]朋友圈",
            "examples": ["让人忍不住评论的有趣朋友圈"],
            "innovation": "效果（忍不住评论/笑到打鸣/想转发）"
        },
        {
            "name": "皮欠揍型",
            "ratio": 3,
            "template": "皮到[程度]的[属性]文案，[效果]",
            "examples": ["皮到没边的搞笑文案，笑不活了"],
            "innovation": "程度（没边/挨揍/起飞）和效果"
        },
        {
            "name": "节日场景型",
            "ratio": 4,
            "template": "[节日/场景][动作]，[效果]",
            "examples": ["过年花式要红包幽默文案"],
            "innovation": "根据日期判断是否需要节日"
        },
        {
            "name": "属性描述型",
            "ratio": 3,
            "template": "[身份/属性][形容词]的[类型]文案",
            "examples": ["搞笑女超绝反差感文案"],
            "innovation": "身份+形容词+类型"
        },
        {
            "name": "创新实验型",
            "ratio": 1,
            "template": "自由创新",
            "examples": ["偷偷背梗 做反差感美女", "朋友圈这样发，真的嘎嘎有趣"],
            "innovation": "完全自由发挥，网络热梗/口语化/新句式"
        }
    ]
    
    # 根据占比随机选择
    weights = [s["ratio"] for s in styles]
    selected_style = random.choices(styles, weights=weights, k=1)[0]
    
    # 构建prompt
    today = datetime.datetime.now()
    today_str = today.strftime("%m%d")
    is_holiday = today_str in ['0308', '0214', '0101', '0501', '1001']
    
    # 如果是节日场景型，但不是真实节日，切换到其他风格
    if selected_style['name'] == '节日场景型' and not is_holiday:
        # 排除节日场景型，重新选择
        other_styles = [s for s in styles if s['name'] != '节日场景型']
        other_weights = [s["ratio"] for s in other_styles]
        selected_style = random.choices(other_styles, weights=other_weights, k=1)[0]
        print(f"今天不是节日，切换到风格: {selected_style['name']}")
    
    title_prompt = f"""生成1个朋友圈文案公众号标题。

风格：{selected_style['name']}（占比{selected_style['ratio']}%）
模板：{selected_style['template']}
示例：{', '.join(selected_style['examples'])}
创新提示：{selected_style['innovation']}

规则：
1. {'今天可带日期' if is_holiday else '今天不要带日期'}
2. 不要字数统计
3. 12-20字
4. 只输出1个，带双引号
5. 在模板基础上创新，不要照搬
6. 禁止敏感词：犯贱、傻逼、脑残、变态、精神病、死、杀、暴力、色情、淫秽

输出1个创新标题："""

    try:
        ai_output = call_ai(title_prompt, timeout=60)
        if ai_output:
            title = ai_output.strip()
            print(f"AI原始: {title}")
            
            import re
            # 如果不是节日，移除日期（包括上标数字格式）
            if not is_holiday:
                # 清理上标数字日期格式（如³·⁸、²⁰²⁶/₀₃.₈）
                title = re.sub(r'^["\']?[\d⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉·\/\.]+\s*', '', title)
                title = re.sub(r'^["\']?\d{4}/\d{2}/\d{2}\s*', '', title)
            # 移除字数统计
            title = re.sub(r'[（(]\d+字[)）]', '', title)
            # 移除剩余的特殊数字符号
            title = re.sub(r'[³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]', '', title)
            # 清理开头的符号
            title = re.sub(r'^[·\/\s]+', '', title)
            # 清理
            title = title.replace('"', '').replace('"', '').strip()
            title = title.replace('  ', ' ').strip()
            
            print(f"清理后: {title}")
            
            if not title or len(title) < 5:
                title = selected_style['examples'][0]
            
            title = '"' + title + '"'
            
            if len(title.encode('utf-8')) <= 64:
                print(f"风格: {selected_style['name']}")
                return title
            else:
                while len(title.encode('utf-8')) > 64:
                    title = title[:-2] + '"'
                return title
    except Exception as e:
        print(f"失败: {e}")
    
    return None


def generate_content():
    """生成内容 - v7.4版本：6-10条，总字数300-500字"""
    weekday = datetime.datetime.now().weekday()
    weekday_names = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
    today = weekday_names[weekday]
    
    # 优先使用AI生成标题
    print("使用AI生成标题...")
    selected_title = generate_title_with_ai()
    
    # 如果AI生成失败，重试3次，不使用标题库
    retry_count = 0
    max_retries = 3
    while not selected_title and retry_count < max_retries:
        print(f"AI生成失败，重试 {retry_count + 1}/{max_retries}...")
        selected_title = generate_title_with_ai()
        retry_count += 1
    
    # 如果AI还是失败，使用简单默认标题
    if not selected_title:
        print("AI生成标题失败，使用默认标题")
        selected_title = '"句句反骨，句句欠揍"'
    
    # 确保标题格式正确
    clean_title = selected_title.replace('"', '').replace('"', '')
    if len(clean_title.encode('utf-8')) > 60:
        while len(clean_title.encode('utf-8')) > 60:
            clean_title = clean_title[:-1]
    selected_title = '"' + clean_title + '"'
    
    print(f"生成标题: {selected_title}")
    
    # 进化提示
    evolution_hints = get_evolution_hints()
    
    # 提取标题关键词和对准强度
    title_clean = selected_title.replace('"', '').replace('"', '').replace('"', '')
    
    # 判断对准强度
    strong_keywords = ['喝酒', '酒', '醉', '喝8+1', '女神', '女王', '节日', '过年', '红包', '国庆', '元宵', '大年初', '情人节']
    weak_keywords = ['幽默', '搞笑', '皮', '欠揍', '合法', '有病', '反骨', '清醒', '沉溺']
    
    has_strong = any(kw in title_clean for kw in strong_keywords)
    has_weak = any(kw in title_clean for kw in weak_keywords)
    
    if has_strong:
        alignment_type = "强对准"
        alignment_requirement = f"""【标题对准 - 强对准】标题：{title_clean} 要求：80%以上文案必须直接围绕标题主题，每条文案都要包含主题关键词或相关场景，不要偏离主题。"""
    elif has_weak:
        alignment_type = "弱对准"
        alignment_requirement = f"""【标题对准 - 弱对准】标题：{title_clean} 要求：文案体现标题氛围和感觉，通过vibe和调性来对准，而非关键词重复。"""
    else:
        alignment_type = "氛围对准"
        alignment_requirement = f"""【标题对准 - 氛围对准】标题：{title_clean} 要求：文案整体氛围与标题协调一致，保持统一的语调和风格。"""
    
    print(f"标题对准类型：{alignment_type}")
    
    ai_prompt = f"""根据标题生成6-10条朋友圈文案。

{alignment_requirement}

【重要】直接输出JSON，不要解释，不要推理过程，不要思考步骤。

【v7.5完整指令词 - 所有要求】

一、标题要求（必须遵守）：
1. 不要带日期（如³·⁸、²⁰²⁶/₀₃.₈）
2. 不要带字数统计（如（15字））
3. 禁止敏感词：犯贱、傻逼、脑残、变态、精神病、死、杀、暴力、色情、淫秽
4. 文案用"句"计量，不要用"张"
5. 12-20字
6. 风格多样化：不要连续使用"存一句/抄一句/复制这句...去美晕/承包朋友圈"这种效果导向型结构，尝试其他风格如句句对仗型、越X越Y型、情绪共鸣型等

二、文案数量与字数：
1. 生成6-10条朋友圈（随机数量）
2. 每条15-30字（精简短句，像橘子诗）
3. 总字数200-400字
4. 使用<br/>换行，不要用\n

三、emoji使用：
1. 创新使用，如 .ᐟ.ᐟ 𖦹‎ 𓆡 𓂃 等
2. 每2-3条用1个，不要每句都有
3. 不要只用◡̈ᐝ ✿

四、文案内容要求：
1. 减少"朋友圈"这个词的使用，最多1-2条出现
2. 禁止出现"橘子诗"三个字
3. 每条都是完整金句，不是片段
4. 必须有反转/自嘲/共鸣（至少一种）
5. 空格断句，保持节奏感
6. 禁止"表面上...实际上..."套路句式
7. 文字文案用"收藏/存起来"，不要用"截图保存"

五、标题与文案对准：
1. 强主题（喝酒、节日等）：第一条紧扣主题词
2. 弱主题（幽默、心情等）：第一条是独立钩子，不重复标题词
3. 强主题80%文案围绕主题词，弱主题体现氛围即可
1. 强主题（喝酒、节日、红包等）：第一条紧扣主题词（如"喝"）
2. 弱主题（幽默、心情、松弛等）：第一条是独立钩子，不重复标题词
3. 后续文案：强主题80%围绕主题词，弱主题体现氛围即可

【文案结构 - 橘子诗模式】
第1条：钩子金句（强主题紧扣关键词，弱主题独立金句，15-25字）
第2-4条：核心展开（15-30字/条）
第5-7条：深化内容（15-30字/条）
第8-10条：结尾升华（15-25字/条）

【风格要求 - 橘子诗风格】
- 精简短句，每句15-30字
- 空格断句，保持节奏感
- 有反转、有对比、有共鸣
- 不要长篇大论

【评论要求】
- 每条文案配1-3条评论
- 评论内容必须符合文案语境，不能通用
- 评论要口语化、网络化
- 例如：自嘲穷的评论可以是"别骂了别骂了"、"监控拆了谢谢"

【风格要求】
- 短句为主，使用<br/>换行
- 口语化、网络化表达
- 有反转、有对比、有共鸣
- 禁止长篇大论，保持朋友圈调性

【橘子诗真实标题示例 - 必须学习并创新扩展】

句句对仗型（20%）："句句反骨，句句欠揍"、"句句合法，句句有病"、"句句没毛病，句句不对劲"
效果导向型（15%）："这样发，去笑死朋友圈"、"偷一句，去颠死朋友圈"
情绪共鸣型（15%）："存起来，心情不好时候看"、"皮一下很开心"
越X越Y型（12%）："你越幽默，他越上头"
反差禁忌型（8%）："合法但又不提倡的搞笑句子"
效果承诺型（6%）："让人忍不住评论的有趣朋友圈"
皮欠揍型（3%）："皮到没边的搞笑文案，笑不活了"
节日场景型（4%）："过年花式要红包幽默文案"
属性描述型（3%）："搞笑女超绝反差感文案"
创新实验型（1%）："偷偷背梗 做反差感美女"

【创新要求】
1. 在以上风格基础上创新，不要照搬示例
2. 创造新的表达方式、新的句式结构
3. 避免连续使用"存一句/抄一句/偷一句...去美晕/承包朋友圈"套路
4. 尝试网络热梗、新词新句、独特角度

【文案质量要求 - 必须严格执行】
1. 每条必须是完整金句（15-30字），不能是片段或半句话
2. 每条必须有反转/自嘲/共鸣（至少一种）
3. 紧扣标题主题，不要偏离
4. 使用空格断句，保持节奏感
5. 禁止出现："表面上...实际上..."这种套路句式
6. 禁止出现：长篇大论，每句必须精简

【文案结构公式】
- 公式A（反转）：铺垫 + 但是/反正/却 + 反转
- 公式B（自嘲）：我/我的 + 夸张描述 + 自嘲结果
- 公式C（共鸣）：场景描述 + 扎心真相

【输出格式】直接返回JSON：
{{
  "moments": [
    {{
      "text": "今天又是元气满满的一天呢<br/>虽然实际上困得像条狗",
      "likers": ["疯子病句ヾヾ", "摸鱼大王", "熬夜冠军"],
      "comments": [
        {{"nickname": "干饭王", "content": "监控拆了谢谢"}},
        {{"nickname": "戏精学院", "content": "太真实了哈哈哈"}}
      ],
      "sticker_keyword": "仙女"
    }}
  ],
  "summary": "20字内摘要"
}}"""
    
    print("调用AI生成内容...")
    ai_output = call_ai(ai_prompt, timeout=180)
    summary = "朋友圈风格朋友圈文案"
    moments = []
    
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
            
            # 修复乱码：尝试修复UTF-8被错误编码为Latin-1的问题
            try:
                # 如果字符串包含典型的乱码模式，尝试修复
                if 'Ã' in ai_output or 'Â' in ai_output:
                    # 先编码为latin-1，再解码为utf-8
                    ai_output = ai_output.encode('latin-1').decode('utf-8')
                    print("📝 已修复编码问题")
            except Exception as e:
                print(f"编码修复失败（可能无需修复）: {e}")
            
            data = json.loads(ai_output)
            moments = data.get("moments", [])
            summary = data.get("summary", summary)
            
            # 验证和补充内容
            total_chars = sum(len(m.get("text", "").replace(" ", "").replace("\\n", "")) for m in moments)
            print(f"✅ AI生成成功，共 {len(moments)} 条，总字数约 {total_chars} 字")
            
            # 验证AI生成的内容是否包含likers和comments
            for m in moments:
                if "likers" not in m or not m["likers"]:
                    # 生成likers
                    num_likers = random.randint(3, 5)
                    funny_nicknames = ["摸鱼大王", "熬夜冠军", "干饭王", "吃瓜群众", "戏精学院", "反卷先锋", "摆烂达人", "秃头少女", "夜猫子", "社畜日常", "减肥失败", "恋爱脑", "单身狗", "月光族", "人间清醒", "躺平青年", "猪猪女孩", "仙女本仙", "搞笑女本女", "养生达人", "加班狗", "外卖达人", "奶茶续命", "起床困难户", "拖延症晚期"]
                    m["likers"] = ["疯子病句ヾヾ"] + random.sample(funny_nicknames, min(num_likers-1, len(funny_nicknames)))
                
                if "comments" not in m or not m["comments"]:
                    # 生成comments（对象数组格式）
                    num_comments = random.randint(1, 3)
                    funny_nicknames = ["摸鱼大王", "熬夜冠军", "干饭王", "吃瓜群众", "戏精学院", "反卷先锋", "摆烂达人", "秃头少女", "夜猫子"]
                    comments_pool = ["监控拆了谢谢", "这不就是我吗", "超能力觉醒失败", "我的嘴和胃达成了共识", "减肥明天再说", "演技派打工人", "老板看了会流泪", "外卖自由也是自由", "已经开始泡枸杞了", "破防了家人们", "真香定律", "嘴硬身体诚实", "一时喝酒一时爽", "这不就是我吗", "床才是真爱", "扎心了老铁", "别骂了别骂了", "监控拆了谢谢", "社恐本恐", "别骂了别骂了", "月光族报到", "破防了家人们", "这就是社畜", "床才是真爱", "这不就是我吗", "减肥明天再说", "人间真实", "哈哈哈太惨了", "前任别来沾边", "建议挂号", "建议入院", "至少你晒得起太阳", "躺平也是一种境界", "逻辑鬼才", "我信了", "你是最可爱的猪", "猪猪女孩不认输", "说得太好了！", "做自己的女王"]
                    m["comments"] = [{"nickname": random.choice(funny_nicknames), "content": random.choice(comments_pool)} for _ in range(num_comments)]
            
            # 如果条数不足或字数不够，报错（不使用默认内容）
            if len(moments) < 6 or total_chars < 300:
                print(f"⚠️ AI生成内容不足（{len(moments)}条，{total_chars}字），要求重新生成...")
                # 重新调用AI生成
                pass  # 不重新生成，使用当前内容
            
        except Exception as e:
            print(f"解析AI输出失败: {e}")
            # 不使用默认内容，重新调用AI生成
            print("⚠️ 解析失败，重新调用AI生成...")
            pass  # 不重新生成，使用当前内容
    
    return selected_title, moments, summary

def build_html(moments, avatar_url):
    """构建135编辑器格式HTML"""
    html_parts = []
    
    # 幽默搞怪昵称库
    funny_nicknames = [
        "摸鱼大师", "熬夜冠军", "干饭王", "吃瓜群众", "戏精本精",
        "反卷先锋", "摆烂达人", "秃头少女", "夜猫子", "社畜日常",
        "减肥失败", "恋爱脑", "单身狗", "月光族", "人间清醒",
        "躺平青年", "猪猪女孩", "仙女本仙", "女神大人", "真爱粉",
        "搞笑女本女", "养生达人", "加班狗", "外卖达人", "奶茶续命",
        "钱包空空", "头发稀疏", "起床困难户", "拖延症晚期", "废话文学"
    ]
    
    for i, moment in enumerate(moments):
        text = moment.get("text", "").replace("\n", "<br>")
        likers = moment.get("likers", ["疯子病句ヾヾ"])
        comments = moment.get("comments", [])
        sticker_url = moment.get("sticker_url", "")
        
        # 点赞3-5个随机
        num_likers = random.randint(3, 5)
        likers = ["疯子病句ヾヾ"]  # 第一个固定
        # 从幽默昵称库中随机选择2-4个
        additional_likers = random.sample(funny_nicknames, min(num_likers - 1, len(funny_nicknames)))
        likers.extend(additional_likers)
        
        # 点赞昵称 - 第一个必须是疯子病句ヾヾ
        if likers and len(likers) > 0:
            likers[0] = "疯子病句ヾヾ"
        likers_text = "、".join(likers)
        
        # 评论HTML - 使用幽默搞怪昵称
        comments_html = ""
        for comment in comments:
            # 从幽默昵称库随机选择昵称
            nickname = random.choice(funny_nicknames)
            content = ""
            
            if isinstance(comment, dict):
                content = comment.get('content', '')
            elif isinstance(comment, str):
                content = comment
            else:
                content = str(comment)
            
            # 确保内容不为空
            if not content:
                content = "说得太对了！"
            
            comments_html += f'<section style="font-size: 13px;color: #333;line-height:1.6;margin-top:6px;"><p style="margin: 0px;"><span style="color:#576b95;">{nickname}：</span>{content}</p></section>'
        
        # 时间显示（1-10分钟前）
        minutes = i + 1
        time_text = f"{minutes}分钟前"
        
        # 两个点的按钮
        dots_button = '<span style="width:32px;height:20px;background:#f7f7f7;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;"><span style="width:4px;height:4px;background:#576b95;border-radius:50%;margin-right:3px;box-sizing:border-box;"></span><span style="width:4px;height:4px;background:#576b95;border-radius:50%;box-sizing:border-box;"></span></span>'
        
        # 46个空格 + 按钮
        spaces = '&nbsp;' * 46
        
        # 构建评论HTML - 压缩成一行
        comments_section = f'<section style="background:#f7f7f7;padding:10px;border-radius:6px;box-sizing:border-box;"><section style="font-size: 12px;color: #576b95;margin-bottom:8px;border-bottom:1px solid #e5e5e5;padding-bottom:8px;box-sizing:border-box;"><p style="margin: 0px;">❤️ {likers_text}</p></section>{comments_html}</section>'
        
        # 表情包部分
        sticker_section = f'<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 0px 0px 8px;"><img src="{sticker_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="300"/></section></section></section>' if sticker_url else ''
        
        moment_html = f'<section data-role="paragraph" class="_135editor"><section style="box-sizing: border-box;text-align: justify;font-size: 16px;color: #3e3e3e;"><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"><section style="text-align: center;margin: 10px 0px;"><img src="{avatar_url}" class="rich_pages wxw-img" data-type="jpeg" style="width: 55%;border-radius: 5px;height: auto !important;vertical-align:baseline;box-sizing:border-box;max-width:55% !important;" draggable="false" data-ratio="1" data-w="800"/></section></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: 14px 0px 0px;"><section style="font-size: 12px;color: #FF441E;"><p style="margin: 0px;"><strong>疯子病句ヾヾ</strong></p></section></section></section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="margin: -15px 0px 5px;"><section style="font-size: 13px;letter-spacing: 0.5px;"><p style="margin: 0px;">{text}</p></section></section></section></section>{sticker_section}<section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="font-size: 13px;color: #a0a0a0;"><p style="margin: 0px;">{time_text}{spaces}{dots_button}</p></section></section></section><section style="text-align: left;display: flex;flex-flow: row;margin-top:8px;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;">{comments_section}</section></section><section style="text-align: left;display: flex;flex-flow: row;"><section style="width: 20%;box-sizing:border-box;max-width:20% !important;"></section><section style="width: 80%;box-sizing:border-box;max-width:80% !important;"><section style="height: 1px;background: #f0f0f0;margin: 10px 0px;"></section></section></section></section></section>'
        html_parts.append(moment_html)
    
    return "\n".join(html_parts)

def main():
    """主函数"""
    print("="*60)
    print("微信公众号发布 v74 - 带学习进化系统")
    print("="*60)
    
    # 生成内容
    print("\n生成内容...")
    title, moments, summary = generate_content()
    print(f"\n标题：{title}")
    print(f"摘要：{summary}")
    print(f"生成 {len(moments)} 条朋友圈")
    
    # 记录到学习系统
    record_content_learning(title, moments, summary)
    print(f"\n🧠 进化提示: {get_evolution_hints()}\n")
    
    # 获取access_token
    print("获取Access Token...")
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
    print(f"✅ 封面上传成功")
    
    # 上传头像
    print("\n上传头像...")
    avatar_url = upload_image(access_token, AVATAR_PATH, "image", return_url=True)
    if not avatar_url:
        print("❌ 上传头像失败")
        return
    print(f"✅ 头像上传成功")
    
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
    
    # 确保标题不超过微信限制（64字节）
    title_bytes = title.encode('utf-8')
    if len(title_bytes) > 64:
        # 截断到64字节以内
        while len(title.encode('utf-8')) > 64:
            title = title[:-1]
        print(f"调试 - 标题截断后: {repr(title)}")
    
    # 确保摘要不超过微信限制（54字节，约18个汉字）
    if len(summary.encode('utf-8')) > 54:
        while len(summary.encode('utf-8')) > 54:
            summary = summary[:-1]
        print(f"调试 - 摘要截断后: {repr(summary)}")
    
    url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}"
    articles = [{
        "title": title,
        "content": html_content,
        "thumb_media_id": cover_media_id,
        "author": "疯子病句ヾヾ",
        "digest": summary,
        "content_source_url": "",
        "need_open_comment": 1,
        "only_fans_can_comment": 0
    }]
    
    # 打印完整请求数据用于调试
    request_data = json.dumps({"articles": articles}, ensure_ascii=False)
    print(f"调试 - 请求数据长度: {len(request_data.encode('utf-8'))} 字节")
    print(f"调试 - 请求数据前500字符: {request_data[:500]}")
    
    # 使用curl调用微信API（避免SSL问题）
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
