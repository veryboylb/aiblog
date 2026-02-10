#!/usr/bin/env python3
"""
AI内容生成器 v2 - 高质量详细文章
"""
import os
import random
import datetime
import re

ARTICLE_TEMPLATES = [
    {
        "title": "2026年最赚钱的5个AI副业，普通人也能月入过万",
        "category": "副业变现",
        "tags": ["副业", "AI赚钱", "自由职业"],
        "sections": [
            {
                "heading": "AI副业为什么这么火",
                "content": """2026年，AI工具已经成熟到普通人也能上手的程度。不需要编程基础，不需要设计天赋，只要会用AI，就能在业余时间赚到可观的收入。

数据显示，超过40%的自由职业者已经在使用AI工具提升效率，而其中18%的人完全依靠AI相关服务谋生。"""
            },
            {
                "heading": "副业一：AI文案代写",
                "content": """**市场需求**：中小企业、自媒体、电商卖家每天需要大量文案

**服务内容**：
- 小红书/抖音文案：30-100元/篇
- 公众号文章：100-500元/篇
- 产品详情页：200-800元/页
- 广告脚本：300-1000元/条

**操作步骤**：
1. 注册猪八戒、一品威客等平台接单
2. 用ChatGPT/Claude快速出稿
3. 人工润色提升质量
4. 建立固定客户群

**月收入预估**：3000-8000元（每天2-3单）"""
            },
            {
                "heading": "副业二：AI绘画接单",
                "content": """**市场需求**：头像定制、电商主图、绘本插画、LOGO设计

**热门平台**：
- Midjourney + 闲鱼/淘宝店铺
- Stable Diffusion 本地部署接私单
- 抖音/小红书发作品引流

**定价策略**：
- 头像定制：9.9-39.9元
- 电商主图：50-200元/张
- 绘本插画：500-2000元/套

**核心技巧**：
用ControlNet精准控制出图，这是AI绘画赚钱的关键分水岭。"""
            },
            {
                "heading": "副业三：AI视频代做",
                "content": """**市场需求**：企业宣传片、带货视频、知识科普

**工具组合**：
- 文案：ChatGPT
- 配音：ElevenLabs/讯飞
- 素材：Pexels + Runway Gen-2
- 剪辑：剪映自动字幕

**收费模式**：
- 30秒短视频：100-300元
- 2-3分钟中视频：500-1500元
- 5分钟以上长视频：2000元起

**效率提升**：熟练后30分钟出一条，批量接单价更低但走量。"""
            },
            {
                "heading": "副业四：AI培训课程",
                "content": """**市场现状**：AI技能需求爆发，但系统教程稀缺

**课程形式**：
- 录播课：一次制作，长期销售
- 直播课：互动性强，客单价高
- 一对一：800-2000元/小时

**平台选择**：
- 知识星球：社群运营
- 小鹅通：系统课程
- 抖音：引流获客

**内容建议**：
别讲原理，直接给SOP流程图。用户要的是"复制就能用"的方法。"""
            },
            {
                "heading": "副业五：AI工具推广",
                "content": """**商业模式**：Affiliate推广，赚取佣金

**高佣金平台**：
- ChatGPT Plus：推广返佣
- Midjourney：订阅分成
- Notion AI：推广返利
- 各类国产AI工具推广计划

**推广方式**：
- 写测评文章（SEO流量）
- 做对比视频（抖音/YouTube）
- 发使用教程（小红书/知乎）

**收益预估**：
头部推广者月入10万+，普通推广者月入3000-10000元。"""
            },
            {
                "heading": "新手入门建议",
                "content": """**第一周**：选定一个方向，深入学习2-3个核心工具
**第二周**：在平台发布3-5个作品，测试市场反应
**第三周**：优化服务流程，提升交付效率
**第四周**：建立客户群，开始稳定接单

**避坑指南**：
- 不要贪多，先精通一个领域
- 不要只依赖AI，人工润色是溢价关键
- 不要接低价单，会陷入恶性循环
- 一定要签合同，保护自身权益"""
            }
        ]
    },
    {
        "title": "ChatGPT进阶指南：10个Prompt技巧让你效率翻倍",
        "category": "AI工具",
        "tags": ["ChatGPT", "Prompt", "效率"],
        "sections": [
            {
                "heading": "为什么你的ChatGPT不好用",
                "content": """大多数人用ChatGPT就像用搜索引擎——丢一个问题，等一个答案。这不是AI的正确打开方式。

真正高效的使用者会把ChatGPT当作：
- 资深顾问（提供背景+明确目标）
- 执行助手（分步骤指令+格式要求）
- 迭代伙伴（多轮对话+持续优化）

掌握Prompt工程，输出质量提升10倍。"""
            },
            {
                "heading": "技巧一：角色设定法",
                "content": """**公式**：你是[身份]，拥有[经验]，请帮我[任务]

**示例对比**：

❌ 普通提问：
"帮我写一份产品介绍"

✅ 角色设定：
"你是一位有10年经验的互联网产品经理，擅长用户视角的产品描述。请为一款面向职场新人的AI写作助手写一段200字的产品介绍，要求：突出节省时间、降低写作门槛两个卖点，语言风格年轻有活力"

**效果差异**：
- 普通提问：泛泛而谈，需要自己大量修改
- 角色设定：直接可用，符合目标人群"""
            },
            {
                "heading": "技巧二： Few-Shot示例法",
                "content": """**原理**：给AI看例子，它就能模仿风格

**公式**：
```
请按照以下风格回复：

示例1：
输入：[内容]
输出：[期望格式]

示例2：
输入：[内容]  
输出：[期望格式]

现在请处理：
输入：[你的内容]
```

**实战应用**：
- 模仿特定作者的文风
- 保持多篇文章格式一致
- 处理结构化数据"""
            },
            {
                "heading": "技巧三：思维链提示",
                "content": """**适用场景**：复杂问题、逻辑推理、数学计算

**操作方法**：
在问题末尾加上"让我们一步步思考"

**示例**：
"一个水池有2个进水管和1个出水管。A管单独注满需6小时，B管需4小时，C管排空需3小时。三管同时打开，多久能注满？让我们一步步思考。"

**效果**：
AI会展示完整推理过程，而不是直接猜答案，准确率大幅提升。"""
            },
            {
                "heading": "技巧四：结构化输出",
                "content": """**需求**：让AI输出特定格式，方便后续使用

**常用指令**：
- "用Markdown格式输出"
- "以JSON格式返回"
- "用表格对比"
- "分点列出，每点前加emoji"

**高级玩法**：
```
请分析以下产品优缺点，并以以下格式输出：

## 优点
1. [优点1] - [具体说明]
2. [优点2] - [具体说明]

## 缺点  
1. [缺点1] - [影响程度]
2. [缺点2] - [影响程度]

## 购买建议
[适合人群] / [不适合人群] / [替代方案]
```"""
            },
            {
                "heading": "技巧五：逆向追问法",
                "content": """**问题**：AI给的答案不够深入怎么办？

**策略**：连续追问5个Why

**示例对话**：
- 你：为什么我的小红书笔记没流量？
- AI：可能是因为标题不够吸引人
- 你：什么样的标题才算吸引人？
- AI：需要包含数字、悬念、痛点
- 你：能给我3个具体的改写示例吗？
- AI：...[给出示例]
- 你：这些标题适合我的美妆赛道吗？
- AI：...[调整建议]

**原则**：
每次追问都基于上一轮回答，像剥洋葱一样层层深入。"""
            },
            {
                "heading": "更多高阶技巧速查",
                "content": """**技巧六：温度调节**
- 创意任务："用充满想象力的方式描述..."
- 严谨任务："用专业、客观的语气分析..."

**技巧七：约束条件**
- "在300字以内"
- "避免使用专业术语"  
- "确保12岁孩子能听懂"

**技巧八：负面提示**
- "不要包含..."
- "避免出现..."
- "确保不违背..."

**技巧九：多轮优化**
- 第一轮：生成初稿
- 第二轮："请优化这段话的可读性"
- 第三轮："加入一个具体案例"

**技巧十：Meta Prompt**
让AI帮你写Prompt：
"我想让AI帮我[任务]，请帮我设计一个高效的Prompt模板"""
            }
        ]
    }
]

def generate_detailed_article(template):
    """生成详细文章"""
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    
    content = f"""---
title: "{template['title']}"
date: {today}T08:00:00+08:00
draft: false
tags: {template['tags']}
categories: ["{template['category']}"]
description: "{template['title']}，详细实战指南"
---

"""
    
    # 添加目录
    content += "## 目录\n\n"
    for i, section in enumerate(template['sections'], 1):
        content += f"{i}. [{section['heading']}](#{i}-{section['heading'].replace(' ', '-').lower()})\n"
    content += "\n---\n\n"
    
    # 添加内容
    for i, section in enumerate(template['sections'], 1):
        content += f"## {i}. {section['heading']}\n\n"
        content += section['content'] + "\n\n"
    
    # 结尾
    content += """---

## 写在最后

如果你觉得这篇文章有帮助，欢迎收藏转发。

我会持续分享更多AI搞钱和效率提升的实战技巧。

有任何问题，评论区留言，看到都会回复。

**关注我，一起用AI改变生活。**
"""
    
    return content

def main():
    # 随机选择模板
    template = random.choice(ARTICLE_TEMPLATES)
    
    # 生成文章
    content = generate_detailed_article(template)
    
    # 生成文件名
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    slug = re.sub(r'[^\w\s-]', '', template['title']).strip().replace(' ', '-')
    filename = f"{date_str}-{slug[:40]}.md"
    
    # 保存文件
    output_dir = "/home/veryboy/.openclaw/workspace/aiblog/content/posts"
    filepath = os.path.join(output_dir, filename)
    
    # 检查是否已存在
    if os.path.exists(filepath):
        # 添加序号
        filename = f"{date_str}-{slug[:35]}-{random.randint(1,999)}.md"
        filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ 高质量文章已生成: {filename}")
    print(f"   标题: {template['title']}")
    print(f"   分类: {template['category']}")
    print(f"   字数: {len(content)} 字符")

if __name__ == "__main__":
    main()
