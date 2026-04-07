#!/bin/bash

# 部署检查清单

cat << 'EOF'
╔════════════════════════════════════════════════════════════╗
║          部署前检查清单 - 准备上线                       ║
╚════════════════════════════════════════════════════════════╝

✅ 本地测试完成：
  • 童锦程 AI 服务运行中 (localhost:8888)
  • QQ 网关服务运行中 (localhost:9999)
  • 代码已上传到 Git

✅ 代码已准备：
  • Procfile - 告诉 Railway 如何启动
  • requirements.txt - Python 依赖
  • .env - QQ 凭证配置
  • local_server.py - 本地 AI 服务（支持 PORT 环境变量）
  • qq_bot_server.py - QQ 网关（支持 PORT 环境变量）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

下面是三步上线的具体操作：

第一步：上传到 GitHub（5 分钟）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 访问 GitHub
   https://github.com/new

2. 创建新仓库
   • 仓库名：qq-bot-tong
   • 描述：QQ Bot with Tong Jincheng AI
   • 选择 Public

3. 获取仓库 URL
   点击 "Code" → 复制 HTTPS URL
   例如：https://github.com/你的用户名/qq-bot-tong.git

4. 本地推送代码
   cd ~/qq-bot
   git remote add origin https://github.com/你的用户名/qq-bot-tong.git
   git push -u origin main

   等待推送完成

5. 验证
   访问你的仓库，确认代码已上传

✅ 完成后继续第二步


第二步：在 Railway 部署（5 分钟）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 访问 Railway
   https://railway.app

2. 用 GitHub 账号登录
   点击 "Login with GitHub"
   授权 Railway 访问你的 GitHub

3. 创建新项目
   点击 "Create new project"

4. 选择部署方式
   点击 "Deploy from GitHub"

5. 选择仓库
   找到 "qq-bot-tong" 仓库
   点击 "Deploy Now"

6. 等待部署
   Railway 会：
   • 自动检测到 Python 项目
   • 读取 Procfile 和 requirements.txt
   • 安装依赖
   • 启动应用
   
   大约 3-5 分钟完成

7. 获取公网 URL
   部署完成后，Railway 会显示：
   "https://qq-bot-tong.railway.app"
   
   记下这个 URL！

✅ 记好 URL，继续第三步


第三步：配置 QQ 官方机器人回调（5 分钟）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 访问 QQ 机器人开发平台
   https://q.qq.com/

2. 登录并进入开发者中心
   登录你的 QQ 账号

3. 找到你的机器人
   开发者中心 → 机器人管理
   找到 App ID 为 1903791182 的机器人

4. 配置 Webhook
   点击机器人 → 机器人配置
   找到 "事件订阅" 或 "Webhook"

5. 填写回调地址
   回调地址：https://qq-bot-tong.railway.app/webhook/qq
   
   ⚠️ 重要：替换 "qq-bot-tong" 为你的实际 Railway 应用名称
   如果 Railway 给你的 URL 是 https://abc123.railway.app
   那么填写：https://abc123.railway.app/webhook/qq

6. 选择订阅事件
   必须勾选：
   ☑️ MESSAGE_CREATE（频道消息）
   ☑️ DIRECT_MESSAGE_CREATE（私聊消息）

7. 验证并保存
   QQ 官方会向你的服务器发送验证请求
   如果返回正确的 200 响应，就验证成功

✅ 完成！


测试机器人
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 在 QQ 频道中给机器人发送消息

2. 例如发送：
   "我喜欢一个女孩，她对我忽冷忽热，怎么办？"

3. 机器人会用童锦程的风格回复：
   "兄弟，我来帮你分析一下：
   🔑 核心框架：如果你不确定她喜欢你，那她就是不喜欢你。
   真正喜欢你的人，你不会有这个问题。她的行为说明一切。
   ..."

如果一切顺利，恭喜！QQ 机器人已成功上线！🎉

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

常见问题
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q: 无法推送到 GitHub
A: 检查是否：
   1. 有 GitHub 账号
   2. 生成了 Personal Access Token
   3. URL 正确

Q: Railway 部署失败
A: 查看日志：
   Railway 后台 → Deployments → 失败的部署 → Logs
   查看错误信息

Q: QQ 验证失败
A: 检查：
   1. Railway 应用是否在运行
   2. 回调 URL 是否正确
   3. Token 是否正确（在 .env 文件中）

Q: 机器人不回复消息
A: 检查清单：
   1. 机器人是否被邀请到你的频道
   2. Railway 日志是否有错误
   3. QQ 后台是否正确配置了回调

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

帮助资源
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

本地测试：
  http://localhost:8888

详细文档：
  ~/qq-bot/RAILWAY_DEPLOYMENT.md

快速指南：
  ~/qq-bot/QUICK_START.py

现在开始部署吧！⚡

EOF
