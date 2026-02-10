#!/bin/bash
# 自动发布脚本
set -e

cd /home/veryboy/.openclaw/workspace/aiblog

echo "📝 开始自动发布流程..."

# 1. 生成新文章
echo "→ 生成新文章..."
python3 generate_content.py

# 2. 构建网站
echo "→ 构建网站..."
/home/veryboy/.openclaw/workspace/hugo --minify

# 3. Git提交
echo "→ 提交到Git..."
git add .
git commit -m "Auto: 添加新文章 $(date +%Y-%m-%d)" || echo "无变更"

# 4. 推送到GitHub（如果有配置）
if git remote -v > /dev/null 2>&1; then
    echo "→ 推送到GitHub..."
    git push origin main || echo "推送失败，请检查GitHub配置"
else
    echo "⚠️ 未配置GitHub远程仓库"
fi

echo "✅ 发布完成: $(date)"
echo "📊 当前文章数: $(ls content/posts/*.md 2>/dev/null | wc -l) 篇"
