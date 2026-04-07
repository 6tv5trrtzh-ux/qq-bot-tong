#!/bin/bash

# ngrok 启动脚本
# 用于为 QQ 机器人网关进行内网穿透

echo "╔════════════════════════════════════════╗"
echo "║  ngrok 内网穿透 - QQ 机器人网关      ║"
echo "╚════════════════════════════════════════╝"
echo ""

# 检查 ngrok 是否安装
if ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok 未安装"
    echo "正在安装..."
    brew install ngrok
    if [ $? -ne 0 ]; then
        echo "❌ 安装失败，请手动安装："
        echo "   brew install ngrok"
        exit 1
    fi
fi

echo "✓ ngrok 已就绪"
echo ""
echo "启动穿透隧道..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 启动 ngrok，端口 9999
ngrok http 9999

# ngrok 会在控制台显示外网 URL
# 例如：https://abc123.ngrok.io
# 
# 将这个 URL 复制到 QQ 机器人后台配置中：
# 回调地址：https://abc123.ngrok.io/webhook/qq
