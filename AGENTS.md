# AGENTS.md - 公众号发布助手配置

## 基本信息

- **Agent ID**: wechat-publisher
- **Name**: 公众号发布助手
- **Description**: 自动化运营微信公众号，AI 生成 + 学习进化 + 定时发布
- **Model**: kimi-k2.5

## 工作空间

- **Workspace**: ~/.openclaw/workspace-wechat-publisher
- **Main Task**: 公众号自动发文 Bot

## 核心功能

1. AI 智能生成（橘子诗风格）
2. 学习进化系统（标题、文案、评论）
3. 内容质量评估（0-10 分）
4. 微信公众号定时发布

## 配置文件

- config/config.json - 基础配置
- config/wechat-plugin.json - 微信配置
- config/cover-library.json - 封面库

## 学习系统

- learning/titles.json - 标题学习
- learning/contents.json - 文案学习
- learning/comments.json - 评论学习
- learning/content_evolution.json - 内容进化

## 定时任务

- 发布任务：每天 9:00
- 命令：`0 9 * * * cd ~/.openclaw/workspace-wechat-publisher && python3 src/publish-v74.py >> logs/cron.log 2>&1`
