#!/bin/bash
# 启动本地预览服务器
cd /home/veryboy/.openclaw/workspace/aiblog
../hugo server --bind 0.0.0.0 --port 1313 --baseURL http://$(hostname -I | awk '{print $1}'):1313 --appendPort=false &
echo "🌐 博客地址: http://$(hostname -I | awk '{print $1}'):1313"
