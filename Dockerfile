# ---------- Runtime image ----------
FROM python:3.11-slim

WORKDIR /app

# 安装系统依赖（有些解析器会用到）
RUN apt-get update  \
    && apt-get install -y --no-install-recommends curl build-essential \
    && rm -rf /var/lib/apt/lists/*

# 安装依赖
COPY requirements.txt .
RUN pip install -U pip && pip install -r requirements.txt

# 拷贝代码
COPY app ./app

# 端口 & 健康检查
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --retries=3 CMD curl -fsS http://localhost:8000/health || exit 1

# 运行 API
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
