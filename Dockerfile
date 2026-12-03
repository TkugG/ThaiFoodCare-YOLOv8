# ==============================================================================
# Dockerfile สำหรับ Root Project (หาก Deploy ทั้งโฟลเดอร์โครงการขึ้น Railway/Render)
# ==============================================================================

FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libgomp1 \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu

COPY ระบบงาน/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# นำไฟล์ระบบงานทั้งหมดเข้าสู่ /app
COPY ระบบงาน/ .

RUN mkdir -p static/uploads static/results

EXPOSE 5000

CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-5000} --workers 1 --threads 4 --timeout 120 app:app"]
