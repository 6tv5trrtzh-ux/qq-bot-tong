"""
QQ 官方机器人 - 完整集成版
支持接收 QQ 消息并调用本地童锦程 AI 处理
"""

import os
import sys
import asyncio
import json
import ssl
import aiohttp
from dotenv import load_dotenv
from aiohttp import web
import hashlib
import hmac

load_dotenv()

APP_ID = os.getenv('QQ_BOT_APP_ID')
TOKEN = os.getenv('QQ_BOT_TOKEN')
BOT_SECRET = TOKEN  # QQ 使用 Token 作为签名密钥

# 本地 AI 服务地址
LOCAL_AI_URL = "http://localhost:8888/message"

print(f"配置: App ID = {APP_ID}, Token = {TOKEN[:10]}...")

class QQBotServer:
    """QQ 官方机器人服务器"""
    
    def __init__(self, app_id: str, token: str):
        self.app_id = app_id
        self.token = token
        self.ssl_context = self._create_ssl_context()
        
    def _create_ssl_context(self):
        """创建不验证 SSL 的上下文"""
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        return ssl_context
    
    async def handle_callback(self, request):
        """处理 QQ 的回调请求"""
        try:
            # 获取请求头中的签名信息
            timestamp = request.headers.get('X-QQ-Timestamp', '')
            nonce = request.headers.get('X-QQ-Nonce', '')
            signature = request.headers.get('X-QQ-Signature', '')
            
            # 读取请求体
            body = await request.text()
            
            # 验证签名
            if not self._verify_signature(timestamp, nonce, body, signature):
                print("❌ 签名验证失败")
                return web.Response(text='{"errcode":401}', content_type='application/json')
            
            # 解析 JSON
            data = json.loads(body) if body else {}
            op = data.get('op')
            t = data.get('t')
            d = data.get('d', {})
            
            print(f"[回调] op={op}, t={t}")
            
            # 处理不同的操作码
            if op == 1:  # HELLO - 心跳建立
                print("✓ 收到 HELLO 包")
                return web.Response(text='{"errcode":0}', content_type='application/json')
            
            elif op == 0:  # DISPATCH - 事件分发
                
                if t == 'READY':
                    user = d.get('user', {})
                    print(f"✓ 机器人已就绪: {user.get('username')}")
                    
                elif t == 'MESSAGE_CREATE':
                    # 处理消息
                    await self.process_message(d)
                    
                elif t == 'DIRECT_MESSAGE_CREATE':
                    # 处理私聊消息
                    await self.process_direct_message(d)
                
                return web.Response(text='{"errcode":0}', content_type='application/json')
            
            else:
                return web.Response(text='{"errcode":0}', content_type='application/json')
                
        except Exception as e:
            print(f"❌ 处理回调出错: {str(e)}")
            return web.Response(text='{"errcode":500}', content_type='application/json')
    
    def _verify_signature(self, timestamp: str, nonce: str, body: str, signature: str) -> bool:
        """验证 QQ 的签名"""
        try:
            # QQ 签名格式：HMAC-SHA256(Token, timestamp + nonce + body)
            msg = timestamp + nonce + body
            expected = hmac.new(
                self.token.encode(),
                msg.encode(),
                hashlib.sha256
            ).hexdigest()
            
            return signature == expected
        except Exception as e:
            print(f"签名验证异常: {str(e)}")
            return False
    
    async def process_message(self, msg_data: dict):
        """处理频道消息"""
        try:
            content = msg_data.get('content', '').strip()
            author = msg_data.get('author', {})
            username = author.get('username', '未知用户')
            msg_id = msg_data.get('id', '')
            channel_id = msg_data.get('channel_id', '')
            guild_id = msg_data.get('guild_id', '')
            
            # 忽略机器人自己的消息
            if author.get('bot'):
                return
            
            print(f"\n[消息] {username}: {content}")
            
            # 调用本地 AI 处理
            response = await self.call_local_ai(content)
            
            # 发送回复
            await self.send_message(guild_id, channel_id, msg_id, response)
            
        except Exception as e:
            print(f"❌ 处理消息出错: {str(e)}")
    
    async def process_direct_message(self, msg_data: dict):
        """处理私聊消息"""
        try:
            content = msg_data.get('content', '').strip()
            author = msg_data.get('author', {})
            username = author.get('username', '未知用户')
            msg_id = msg_data.get('id', '')
            guild_id = msg_data.get('guild_id', '')
            
            if author.get('bot'):
                return
            
            print(f"\n[私聊] {username}: {content}")
            
            # 调用本地 AI 处理
            response = await self.call_local_ai(content)
            
            # 发送私聊回复
            await self.send_direct_message(guild_id, msg_id, response)
            
        except Exception as e:
            print(f"❌ 处理私聊出错: {str(e)}")
    
    async def call_local_ai(self, text: str) -> str:
        """调用本地童锦程 AI 服务"""
        try:
            connector = aiohttp.TCPConnector(ssl=self.ssl_context)
            async with aiohttp.ClientSession(connector=connector) as session:
                async with session.post(
                    LOCAL_AI_URL,
                    json={"text": text},
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data['data']['reply']
                    else:
                        return "⚠️ AI 处理出错，稍后再试"
                        
        except asyncio.TimeoutError:
            return "⏳ 处理超时，请稍后重试"
        except Exception as e:
            print(f"调用本地 AI 失败: {str(e)}")
            return f"❌ 错误: {str(e)}"
    
    async def send_message(self, guild_id: str, channel_id: str, msg_id: str, 
                          content: str):
        """发送频道消息回复"""
        try:
            connector = aiohttp.TCPConnector(ssl=self.ssl_context)
            async with aiohttp.ClientSession(connector=connector) as session:
                headers = {
                    'Authorization': f'Bot {self.app_id}.{self.token}',
                    'Content-Type': 'application/json'
                }
                
                url = f"https://api.sgroup.qq.com/channels/{channel_id}/messages"
                
                payload = {
                    "content": content,
                    "msg_id": msg_id  # 引用回复
                }
                
                async with session.post(url, json=payload, headers=headers) as resp:
                    if resp.status == 200:
                        print(f"[回复] ✓ 已发送")
                    else:
                        print(f"[回复] ❌ 发送失败: {resp.status}")
                        
        except Exception as e:
            print(f"发送消息出错: {str(e)}")
    
    async def send_direct_message(self, guild_id: str, msg_id: str, content: str):
        """发送私聊消息回复"""
        try:
            connector = aiohttp.TCPConnector(ssl=self.ssl_context)
            async with aiohttp.ClientSession(connector=connector) as session:
                headers = {
                    'Authorization': f'Bot {self.app_id}.{self.token}',
                    'Content-Type': 'application/json'
                }
                
                url = f"https://api.sgroup.qq.com/dms"
                
                payload = {
                    "recipient_id": guild_id,
                    "content": content,
                    "msg_id": msg_id
                }
                
                async with session.post(url, json=payload, headers=headers) as resp:
                    if resp.status == 200 or resp.status == 201:
                        print(f"[私聊回复] ✓ 已发送")
                    else:
                        print(f"[私聊回复] ❌ 发送失败: {resp.status}")
                        
        except Exception as e:
            print(f"发送私聊出错: {str(e)}")

async def main():
    """启动 QQ 机器人服务器"""
    
    if not APP_ID or not TOKEN:
        print("❌ 错误: 未配置 App ID 或 Token")
        print("请编辑 ~/.qq-bot/.env 文件")
        return
    
    print("╔═════════════════════════════════════════╗")
    print("║    QQ 官方机器人 - 童锦程集成版       ║")
    print("╚═════════════════════════════════════════╝\n")
    
    print(f"✓ 配置加载成功")
    print(f"  App ID: {APP_ID}")
    print(f"  Token: {TOKEN[:10]}...")
    print(f"  本地 AI: {LOCAL_AI_URL}\n")
    
    # 创建 Web 服务器
    bot_server = QQBotServer(APP_ID, TOKEN)
    
    app = web.Application()
    app.router.add_post('/webhook/qq', bot_server.handle_callback)
    app.router.add_get('/health', lambda r: web.Response(text='OK'))
    
    runner = web.AppRunner(app)
    await runner.setup()
    
    port = int(os.getenv('PORT', 9999))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    
    print(f"✓ QQ 机器人服务已启动")
    print(f"  监听地址: http://0.0.0.0:{port}")
    print(f"  回调地址: http://你的IP:{port}/webhook/qq")
    print(f"  健康检查: http://localhost:{port}/health")
    print(f"\n📝 后续步骤:")
    print(f"  1. 在 QQ 机器人后台配置")
    print(f"     回调地址: http://你的IP:9999/webhook/qq")
    print(f"  2. 选择 'MESSAGE_CREATE' 和 'DIRECT_MESSAGE_CREATE' 事件")
    print(f"  3. 将机器人邀请到你的 QQ 频道")
    print(f"  4. 在频道中发消息，机器人会自动回复")
    print(f"\n💡 提示:")
    print(f"  - 确保本地 AI 服务 (localhost:8888) 正在运行")
    print(f"  - 确保防火墙允许 9999 端口")
    print(f"  - 外网访问需要配置网络穿透或公网 IP")
    print(f"\n按 Ctrl+C 停止服务\n")
    
    try:
        await asyncio.Event().wait()
    except KeyboardInterrupt:
        print("\n✓ 服务已停止")
        await runner.cleanup()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        sys.exit(1)
