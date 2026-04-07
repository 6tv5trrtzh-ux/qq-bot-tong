# QQ 机器人

这是一个基于 QQ 官方 API 的机器人框架。

## 申请步骤

### 1. 创建 QQ 机器人账号

访问 QQ 机器人官方平台：https://q.qq.com/

1. 点击"开发者中心"
2. 注册/登录
3. 创建机器人应用
4. 获取 **App ID** 和 **Token**

### 2. 配置环境变量

```bash
cd ~/qq-bot
cp .env.example .env
```

编辑 `.env` 文件，填入你的 App ID 和 Token：

```
QQ_BOT_APP_ID=你的AppID
QQ_BOT_TOKEN=你的Token
WHISPER_ENABLED=true
```

### 3. 启动机器人

```bash
python3 qq_bot.py
```

### 4. 邀请机器人到你的频道

- 在 QQ 机器人管理后台获取邀请链接
- 用手机 QQ 点击链接
- 选择频道并授权

### 5. 测试

在 QQ 频道中：
- 发送消息 @机器人
- 机器人会自动回复

## 功能

- ✓ 文本消息处理
- ✓ 语音消息识别（openai-whisper）
- ✓ 消息回复
- ✓ 频道通知

## 文件结构

```
qq-bot/
├── qq_bot.py       # 主程序
├── .env.example    # 配置模板
└── README.md       # 说明文档
```

## 优势

相比微信/个人 QQ：
- ✓ 官方 API，稳定性高
- ✓ 支持频道、讨论组
- ✓ 免费创建
- ✓ 无需登录个人账号
- ✓ 更安全

## 获取 App ID 和 Token

1. 访问：https://q.qq.com/
2. 创建机器人 → 获取凭证
3. 复制 App ID 和 Token 到 .env 文件

需要帮助可以查看 QQ 官方文档：
https://bot.q.qq.com/wiki
