#!/usr/bin/env python3
"""
AI内容生成器 - 自动生成博客文章
"""
import os
import random
import datetime
import re

# 内容库
TOPICS = [
    {
        "title": "用ChatGPT做副业，月入5000的5个方法",
        "tags": ["副业", "赚钱", "ChatGPT"],
        "category": "副业变现",
        "outline": [
            "代写文案/论文",
            "AI绘画接单",
            "做小红书/知乎账号",
            "开发小工具卖",
            "做AI培训课程"
        ]
    },
    {
        "title": "Notion+AI：搭建你的第二大脑",
        "tags": ["Notion", "效率", "知识管理"],
        "category": "效率工具",
        "outline": [
            "为什么需要第二大脑",
            "Notion基础设置",
            "AI自动整理笔记",
            "工作流程自动化",
            "实战案例分享"
        ]
    },
    {
        "title": "Claude 3.5 vs GPT-4：谁是2026年最强AI？",
        "tags": ["AI对比", "Claude", "GPT-4"],
        "category": "AI工具",
        "outline": [
            "编程能力对比",
            "中文理解测试",
            "长文本处理",
            "性价比分析",
            "选择建议"
        ]
    },
    {
        "title": "AI自动写周报，领导都夸我写得好",
        "tags": ["职场", "自动化", "Prompt"],
        "category": "效率技巧",
        "outline": [
            "周报痛点分析",
            "AI prompt设计",
            "一键生成模板",
            "数据自动填充",
            "真实案例对比"
        ]
    },
    {
        "title": "零基础用AI做视频，30分钟出一条",
        "tags": ["视频", "AI工具", "内容创作"],
        "category": "内容创作",
        "outline": [
            "AI写脚本",
            "AI生成配音",
            "AI自动剪辑",
            "批量生产流程",
            "平台分发技巧"
        ]
    }
]

def generate_article(topic):
    """生成文章正文"""
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    
    content = f"""---
title: "{topic['title']}"
date: {today}T08:00:00+08:00
draft: false
tags: {topic['tags']}
categories: ["{topic['category']}"]
description: "{topic['title']}，实测有效的方法分享"
---

## 前言

今天分享一个近期实测有效的方法，希望能帮到你。

"""
    
    # 根据大纲生成内容
    for i, point in enumerate(topic['outline'], 1):
        content += f"## {i}. {point}\n\n"
        content += f"这里详细展开说明**{point}**的具体操作步骤和注意事项。\n\n"
        content += "- 第一步：做好准备工作\n"
        content += "- 第二步：执行核心操作\n"
        content += "- 第三步：优化和调整\n\n"
        content += "> 💡 **小贴士**：实际操作中要注意细节，多试几次就熟练了。\n\n"
    
    content += """## 总结

以上就是今天的分享，希望对你有帮助。

如果你有更好的方法，欢迎在评论区交流。

---
*关注我，每天分享 AI 搞钱和效率提升技巧*
"""
    
    return content

def main():
    # 随机选择一个主题
    topic = random.choice(TOPICS)
    
    # 生成文章
    content = generate_article(topic)
    
    # 生成文件名
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    slug = re.sub(r'[^\w\s-]', '', topic['title']).strip().replace(' ', '-')
    filename = f"{date_str}-{slug[:30]}.md"
    
    # 保存文件
    output_dir = "/home/veryboy/.openclaw/workspace/aiblog/content/posts"
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ 文章已生成: {filename}")
    print(f"   标题: {topic['title']}")
    print(f"   分类: {topic['category']}")
    print(f"   路径: {filepath}")

if __name__ == "__main__":
    main()
