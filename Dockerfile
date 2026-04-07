FROM python:3.11-slim

WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用文件
COPY local_server.py .
COPY qq_bot_server.py .
COPY .env .

# 暴露端口
EXPOSE 8888 9999

# 启动两个服务
CMD ["sh", "-c", "python3 local_server.py & python3 qq_bot_server.py"]
