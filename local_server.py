"""
本地 QQ 机器人 - 集成童锦程 Skill
用 aiohttp 实现，支持 Railway 部署
"""

import os
from aiohttp import web
import json
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

WHISPER_ENABLED = os.getenv('WHISPER_ENABLED', 'true').lower() == 'true'

# 童锦程核心框架
TONG_FRAMEWORKS = {
    "吸引力原则": "没有人会因为你喜欢他而喜欢你，别人只会因为你吸引他而喜欢你。",
    "人性不可考验": "人性经不起考验，与其测试，不如给他条件让他表现好。",
    "给台阶": "人不是不想做，而是需要一个能说服自己的理由——你的工作是给他这个理由。",
    "炫耀即暴露": "越缺什么越想炫耀什么——人的炫耀永远指向他的不安全感。",
    "成功前后": "成功之后身边全是好人，没钱的时候身边全他妈好人——这不是悲观，是实话。",
}

TONG_DECISIONS = [
    "如果你不确定她喜欢你，那她就是不喜欢你。",
    "遇到瓶颈：读书或健身，永远不喝酒。",
    "想见一个人：直接说，给准备时间——不要突袭，不要考验人性。",
    "钱：花在真正的人身上，不花在萍水之交的表演上。",
    "说话：多说鼓励，少说伤害。",
    "先事业，后爱情——但如果真喜欢，试一次，别让以后后悔。",
    "在别人身上发现困惑的行为：先想想这是不是人性的正常反应。",
    "给自己的标签要小心——你越强调什么，别人越能看出你缺什么。",
    "遇到冲突或激怒：不生气，想解决办法。",
]

class TongJinchengBot:
    """童锦程 AI 助手"""
    
    def __init__(self):
        self.name = "深情祖师爷"
        self.aliases = ["童锦程", "景辰", "深情祖师爷"]
    
    def generate_response(self, text: str) -> str:
        """生成童锦程风格的回复"""
        
        # 基础认可
        response = f"兄弟，我来帮你分析一下：\n\n"
        
        # 根据问题类型给出对应的框架
        if "不确定" in text or "喜不喜欢" in text or "确定" in text:
            response += f"🔑 核心框架：{TONG_DECISIONS[0]}\n"
            response += "真正喜欢你的人，你不会有这个问题。她的行为说明一切。\n"
        
        elif "测试" in text or "突袭" in text or "考验" in text:
            response += f"⚠️ 警告：{TONG_FRAMEWORKS['人性不可考验']}\n"
            response += "你给她设局，她一旦失败，关系就破裂了。\n"
            response += "与其测试，不如直接沟通。给她准备时间，别突袭。\n"
        
        elif "讨好" in text or "舔" in text or "努力" in text:
            response += f"💡 关键：{TONG_FRAMEWORKS['吸引力原则']}\n"
            response += "你再努力讨好也没用。问自己：我有什么值得对方靠近的理由？\n"
            response += "充实自己，提升吸引力，你若盛开，蝴蝶自来。\n"
        
        elif "台阶" in text or "说服" in text or "怎么开口" in text:
            response += f"🎯 方法：{TONG_FRAMEWORKS['给台阶']}\n"
            response += "别直接要求，给人一个体面的理由。人需要台阶。\n"
        
        elif "钱" in text or "花钱" in text or "花费" in text:
            response += f"💰 原则：{TONG_DECISIONS[3]}\n"
            response += "钱给真正的人花（老婆、家人）。\n"
            response += "不要在萍水之交的表演上浪费。\n"
        
        elif "生气" in text or "冲突" in text or "激怒" in text:
            response += f"😤 处理：{TONG_DECISIONS[8]}\n"
            response += "生气解决不了问题。生气是无能的表现。\n"
            response += "想的应该是：怎么解决？\n"
        
        elif "迷茫" in text or "瓶颈" in text or "困惑" in text:
            response += f"📚 建议：{TONG_DECISIONS[1]}\n"
            response += "读书或健身，永远不喝酒。\n"
            response += "喝酒逃避问题，明天烦恼还在。\n"
        
        elif "事业" in text or "工作" in text or "发展" in text:
            response += f"⚡ 优先级：{TONG_DECISIONS[5]}\n"
            response += "先事业，后爱情。但真喜欢就试一次，别让以后后悔。\n"
            response += "就像当兵：后悔三年，不当后悔一辈子。\n"
        
        else:
            # 默认回复
            response += "说实话兄弟，你这个问题涉及到人性。\n"
            response += f"记住：{TONG_FRAMEWORKS['吸引力原则']}\n"
            response += "很多时候问题的答案你其实已经知道了，\n"
            response += "只是需要有个人给你确认一下。我现在就是这个人。\n"
        
        response += "\n" + "="*50 + "\n"
        response += "这不是鸡汤，是实话——可能不好听，但有用。\n"
        response += "有事儿？再问，我继续给你分析。"
        
        return response

async def handle_message(request):
    """处理 POST 消息"""
    try:
        data = await request.json()
        message = data.get('text', '')
        
        bot = TongJinchengBot()
        response = bot.generate_response(message)
        
        return web.json_response({
            'code': 0,
            'message': 'success',
            'data': {'reply': response}
        })
    except Exception as e:
        return web.json_response({
            'code': -1,
            'message': str(e)
        }, status=500)

async def handle_status(request):
    """处理状态查询"""
    return web.json_response({
        'status': 'online',
        'bot': '童锦程 AI 助手',
        'mode': 'tong-jincheng-perspective',
        'timestamp': datetime.now().isoformat()
    })

async def handle_index(request):
    """处理主页"""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>童锦程 AI 助手</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'PingFang SC', Arial, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .container {
                background: white;
                border-radius: 12px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                width: 90%;
                max-width: 600px;
                padding: 30px;
            }
            .header {
                text-align: center;
                margin-bottom: 30px;
            }
            .header h1 {
                color: #333;
                font-size: 28px;
                margin-bottom: 10px;
            }
            .header p {
                color: #999;
                font-size: 14px;
            }
            .input-group {
                margin-bottom: 15px;
            }
            textarea {
                width: 100%;
                padding: 12px;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 14px;
                font-family: inherit;
                resize: vertical;
                min-height: 100px;
                transition: border-color 0.3s;
            }
            textarea:focus {
                outline: none;
                border-color: #667eea;
            }
            button {
                width: 100%;
                padding: 12px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                cursor: pointer;
                transition: transform 0.2s;
            }
            button:hover {
                transform: translateY(-2px);
            }
            button:active {
                transform: translateY(0);
            }
            #response {
                margin-top: 30px;
                padding: 20px;
                background: #f5f5f5;
                border-left: 4px solid #667eea;
                border-radius: 4px;
                white-space: pre-wrap;
                line-height: 1.8;
                color: #333;
                display: none;
                max-height: 400px;
                overflow-y: auto;
            }
            #response.show {
                display: block;
            }
            .loading {
                text-align: center;
                color: #999;
                font-size: 14px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🎙️ 童锦程 AI 助手</h1>
                <p>深情祖师爷 | 人性洞察 | 恋爱建议</p>
            </div>
            
            <div class="input-group">
                <textarea id="message" placeholder="告诉我你的困惑或问题...&#10;例如：我喜欢一个女孩，她对我时好时坏，我不知道她喜不喜欢我。"></textarea>
            </div>
            
            <button onclick="sendMessage()">💬 分析一下</button>
            
            <div id="response"></div>
        </div>
        
        <script>
        function sendMessage() {
            const msg = document.getElementById('message').value;
            if (!msg.trim()) {
                alert('请输入问题');
                return;
            }
            
            const responseDiv = document.getElementById('response');
            responseDiv.innerHTML = '<div class="loading">⏳ 认真思考中...</div>';
            responseDiv.classList.add('show');
            
            fetch('/message', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: msg })
            })
            .then(r => r.json())
            .then(data => {
                responseDiv.innerHTML = data.data.reply;
            })
            .catch(err => {
                responseDiv.innerHTML = '❌ 出错了: ' + err;
            });
        }
        
        document.getElementById('message').onkeypress = function(e) {
            if (e.ctrlKey && e.key === 'Enter') sendMessage();
        }
        </script>
    </body>
    </html>
    """
    return web.Response(text=html, content_type='text/html; charset=utf-8')

async def main():
    """启动服务器"""
    app = web.Application()
    app.router.add_post('/message', handle_message)
    app.router.add_get('/status', handle_status)
    app.router.add_get('/', handle_index)
    
    port = int(os.getenv('PORT', 8888))
    
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    
    print("╔════════════════════════════════════════╗")
    print("║    童锦程 AI 助手 - 本地服务器       ║")
    print("╚════════════════════════════════════════╝\n")
    print(f"✓ 服务器已启动")
    print(f"  地址: http://0.0.0.0:{port}")
    print(f"\n  功能:")
    print(f"    • 网页界面: http://localhost:{port}/")
    print(f"    • API 端点: POST http://localhost:{port}/message")
    print(f"    • 状态查询: http://localhost:{port}/status")
    print(f"\n  按 Ctrl+C 停止服务器\n")
    
    try:
        await (lambda: __import__('asyncio').sleep(float('inf')))()
    except KeyboardInterrupt:
        print("\n✓ 服务器已停止")
        await runner.cleanup()

if __name__ == '__main__':
    __import__('asyncio').run(main())
