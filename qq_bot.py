"""
QQ 官方机器人 SDK
支持 QQ 频道机器人的实时消息处理
"""

import os
import sys
import asyncio
import json
import subprocess
import ssl
from dotenv import load_dotenv
import aiohttp
from typing import Optional

load_dotenv()

APP_ID = os.getenv('QQ_BOT_APP_ID')
TOKEN = os.getenv('QQ_BOT_TOKEN')
WHISPER_ENABLED = os.getenv('WHISPER_ENABLED', 'true').lower() == 'true'

# QQ API 端点
GATEWAY_URL = "wss://api.sgroup.qq.com/websocket"
HTTP_API_BASE = "https://api.sgroup.qq.com"

class QQBot:
    def __init__(self, app_id: str, token: str):
        self.app_id = app_id
        self.token = token
        self.session_id = None
        self.resume_seq = None
        
    async def connect(self):
        """连接到 QQ 网关"""
        try:
            # 创建不验证 SSL 的连接
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            connector = aiohttp.TCPConnector(ssl=ssl_context)
            async with aiohttp.ClientSession(connector=connector) as session:
                # 获取网关信息
                headers = {
                    'Authorization': f'Bot {self.app_id}.{self.token}',
                    'Content-Type': 'application/json'
                }
                
                async with session.get(
                    f'{HTTP_API_BASE}/gateway/bot',
                    headers=headers
                ) as resp:
                    data = await resp.json()
                    print(f"✓ 连接到 QQ 网关")
                    print(f"  网关地址: {data.get('url')}")
                    
                    # 连接到 WebSocket
                    await self.websocket_connect(data['url'], session, headers)
                    
        except Exception as e:
            print(f"❌ 连接失败: {str(e)}")
            print("\n可能的原因:")
            print("  1. App ID 或 Token 错误")
            print("  2. 网络连接问题")
            print("  3. 机器人未被邀请到频道")
            
    async def websocket_connect(self, gateway_url: str, session, headers):
        """WebSocket 连接"""
        try:
            async with session.ws_connect(gateway_url) as ws:
                print("✓ WebSocket 连接成功")
                print("✓ QQ 机器人已启动，等待消息...")
                print("=" * 60)
                
                async for msg in ws:
                    if msg.type == aiohttp.WSMsgType.TEXT:
                        data = json.loads(msg.data)
                        await self.handle_message(data, session, headers)
                    elif msg.type == aiohttp.WSMsgType.ERROR:
                        print(f"WebSocket 错误: {msg}")
                        break
                        
        except Exception as e:
            print(f"WebSocket 错误: {str(e)}")
            
    async def handle_message(self, data: dict, session, headers):
        """处理消息"""
        try:
            op = data.get('op')
            
            # 心跳
            if op == 1:  # HELLO
                print("✓ 收到服务器心跳请求")
                
            # 分发消息
            elif op == 0:  # DISPATCH
                event_type = data.get('t', '')
                
                if event_type == 'READY':
                    self.session_id = data['d']['session_id']
                    print(f"✓ 会话建立: {self.session_id}")
                    print(f"✓ 机器人状态: 在线")
                    
                elif event_type == 'RESUMED':
                    print("✓ 会话恢复成功")
                    
                elif event_type == 'MESSAGE_CREATE':
                    await self.process_message(data['d'], session, headers)
                    
        except Exception as e:
            print(f"处理消息出错: {str(e)}")
            
    async def process_message(self, msg_data: dict, session, headers):
        """处理收到的消息"""
        try:
            author = msg_data.get('author', {})
            content = msg_data.get('content', '')
            msg_id = msg_data.get('id', '')
            channel_id = msg_data.get('channel_id', '')
            guild_id = msg_data.get('guild_id', '')
            
            # 不回复机器人自己的消息
            if author.get('bot'):
                return
                
            print(f"\n[消息] {author.get('username', '未知')}: {content}")
            
            # 处理消息
            response = self.process_text(content)
            
            # 回复消息
            await self.send_message(
                guild_id, channel_id, msg_id, response,
                session, headers
            )
            
        except Exception as e:
            print(f"处理消息出错: {str(e)}")
            
    def process_text(self, text: str) -> str:
        """处理文本消息"""
        # 简单的回复逻辑
        return f"✓ 收到: {text}\n\n已处理"
        
    async def send_message(self, guild_id: str, channel_id: str, msg_id: str, 
                          content: str, session, headers):
        """发送回复消息"""
        try:
            url = f"{HTTP_API_BASE}/channels/{channel_id}/messages"
            
            payload = {
                "content": content,
                "msg_id": msg_id  # 引用回复
            }
            
            async with session.post(url, json=payload, headers=headers) as resp:
                if resp.status == 200:
                    print(f"[回复] {content}")
                else:
                    print(f"发送失败: {resp.status}")
                    
        except Exception as e:
            print(f"发送消息出错: {str(e)}")

async def main():
    """主函数"""
    print("╔═══════════════════════════════════════════╗")
    print("║     QQ 官方机器人 - 频道版                ║")
    print("╚═══════════════════════════════════════════╝\n")
    
    if not APP_ID or not TOKEN:
        print("❌ 错误: 未配置 App ID 或 Token")
        print("\n请编辑 ~/.qq-bot/.env 文件，填入你的凭证")
        return
        
    print(f"✓ 配置加载成功")
    print(f"  App ID: {APP_ID}")
    print(f"  Token: {TOKEN[:10]}...")
    print(f"\n正在连接到 QQ 频道...\n")
    
    bot = QQBot(APP_ID, TOKEN)
    await bot.connect()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n✓ 机器人已停止")
    except Exception as e:
        print(f"\n❌ 错误: {str(e)}")
        sys.exit(1)
