"""
QQ 机器人 + 童锦程 AI
Railway.app 部署指南（完整步骤）
"""

guide = """
╔════════════════════════════════════════════════════════════╗
║     部署到 Railway.app（推荐 - 5分钟搞定）              ║
╚════════════════════════════════════════════════════════════╝

为什么选择 Railway？
✓ 免费 $5/月额度（足够）
✓ 自动部署（连接 GitHub）
✓ 支持 Python
✓ 自动获得公网 URL
✓ 简单易用

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

第一步：准备代码
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 在 GitHub 创建仓库
   https://github.com/new
   
   仓库名：qq-bot-tong
   选择 Public

2. 本地上传代码
   cd ~/qq-bot
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/你的用户名/qq-bot-tong.git
   git push -u origin main

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

第二步：在 Railway 上部署
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 访问 Railway
   https://railway.app
   
2. 注册/登录（可用 GitHub 账号）

3. 点击 "Create new project"

4. 选择 "Deploy from GitHub"
   • 授权 GitHub
   • 选择你的仓库 "qq-bot-tong"

5. 配置环境变量
   Railway 会自动检测到 Python 项目
   点击 "Variables" 添加：
   
   QQ_BOT_APP_ID=1903791182
   QQ_BOT_TOKEN=a6QWP4XnpeFcmiQu

6. 等待部署
   Railway 会自动构建和部署
   大约 2-3 分钟完成

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

第三步：获取公网 URL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

部署完成后，Railway 会生成公网 URL，例如：
  https://qq-bot-tong.railway.app

你的应用访问地址：
  • 网页界面: https://qq-bot-tong.railway.app:8888
  • QQ 回调: https://qq-bot-tong.railway.app:9999/webhook/qq

⚠️ 注意：Railway 默认暴露 PORT 环境变量的端口
需要修改代码让应用监听 Railway 指定的端口

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

第四步：修改代码适配 Railway
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

编辑 local_server.py，修改 main() 函数末尾：

    port = int(os.getenv('PORT', 8888))
    server = HTTPServer(('0.0.0.0', port), QQBotHandler)

编辑 qq_bot_server.py，修改 main() 函数末尾：

    port = int(os.getenv('PORT', 9999))
    await site.start()

添加 Procfile（告诉 Railway 如何启动）：

cat > Procfile << 'EOF'
web: python3 qq_bot_server.py & python3 local_server.py
EOF

推送到 GitHub：
  git add .
  git commit -m "Update for Railway deployment"
  git push

Railway 会自动重新部署

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

第五步：配置 QQ 官方机器人
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 访问 QQ 机器人开发平台
   https://q.qq.com/

2. 进入你的机器人设置
   开发者中心 → 机器人管理 → 选择机器人

3. 找到 Webhook / 事件订阅 设置

4. 填写回调地址：
   https://qq-bot-tong.railway.app/webhook/qq
   
   替换 "qq-bot-tong" 为你的 Railway 应用名称

5. 选择订阅事件：
   ☑️ MESSAGE_CREATE（频道消息）
   ☑️ DIRECT_MESSAGE_CREATE（私聊）

6. 点击验证并保存

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

第六步：测试
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 打开网页界面
   https://qq-bot-tong.railway.app:8888

2. 或在 QQ 频道中给机器人发消息
   机器人会自动回复

完成！🎉

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

故障排查
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q: 部署失败
A: 查看 Railway 的日志
   点击项目 → Deployments → 查看日志

Q: 无法连接到回调地址
A: • 确认 Railway 应用已启动
   • 确认 QQ 后台填写的 URL 正确
   • 检查防火墙

Q: QQ 机器人不回复
A: • 检查 Token 是否正确
   • 检查 Railway 日志
   • 确认机器人已被邀请到频道

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

更简单的替代方案：Render.com
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

如果 Railway 有问题，试试 Render：
https://render.com

步骤类似，但有免费计划。

"""

print(guide)

# 保存到文件
with open('/Users/mac/qq-bot/RAILWAY_DEPLOYMENT.md', 'w') as f:
    f.write(guide)

print("\n✓ 部署指南已保存到 RAILWAY_DEPLOYMENT.md")
