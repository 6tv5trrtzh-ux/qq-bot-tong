#!/bin/bash

# 完整的系统启动脚本
# 同时启动：本地 AI 服务 + QQ 网关 + ngrok 穿透

echo "╔═══════════════════════════════════════════════════╗"
echo "║  童锦程 AI 机器人 - 完整启动脚本               ║"
echo "╚═══════════════════════════════════════════════════╝"
echo ""

cd ~/qq-bot

# 终端 1 - 启动本地 AI 服务
echo "启动本地 AI 服务 (localhost:8888)..."
python3 local_server.py &
AI_PID=$!
echo "✓ AI 服务 PID: $AI_PID"
sleep 2

# 终端 2 - 启动 QQ 网关
echo ""
echo "启动 QQ 机器人网关 (localhost:9999)..."
python3 qq_bot_server.py &
QQ_PID=$!
echo "✓ QQ 网关 PID: $QQ_PID"
sleep 2

# 终端 3 - 启动 ngrok
echo ""
echo "启动 ngrok 内网穿透..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "ngrok 启动后，你将看到类似的输出："
echo "  Forwarding   https://abc123.ngrok.io -> http://localhost:9999"
echo ""
echo "复制 'https://abc123.ngrok.io' 这个地址，"
echo "粘贴到 QQ 机器人后台的回调地址配置中"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

ngrok http 9999

# 清理
trap "kill $AI_PID $QQ_PID" EXIT
