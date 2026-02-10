#!/bin/bash
# 自动构建部署脚本
cd /home/veryboy/.openclaw/workspace/aiblog
/home/veryboy/.openclaw/workspace/hugo --minify
echo "✅ 构建完成: $(date)"
