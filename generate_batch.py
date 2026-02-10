#!/usr/bin/env python3
"""
AI内容生成器 v3 - 批量生成多样化内容
"""
import os
import random
import datetime
import re

TOPICS_DATABASE = [
    # AI工具类
    {
        "title": "Midjourney v6 完全指南：从入门到商单",
        "category": "AI工具",
        "tags": ["Midjourney", "AI绘画", "设计"],
        "outline": ["v6新特性解析", "Prompt公式拆解", "参数调优技巧", "商单案例展示", "变现路径规划"]
    },
    {
        "title": "Claude 3.5 实战：比GPT-4更适合写长文",
        "category": "AI工具", 
        "tags": ["Claude", "写作", "AI对比"],
        "outline": ["Claude 3.5优势", "长文写作流程", "代码能力测试", "与GPT-4对比", "使用建议"]
    },
    # 效率类
    {
        "title": "Notion AI工作流：一个人抵一个团队",
        "category": "效率工具",
        "tags": ["Notion", "工作流", "知识管理"],
        "outline": ["系统架构设计", "数据库搭建", "自动化配置", "AI辅助写作", "团队协作"]
    },
    {
        "title": "AI+Excel：数据处理10倍速提升",
        "category": "效率技巧",
        "tags": ["Excel", "数据分析", "办公"],
        "outline": ["ChatGPT写公式", "自动生成图表", "数据清洗技巧", "VBA代码生成", "实战案例"]
    },
    # 副业类
    {
        "title": "用AI做短视频：一人公司月入3万模式",
        "category": "副业变现",
        "tags": ["短视频", "内容创业", "AI工具"],
        "outline": ["赛道选择", "AI生成脚本", "批量制作流程", "多平台分发", "变现模式"]
    },
    {
        "title": "AI+PPT代做：一单500元的副业项目",
        "category": "副业变现",
        "tags": ["PPT", "设计", "接单"],
        "outline": ["市场需求分析", "AI工具组合", "定价策略", "客户获取", "交付标准"]
    },
    # 编程类
    {
        "title": "Cursor编辑器：AI写代码实测体验",
        "category": "AI工具",
        "tags": ["编程", "Cursor", "开发"],
        "outline": ["Cursor介绍", "核心功能", "实测对比", "适用场景", "效率提升"]
    },
    {
        "title": "不会编程也能做App：AI无代码开发指南",
        "category": "AI工具",
        "tags": ["无代码", "App开发", "创业"],
        "outline": ["平台选择", "AI辅助设计", "开发流程", "测试发布", "推广变现"]
    },
    # 职场类
    {
        "title": "AI面试助手：offer拿到手软的秘诀",
        "category": "职场",
        "tags": ["面试", "求职", "AI工具"],
        "outline": ["简历优化", "模拟面试", "薪资谈判", "公司调研", "面试复盘"]
    },
    {
        "title": "AI时代必备：这5项能力让你不被淘汰",
        "category": "职场",
        "tags": ["职业发展", "AI时代", "技能"],
        "outline": ["提示词工程", "批判性思维", "创意能力", "跨领域整合", "人际沟通"]
    }
]

def generate_article(topic):
    """生成中等质量文章"""
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    
    content = f"""---
title: "{topic['title']}"
date: {today}T08:00:00+08:00
draft: false
tags: {topic['tags']}
categories: ["{topic['category']}"]
description: "{topic['title']}的详细教程和实战经验分享"
---

## 引言

在AI快速发展的今天，{topic['title'].split('：')[0]}已经成为很多人关注的热点。今天我将分享一些实用的方法和经验。

"""
    
    for i, section in enumerate(topic['outline'], 1):
        content += f"## {i}. {section}\n\n"
        
        # 为每个小节生成具体内容
        paragraphs = [
            f"**{section}**是整个流程中非常关键的一环。很多人在这个环节容易踩坑，今天我来详细说明。",
            
            f"首先，你需要明确目标。{section}不是一蹴而就的，需要分步骤执行。建议先从小范围测试开始，验证方法有效后再扩大规模。",
            
            "具体操作上，可以按照以下步骤：\\n\\n" +
            "- **准备工作**：收集必要的信息和工具\\n" +
            "- **执行阶段**：按照标准流程操作\\n" +
            "- **检查优化**：复盘结果并持续改进\\n",
            
            f"> 💡 **实用技巧**：在实际操作中，建议多准备几个备选方案。如果{section}遇到阻碍，可以快速切换到备选方案，避免时间浪费。",
            
            f"另外，{section}的效果往往取决于细节。很多看起来相似的操作，细微差别会导致完全不同的结果。建议记录每次操作的关键参数，方便对比优化。"
        ]
        
        content += "\\n\\n".join(paragraphs) + "\\n\\n"
    
    content += f"""## 总结

{topic['title']}是一个需要持续学习和实践的领域。希望今天的分享对你有帮助。

记住几个关键点：
- 不要急于求成，打好基础
- 多实践多总结
- 关注行业动态，及时更新方法
- 建立自己的工作流和知识库

如果你有任何问题，欢迎在评论区留言交流。

---
*持续分享AI工具和效率提升方法，关注我，一起进步*
"""
    
    return content

def main():
    # 随机选择3个不同主题
    selected = random.sample(TOPICS_DATABASE, min(3, len(TOPICS_DATABASE)))
    
    output_dir = "/home/veryboy/.openclaw/workspace/aiblog/content/posts"
    generated = []
    
    for topic in selected:
        content = generate_article(topic)
        
        date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        slug = re.sub(r'[^\w\s-]', '', topic['title']).strip().replace(' ', '-')
        filename = f"{date_str}-{slug[:45]}.md"
        filepath = os.path.join(output_dir, filename)
        
        # 避免重复
        counter = 1
        while os.path.exists(filepath):
            filename = f"{date_str}-{slug[:40]}-{counter}.md"
            filepath = os.path.join(output_dir, filename)
            counter += 1
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        generated.append({
            'file': filename,
            'title': topic['title'],
            'category': topic['category']
        })
    
    print(f"✅ 批量生成完成：{len(generated)} 篇文章")
    for g in generated:
        print(f"   📄 {g['title'][:30]}... [{g['category']}]")

if __name__ == "__main__":
    main()
