# 🚀 คู่มือการนำระบบ ThaiFoodCare ขึ้นเซิร์ฟเวอร์ Railway (หรือ Render / Cloud Docker)

ระบบเว็บแอปพลิเคชันจำแนกอาหารไทยและตรวจจับสารก่อภูมิแพ้ด้วย **YOLOv8 + Flask** ได้รับการตั้งค่า Docker และ Gunicorn ให้พร้อมสำหรับขึ้นคลาวด์เซิร์ฟเวอร์โดยเฉพาะ พร้อมเทคนิค **PyTorch CPU-Only** ที่ช่วยลดขนาด Image จากเดิม 4GB+ เหลือเพียงไม่กี่ร้อย MB ทำให้ประหยัด RAM และรันบน Server ได้อย่างลื่นไหล

---

## 📁 1. ไฟล์สำคัญที่เตรียมไว้ให้แล้ว
| ไฟล์ | หน้าที่สำคัญ |
| :--- | :--- |
| `Dockerfile` | สูตรสร้าง Docker Container ปรับแต่ง Gunicorn + PyTorch CPU + OpenCV Headless |
| `.dockerignore` | ตัดไฟล์แคช ข้อมูลขนาดใหญ่ (`Dataset/` 3.8GB) และรูปภาพทดสอบออก ไม่ให้เปลืองเนื้อที่ |
| `requirements.txt` | รายการ Dependencies ที่จำเป็นสำหรับโปรดักชัน |
| `docker-compose.yml` | สำหรับสั่งรันหรือทดสอบบนเครื่องคอมพิวเตอร์ของคุณแบบคำสั่งเดียวจบ |
| `app.py` | ปรับปรุงให้รองรับพอร์ตไดนามิก (`$PORT`) และการเชื่อมโยงไฟล์สัมพัทธ์ใน Docker สมบูรณ์แบบ |

---

## 🛠️ 2. วิธีทดสอบรันด้วย Docker บนเครื่องคอมพิวเตอร์ของคุณ (Local Test)
หากต้องการเปิดทดสอบก่อนอัปขึ้นเซิร์ฟเวอร์:
1. เปิดโปรแกรม **Docker Desktop** บนคอมพิวเตอร์
2. เปิด Terminal ในโฟลเดอร์ `ระบบงาน` แล้วรันคำสั่ง:
   ```bash
   docker compose up --build
   ```
   หรือ
   ```bash
   docker build -t thaifood-app .
   docker run -p 5000:5000 thaifood-app
   ```
3. เปิดเบราว์เซอร์ไปที่ `http://localhost:5000`

---

## 🌐 3. ขั้นตอนการนำขึ้นเซิร์ฟเวอร์ Railway (Step-by-Step)

### ขั้นตอนที่ 3.1: นำโค้ดขึ้น GitHub
1. อัปโหลดโฟลเดอร์งานขึ้นไปที่ **GitHub Repository** ของคุณ (สาธารณะ หรือ ส่วนตัวก็ได้)
   > *หมายเหตุ:* `.dockerignore` และ `.gitignore` จะช่วยป้องกันไม่ให้อัปโหลดโฟลเดอร์ภาพ Dataset ขนาดหลายกิกะไบต์ขึ้นไป

### ขั้นตอนที่ 3.2: สร้างโปรเจกต์บน Railway
1. สมัคร/เข้าสู่ระบบที่เว็บไซต์ [Railway.com](https://railway.com) (เข้าสู่ระบบด้วย GitHub ได้เลย)
2. กดปุ่ม **+ New Project**
3. เลือก **Deploy from GitHub repo**
4. เลือก Repository โครงงานของคุณ

### ขั้นตอนที่ 3.3: การตั้งค่า Root Directory (กรณี Repository มีโฟลเดอร์ซ้อน)
- หากใน GitHub มีโฟลเดอร์ `ระบบงาน` อยู่ข้างใน:
  - เข้าไปที่แท็บ **Settings** ของ Service บน Railway
  - มองหาหัวข้อ **Root Directory** แล้วระบุเป็น `/ระบบงาน` (หรือปล่อยว่าง `/` หากใช้ Dockerfile นอกสุดที่เตรียมไว้ให้แล้ว)
- Railway จะตรวจพบไฟล์ `Dockerfile` อัตโนมัติ และเริ่ม Build ทันที!

### ขั้นตอนที่ 3.4: สร้าง URL ให้คนภายนอกเข้าใช้งาน (Public Domain)
1. เข้าไปที่แท็บ **Settings** ของโปรเจกต์ใน Railway
2. เลื่อนลงมาที่หัวข้อ **Networking** -> **Public Networking**
3. กดปุ่ม **Generate Domain**
4. คุณจะได้ลิงก์ เช่น `https://thaifoodcare-production.up.railway.app` สามารถส่งให้อาจารย์ เพื่อน หรือกรรมการตรวจได้ทันที!

---

## 💡 จุดเด่นของการตั้งค่านี้
1. **ลดขนาด Image อย่างมหาศาล**: ใช้ PyTorch CPU-only ทำให้ขนาดเล็กลง Build ไว ไม่ติด Limit ของ Railway
2. **RAM Safe**: ตั้งค่า Gunicorn ให้ใช้ 1 Worker + 4 Threads ป้องกันปัญหาแรมเต็ม (Out-of-Memory / OOM 137) จากการโหลดโมเดล AI ซ้ำซ้อน
3. **OpenCV Headless**: หมดปัญหา `libGL.so.1: cannot open shared object file` บน Linux Docker 100%
