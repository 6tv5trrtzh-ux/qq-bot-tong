import os
from dotenv import load_dotenv
from qq import QQ
import json

load_dotenv()

# 获取配置
QQ_ACCOUNT = os.getenv('QQ_ACCOUNT')
QQ_PASSWORD = os.getenv('QQ_PASSWORD')

def process_message(text):
    """处理消息"""
    return f"✓ 收到: {text}"

def main():
    print("QQ 机器人配置说明")
    print("=" * 60)
    print("\n需要配置项:")
    print("  1. QQ_ACCOUNT: 你的 QQ 号")
    print("  2. QQ_PASSWORD: 你的 QQ 密码")
    print("\n配置文件位置: ~/.qq-bot/.env")
    print("\n启动命令: python3 qq_bot.py")
    print("\n注意: 出于安全考虑，不建议在代码中存储密码")
    print("建议使用 QQ 官方的机器人接入方式")
    print("=" * 60)

if __name__ == '__main__':
    main()
