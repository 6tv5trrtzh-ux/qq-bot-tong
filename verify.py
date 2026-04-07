"""
QQ 机器人凭证验证工具
"""

import os
import ssl
import aiohttp
import asyncio
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv('QQ_BOT_APP_ID')
TOKEN = os.getenv('QQ_BOT_TOKEN')

async def verify_credentials():
    """验证凭证是否有效"""
    print("╔═══════════════════════════════════════════╗")
    print("║     QQ 机器人凭证验证                      ║")
    print("╚═══════════════════════════════════════════╝\n")
    
    print(f"App ID: {APP_ID}")
    print(f"Token: {TOKEN}\n")
    
    if not APP_ID or not TOKEN:
        print("❌ 错误: App ID 或 Token 为空")
        return False
    
    try:
        # 创建 SSL 上下文
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        connector = aiohttp.TCPConnector(ssl=ssl_context)
        
        async with aiohttp.ClientSession(connector=connector) as session:
            headers = {
                'Authorization': f'Bot {APP_ID}.{TOKEN}',
                'Content-Type': 'application/json'
            }
            
            print("正在验证凭证...")
            
            # 测试 API 连接
            async with session.get(
                'https://api.sgroup.qq.com/users/@me',
                headers=headers,
                timeout=aiohttp.ClientTimeout(total=10)
            ) as resp:
                print(f"API 响应: {resp.status}")
                
                if resp.status == 200:
                    data = await resp.json()
                    print(f"\n✓ 凭证有效！")
                    print(f"  机器人 ID: {data.get('id')}")
                    print(f"  机器人昵称: {data.get('username')}")
                    return True
                    
                elif resp.status == 401:
                    print(f"\n❌ 凭证无效 (401 Unauthorized)")
                    print("  可能的原因:")
                    print("    - App ID 或 Token 错误")
                    print("    - Token 已过期")
                    return False
                    
                else:
                    text = await resp.text()
                    print(f"\n❌ 验证失败: {resp.status}")
                    print(f"  响应: {text[:200]}")
                    return False
                    
    except asyncio.TimeoutError:
        print("\n❌ 连接超时")
        print("  可能原因: 网络问题或服务器无响应")
        return False
        
    except Exception as e:
        print(f"\n❌ 验证出错: {str(e)}")
        return False

if __name__ == '__main__':
    result = asyncio.run(verify_credentials())
    if not result:
        print("\n💡 解决方案:")
        print("  1. 检查 App ID 和 Token 是否正确复制")
        print("  2. 确保机器人已创建且处于正常状态")
        print("  3. 检查网络连接")
