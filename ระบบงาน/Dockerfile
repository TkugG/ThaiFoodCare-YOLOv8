# ==============================================================================
# Dockerfile สำหรับระบบ ThaiFoodCare (YOLOv8 Thai Food Recognition & Allergy Alert)
# ปรับแต่งสำหรับ Cloud Server: Railway, Render, Fly.io, Hugging Face หรือ Docker VPS
# ==============================================================================

# ใช้ Base Image Python 3.11 แบบ slim เพื่อขนาดที่เล็กและปลอดภัย
FROM python:3.11-slim

# ตั้งค่าตัวแปรสภาพแวดล้อม (Environment Variables)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

# ติดตั้ง System Dependencies ที่จำเป็นสำหรับ OpenCV, PyTorch และการประมวลผลรูปภาพ
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libgomp1 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# กำหนดไดเรกทอรีทำงานใน Container
WORKDIR /app

# อัปเกรด pip
RUN pip install --no-cache-dir --upgrade pip

# ติดตั้ง PyTorch และ Torchvision รุ่น CPU-only โดยตรง
# ช่วยลดขนาด Image ลงจาก >4GB (กรณีโหลด CUDA) เหลือเพียง ~200MB เท่านั้น
# ทำให้ Build เร็วขึ้นมาก และรันบน Server สเปกฟรี/ประหยัด (RAM 512MB-1GB) ได้อย่างเสถียร
RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu

# คัดลอกและติดตั้งไฟล์ Requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอกซอร์สโค้ดและโมเดลทั้งหมดเข้าสู่ Container
COPY . .

# สร้างโฟลเดอร์สำหรับเก็บภาพอัปโหลดและผลลัพธ์
RUN mkdir -p static/uploads static/results

# เปิดพอร์ตเริ่มต้น (Railway/Render จะส่งค่า $PORT เข้ามาแทนที่อัตโนมัติ)
EXPOSE 5000

# รันด้วย Gunicorn (Production WSGI Server)
# ใช้ 1 Worker ร่วมกับ 4 Threads เหมาะสมที่สุดสำหรับโมเดล AI บน Cloud เพื่อประหยัดหน่วยความจำ (RAM)
# Timeout 120 วินาที เพื่อรองรับการโหลดโมเดลครั้งแรก (Cold Start)
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-5000} --workers 1 --threads 4 --timeout 120 app:app"]
