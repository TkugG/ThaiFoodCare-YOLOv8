# 🍛 ThaiFoodCare — ระบบรู้จำและจำแนกประเภทอาหารไทยด้วย YOLOv8 พร้อมระบบแจ้งเตือนสารก่อภูมิแพ้

> **เอกสารอ้างอิงกลาง (AI & Developer Onboarding Guide)**  
> `README.md` ฉบับนี้จัดทำขึ้นเพื่อให้ทั้งนักพัฒนาและ **AI Session อื่นๆ** สามารถเข้าใจสถาปัตยกรรม โครงสร้างโฟลเดอร์ การทำงานของโมเดล/เว็บแอปพลิเคชัน และขั้นตอนการปฏิบัติงานแต่ละส่วนได้ทันทีโดยไม่ต้องไล่อ่านโค้ดใหม่ทั้งหมด

---

## 🚨 กฎบังคับด้าน Git และ Pull Request สำหรับ AI Session อื่นๆ (MANDATORY POLICY)

> [!CAUTION]
> **เจ้าของ Repository หลักทำงานบนเครื่อง `PC: LAPTOP-VTPIIC08` เท่านั้น**
>
> หาก **AI Session หรือผู้ใช้งานคนอื่น** รันงานอยู่บนเครื่องที่ **ไม่ใช่ `LAPTOP-VTPIIC08`** (ตรวจสอบได้จาก `hostname` หรือ `$env:COMPUTERNAME`):
> 1. **ห้าม `git push` ตรงเข้า Branch `main` โดยเด็ดขาด** (ทั้งเพื่อป้องกันการเขียนทับงานและโครงสร้างที่ผิดพลาด)
> 2. **บังคับสร้าง Branch ใหม่และเปิด Pull Request (PR) เข้า `main` เท่านั้น** เพื่อให้เจ้าของบน `LAPTOP-VTPIIC08` ตรวจสอบและ Merge ด้วยตนเอง:
>    ```bash
>    # 1) เปิดใช้ Hook ตรวจสอบของโปรเจกต์
>    git config core.hooksPath .githooks
>
>    # 2) สร้าง Branch ใหม่ตามประเภทงาน (เช่น feat/..., fix/..., docs/...)
>    git checkout -b feat/your-task-name
>
>    # 3) Commit และ Push ขึ้น Branch ใหม่เท่านั้น
>    git add .
>    git commit -m "อธิบายการเปลี่ยนแปลง"
>    git push -u origin feat/your-task-name
>
>    # 4) สร้าง Pull Request เข้า main ด้วย GitHub CLI
>    gh pr create --base main --title "หัวข้องาน" --body "สรุปสิ่งที่แก้ไขและผลทดสอบ"
>    ```
> 3. **ระบบป้องกันที่ติดตั้งไว้ใน Repo:**
>    - `.githooks/pre-push`: บล็อกการ Push เข้า `main` จากเครื่องที่ไม่ใช่ `LAPTOP-VTPIIC08`
>    - `.github/PULL_REQUEST_TEMPLATE.md`: แบบฟอร์มตรวจสอบก่อนเปิด PR
>    - `.github/workflows/pr-check.yml`: ตรวจสอบ Python syntax อัตโนมัติเมื่อเปิด PR เข้า `main`
>    - GitHub Branch Protection / Ruleset บน `main`: บังคับให้เปลี่ยนแปลง `main` ผ่าน Pull Request (เฉพาะ Repo Owner/Admin บน `LAPTOP-VTPIIC08` ที่มีสิทธิ์ Bypass)

---

## 📌 1. ภาพรวมโครงการ (Project Overview)

**ThaiFoodCare** เป็นโครงงานระบบจำแนกภาพถ่ายอาหารไทยและสตรีทฟู้ด 10 เมนู ด้วยโมเดล **YOLOv8** (`phukhao_thai_food.pt`) ร่วมกับเว็บแอปพลิเคชัน **Flask** ที่มีระบบตรวจสอบส่วนผสมและแจ้งเตือนสารก่อภูมิแพ้ (Food Allergy & Allergen Alert System) รองรับทั้งภาษาไทยและภาษาอังกฤษ รวมถึงสามารถเปิดดู/ดาวน์โหลดแผนภาพวิเคราะห์ระบบ (Flowchart, DFD, PAD) และสไลด์นำเสนอได้จากหน้าเว็บโดยตรง

### ความสามารถหลักของระบบ
1. **จำแนกภาพอาหารไทย 10 คลาส** ทั้งจากการอัปโหลดไฟล์ภาพ (`method=upload`) และการดึงภาพจากลิงก์ URL (`method=url`)
2. **กรองผลลัพธ์ด้วย Confidence Threshold (`> 70%`)**: ใน `ระบบงาน/app.py` กำหนด `CONF_THRESHOLD = 0.70` หากความมั่นใจสูงสุด $\le 70\%$ ระบบจะตอบกลับว่า `"ไม่พบข้อมูล"` (`is_found = False`) เพื่อลดการทำนายผิดพลาดกับภาพที่ไม่ใช่อาหารในขอบเขต
3. **ระบบตรวจสอบสารก่อภูมิแพ้ (`food_data.py`)**: ผู้ใช้สามารถติ๊กเลือกวัตถุดิบ/สารก่อภูมิแพ้ที่แพ้ (แบ่ง 5 กลุ่มหลัก) จากนั้นระบบจะจับคู่กับส่วนผสมของเมนูที่ตรวจพบและสรุปสถานะเป็น `safe`, `danger` หรือ `unspecified`
4. **Quick Links & Activity Logs**: บันทึกลิงก์ภาพทดสอบด่วนลง `ระบบงาน/quick_links.json` และบันทึกประวัติการใช้งานลง `ระบบงาน/logs.json` (แสดงผล 10 รายการล่าสุดบนหน้าแรก)
5. **Cloud-Ready Deployment**: รองรับ Docker / Docker Compose และ Railway / Render ด้วย PyTorch CPU-only + Gunicorn (`1 worker, 4 threads, timeout 120s`)

---

## 🗂️ 2. โครงสร้างโฟลเดอร์ตามประเภทงาน (Workspace Architecture)

ไฟล์ทั้งหมดถูกจัดกลุ่มตามประเภทงานดังนี้:

```text
หัวข้อพิเศษ/
├── 01_ชุดข้อมูลและโมเดล_AI/               # งานเตรียม Dataset, ผลรัน YOLO และบันทึก Prompt
│   ├── Dataset/                            # (Ignored in Git) THFOOD50-v1 และ THFOOD10_Balanced_500
│   ├── runs/                               # (Ignored in Git) โฟลเดอร์ผลลัพธ์ classify/val*
│   ├── create_balanced_dataset.py          # สคริปต์สร้าง Balanced Dataset (500 ภาพ/คลาส)
│   ├── Prompt.txt                          # Prompt ที่ใช้ออกแบบการ Train และหน้าเว็บ
│   ├── Street-Food-ในโมเดล.txt             # รายชื่อคลาสอาหารไทย 10 คลาสที่คัดเลือก
│   └── อาหารที่ทำ 10 อย่าง.txt             # บันทึกรายชื่ออาหารไทย-อังกฤษ
│
├── 02_เอกสารรายงานเล่ม/                    # งานจัดทำเอกสารบทที่ 2 และไฟล์ Word
│   ├── บทที่_2_หลักการและทฤษฎีที่เกี่ยวข้อง.docx
│   ├── บทที่_2_หลักการและทฤษฎีที่เกี่ยวข้อง_ฉบับปรับปรุง.md
│   └── create_chapter2_docx.py             # สคริปต์ Python (python-docx) สร้างไฟล์ .docx ปรับปรุง
│
├── 03_แผนภาพระบบ_Diagrams/                # งานแผนภาพวิเคราะห์และออกแบบระบบ
│   ├── Export_DFD.html                     # หน้าแสดงผล Data Flow Diagram (DFD)
│   ├── Export_Flowchart.html               # หน้าแสดงและดาวน์โหลด Flowchart บทที่ 3
│   ├── Export_PAD.html                     # หน้าแสดงและดาวน์โหลด Problem Analysis Diagram (PAD)
│   ├── flowchart_chapter3.{png,pdf,svg}    # ไฟล์แผนภาพ Flowchart ที่ Export แล้ว
│   ├── pad_diagram.{drawio,png,pdf,svg}    # ไฟล์แผนภาพ PAD ที่ Export แล้ว
│   ├── generate_flowchart.py               # สคริปต์ Matplotlib สร้าง flowchart_chapter3.*
│   ├── generate_pad.py                     # สคริปต์ Matplotlib (ใช้ฟอนต์ Kanit) สร้าง pad_diagram.*
│   └── generate_drawio.py                  # สคริปต์สร้างไฟล์ XML ของ pad_diagram.drawio
│
├── 04_สไลด์และบทพูดนำเสนอ/                 # งานนำเสนอหน้าห้องและสรุปการทำงานของระบบ
│   ├── Presentation_Slides_ThaiFood_YOLOv8.html      # สไลด์ Interactive Mode
│   ├── System_Workflow_Presentation_Summary.html     # หน้าเว็บสรุปการทำงานของระบบ
│   ├── สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8.html       # HTML 16:9 สำหรับแปลงเป็น PDF
│   ├── สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8.pdf
│   ├── สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8_Updated.pdf
│   ├── สรุปการทำงานของระบบ_ThaiFood_YOLOv8.pdf
│   ├── บทพูดนำเสนอหน้าห้อง_ThaiFood_YOLOv8.md        # สคริปต์บทพูดนำเสนอทีละสไลด์
│   ├── build_presentation_pdf.py           # สคริปต์ Playwright แปลง HTML 16:9 เป็น PDF
│   ├── previews/                           # ภาพ Preview สไลด์ (slide_1, slide_3, slide_8)
│   ├── static/presentation_images/         # ภาพอาหาร 10 เมนูสำหรับฝังในสไลด์
│   └── fonts/                              # ฟอนต์ Kanit-Regular, Kanit-Medium, Kanit-Bold
│
├── ระบบงาน/                                # เว็บแอปพลิเคชัน Flask + Docker (คงชื่อเดิม)
│   ├── app.py                              # Flask Server หลัก, YOLOv8 inference & Allergy matching
│   ├── food_data.py                        # ฐานข้อมูล ALLERGEN_CATEGORIES และ FOOD_DETAILS
│   ├── phukhao_thai_food.pt                # น้ำหนักโมเดล YOLOv8 (~69.24 MB)
│   ├── requirements.txt                    # Dependencies สำหรับ Production
│   ├── templates/index.html                # หน้า UI หลัก (Bootstrap 5 + Font Awesome + Kanit)
│   ├── static/                             # presentation_images/, uploads/ (ignored), results/ (ignored)
│   ├── logs.json                           # ประวัติกิจกรรมระบบ
│   ├── quick_links.json                    # รายการ URL ลิงก์ด่วน
│   ├── Dockerfile                          # Docker Image สำหรับ Build จากภายใน ระบบงาน/
│   ├── docker-compose.yml                  # รันทดสอบ Local Docker ผ่านพอร์ต 5000
│   ├── .dockerignore
│   ├── DEPLOY_RAILWAY_GUIDE.md             # คู่มือการ Deploy ขึ้น Railway/Render
│   ├── .venv/                              # (Ignored in Git) Python 3.11.9 Virtual Environment
│   └── (สำเนาไฟล์ HTML/PDF/Diagram ที่ app.py เสิร์ฟผ่าน route และใช้ใน Docker)
│
├── _OLD/                                   # (Ignored in Git) โค้ดและโมเดลเวอร์ชันเก่า
├── Dockerfile                              # Root Dockerfile (COPY ระบบงาน/ เข้า Container)
├── .dockerignore                           # ข้ามโฟลเดอร์งานที่ไม่ใช้ใน Docker Build
├── .gitignore
└── README.md
```

> [!IMPORTANT]
> **กฎสำคัญสำหรับ AI Session อื่นๆ:**
> 1. **ห้ามเปลี่ยนชื่อหรือย้ายโฟลเดอร์ `ระบบงาน/`** เพราะ `ระบบงาน/.venv/pyvenv.cfg` ผูกพาธแบบ Absolute กับ `...\หัวข้อพิเศษ\ระบบงาน\.venv` รวมถึง Root `Dockerfile` และคู่มือ `DEPLOY_RAILWAY_GUIDE.md` ต่างก็อ้างอิงโฟลเดอร์ `ระบบงาน/`
> 2. **รูปแบบสำเนาคู่ (Dual-Copy Pattern):** ไฟล์แผนภาพและสไลด์ใน `03_แผนภาพระบบ_Diagrams/` และ `04_สไลด์และบทพูดนำเสนอ/` มีสำเนาไว้ใน `ระบบงาน/` ด้วย เพื่อให้ `ระบบงาน/Dockerfile` (`COPY . .`) และฟังก์ชัน `resolve_file()` ใน `ระบบงาน/app.py` ทำงานได้สมบูรณ์เมื่อ Deploy แยกเฉพาะโฟลเดอร์ `ระบบงาน/` หากมีการแก้ไขหรือสร้างแผนภาพ/สไลด์ใหม่ อย่าลืมคัดลอกไฟล์ผลลัพธ์อัปเดตเข้า `ระบบงาน/` ด้วย

---

## 🧠 3. สถาปัตยกรรมระบบและโมเดล (System & Model Architecture)

### 3.1 รายชื่อคลาสอาหารทั้ง 10 เมนู (`THAI_CLASS_MAP` ใน `ระบบงาน/app.py`)
| ลำดับ | Class ID (Model Output) | ชื่อเมนูภาษาไทย |
| :---: | :--- | :--- |
| 1 | `PhatKaphrao` | ผัดกะเพรา |
| 2 | `KhaoMooTodGratiem` | ข้าวหมูทอดกระเทียม |
| 3 | `FriedKale` | ผัดคะน้า |
| 4 | `PadPakRuamMit` | ผัดผักรวมมิตร |
| 5 | `PadYordMala` | ผัดยอดมะระ |
| 6 | `BooPadPongali` | ปูผัดผงกะหรี่ |
| 7 | `TomYumGoong` | ต้มยำกุ้ง |
| 8 | `TomKhaGai` | ต้มข่าไก่ |
| 9 | `GaengJued` | แกงจืด |
| 10 | `YamWoonSen` | ยำวุ้นเส้น |

### 3.2 กระบวนการทำนายและตรวจจับสารก่อภูมิแพ้ (`POST /predict`)
```mermaid
flowchart LR
    A["รับภาพจากผู้ใช้\n(Upload File หรือ Image URL)"] --> B["บันทึกลง static/uploads/\n(UUID prefix)"]
    B --> C["รันโมเดล YOLOv8\n(phukhao_thai_food.pt)"]
    C --> D{"ตรวจสอบผลลัพธ์\n(probs หรือ boxes)"}
    D -- "ความมั่นใจ <= 0.70" --> E["is_found = False\nแจ้ง 'ไม่พบข้อมูล'"]
    D -- "ความมั่นใจ > 0.70" --> F["is_found = True\nดึงคลาส Top-1 + ภาพผลลัพธ์ลง static/results/"]
    F --> G["ค้นหาข้อมูลเมนูใน FOOD_DETAILS\n(food_data.py)"]
    G --> H{"เทียบกับรายการ\nuser_allergies"}
    H -- "พบส่วนผสมที่แพ้" --> I["allergy_status = 'danger'"]
    H -- "ไม่พบส่วนผสมที่แพ้" --> J["allergy_status = 'safe'"]
    H -- "ผู้ใช้ไม่ได้ติ๊กระบุ" --> K["allergy_status = 'unspecified'"]
    E & I & J & K --> L["บันทึกลง logs.json และส่ง JSON กลับหน้าเว็บ"]
```

### 3.3 กลุ่มสารก่อภูมิแพ้ใน `ระบบงาน/food_data.py` (`ALLERGEN_CATEGORIES`)
- **Seafood & Shellfish (`seafood`)**: `shrimp`, `crab`, `squid`, `fish_sauce`, `oyster_sauce`
- **Egg & Dairy (`dairy_egg`)**: `egg`, `egg_tofu`, `milk`, `coconut_milk`
- **Soy, Nuts & Gluten (`soy_nuts_grain`)**: `soy_sauce`, `soybean_paste`, `peanut`, `flour_gluten`
- **Meats (`meats`)**: `pork`, `chicken`
- **Vegetables, Herbs & Spices (`herbs_spices`)**: `chili`, `garlic`, `celery`, `curry_powder`

### 3.4 เส้นทาง API และหน้าเว็บทั้งหมด (`ระบบงาน/app.py`)
| Method & Path | หน้าที่ |
| :--- | :--- |
| `GET /` | แสดงหน้าหลัก (`templates/index.html`) พร้อม Quick Links, Logs 10 รายการล่าสุด, หมวดหมู่สารก่อภูมิแพ้ และข้อมูลเมนู |
| `POST /predict` | รับภาพ (`method=upload` หรือ `url`), รายการ `allergies` และ `save_quick_link` แล้วคืนผลทำนาย + สถานะภูมิแพ้เป็น JSON |
| `GET /api/food_details` | คืนค่า JSON ฐานข้อมูลเมนูอาหาร 10 ชนิด (`FOOD_DETAILS`) |
| `GET /api/allergens` | คืนค่า JSON หมวดหมู่สารก่อภูมิแพ้ (`ALLERGEN_CATEGORIES`) |
| `GET /flowchart` | เปิดดู `Export_Flowchart.html` |
| `GET /download/flowchart` / `<fmt>` | ดาวน์โหลด `flowchart_chapter3.{png,pdf,svg}` |
| `GET /dfd` | เปิดดู `Export_DFD.html` |
| `GET /pad` | เปิดดู `Export_PAD.html` |
| `GET /download/pad` / `<fmt>` | ดาวน์โหลด `pad_diagram.{png,pdf,svg,drawio}` |
| `GET /presentation` | เปิดดู `System_Workflow_Presentation_Summary.html` |
| `GET /slides` / `/presentation-slides` | เปิดดู `Presentation_Slides_ThaiFood_YOLOv8.html` |
| `GET /download/presentation` | ดาวน์โหลด `สรุปการทำงานของระบบ_ThaiFood_YOLOv8.pdf` |
| `GET /download/slides` / `/download/slides-pdf` | ดาวน์โหลดสไลด์ PDF (`สไลด์นำเสนอ_ThaiFood_YOLOv8_Visual.pdf` หรือไฟล์สำรองตามลำดับ) |

---

## 🛠️ 4. ขั้นตอนการทำงานของแต่ละส่วน (Step-by-Step Workflows)

### 4.1 การรันเว็บแอปพลิเคชันบนเครื่อง (Local Development)
สคริปต์และไลบรารีของเว็บอยู่ใน `ระบบงาน/` (ใช้ Python 3.11.9 ใน `ระบบงาน/.venv`):

```powershell
cd ระบบงาน
.\.venv\Scripts\python.exe app.py
```
จากนั้นเปิดเบราว์เซอร์ที่ `http://localhost:5000` (หรือระบุ `PORT` ผ่าน Environment Variable)

### 4.2 การสร้างและรันด้วย Docker / Deploy ขึ้น Railway
- **วิธีที่ 1 — รันจากภายใน `ระบบงาน/` (แนะนำสำหรับ Local Test หรือ Railway Root Directory = `/ระบบงาน`):**
  ```powershell
  cd ระบบงาน
  docker compose up --build
  ```
- **วิธีที่ 2 — Build จาก Root โครงการ:**
  ใช้ `Dockerfile` และ `.dockerignore` ที่ Root ซึ่งจะคัดลอกเฉพาะ `ระบบงาน/` เข้า Container และรันผ่าน:
  ```bash
  gunicorn --bind 0.0.0.0:${PORT:-5000} --workers 1 --threads 4 --timeout 120 app:app
  ```
  ดูรายละเอียดเพิ่มเติมได้ที่ [ระบบงาน/DEPLOY_RAILWAY_GUIDE.md](ระบบงาน/DEPLOY_RAILWAY_GUIDE.md)

### 4.3 การเตรียมชุดข้อมูล Balanced Dataset (`01_ชุดข้อมูลและโมเดล_AI/create_balanced_dataset.py`)
- คัดแยก 10 คลาสเป้าหมายจาก `THFOOD50-v1` และปรับสมดุลให้มีคลาสละ **500 ภาพ** (`TARGET_TRAIN = 400` / `TARGET_VAL = 100`, รวม 5,000 ภาพ)
- ใช้ Safe Food Augmentation (สุ่มพลิกซ้าย-ขวา 50%, หมุน $-12^\circ$ ถึง $+12^\circ$, ปรับ Brightness/Contrast/Color เล็กน้อย และ **ไม่พลิกแนวตั้ง**)
- **หมายเหตุสำหรับ AI Session:** ใน `create_balanced_dataset.py` มีค่า `SRC_BASE` และ `DST_BASE` ชี้ไปยังพาธเครื่องเดิม (`c:\Users\camer\OneDrive\Desktop\หัวข้อพิเศษ\Dataset\...`) หากต้องรันสคริปต์นี้ใหม่ ให้แก้ตัวแปรทั้งสองให้ชี้มาที่ `01_ชุดข้อมูลและโมเดล_AI/Dataset/...` ก่อน

### 4.4 การสร้าง/อัปเดตแผนภาพระบบ (`03_แผนภาพระบบ_Diagrams/`)
```powershell
# สร้าง Flowchart บทที่ 3 (PNG, PDF, SVG)
cd 03_แผนภาพระบบ_Diagrams
..\ระบบงาน\.venv\Scripts\python.exe generate_flowchart.py

# สร้าง PAD Diagram แบบ Grayscale ใช้ฟอนต์ Kanit (PNG 300 DPI, PDF, SVG)
..\ระบบงาน\.venv\Scripts\python.exe generate_pad.py

# สร้างไฟล์ Draw.io XML
..\ระบบงาน\.venv\Scripts\python.exe generate_drawio.py
```
> หากแก้ไขแผนภาพแล้วต้องการให้หน้าเว็บ `/download/flowchart/...` และ `/download/pad/...` อัปเดตด้วย ให้คัดลอกไฟล์ผลลัพธ์ไปทับใน `ระบบงาน/`

### 4.5 การสร้างสไลด์นำเสนอ PDF 16:9 (`04_สไลด์และบทพูดนำเสนอ/build_presentation_pdf.py`)
สคริปต์นี้ฝังฟอนต์ `fonts/Kanit-*.ttf`, ภาพอาหารใน `static/presentation_images/` และภาพแผนภาพจาก `../03_แผนภาพระบบ_Diagrams/` เป็น Base64 ลงใน HTML แล้วใช้ **Playwright (Chromium)** พิมพ์เป็น PDF สัดส่วน 16:9 (`297mm x 167.06mm`):
```powershell
cd 04_สไลด์และบทพูดนำเสนอ
python build_presentation_pdf.py
```
*(ต้องติดตั้ง `playwright` และ Chromium browser ใน environment ที่ใช้รันสคริปต์นี้)*

### 4.6 การสร้างเอกสารรายงานบทที่ 2 (`.docx`) (`02_เอกสารรายงานเล่ม/create_chapter2_docx.py`)
สคริปต์ใช้ `python-docx` สร้างไฟล์ `บทที่_2_หลักการและทฤษฎีที่เกี่ยวข้อง_ฉบับปรับปรุง.docx` ในโฟลเดอร์ `02_เอกสารรายงานเล่ม/`:
```powershell
cd 02_เอกสารรายงานเล่ม
python create_chapter2_docx.py
```
*(ต้องติดตั้ง `python-docx` ใน environment ที่ใช้รันสคริปต์นี้)*

---

## ⚠️ 5. ข้อควรระวังสำหรับ AI Session ถัดไป (Checklist)
- **ขนาดไฟล์โมเดล:** `ระบบงาน/phukhao_thai_food.pt` มีขนาด ~69.24 MB (ไม่เกินขีดจำกัด 100 MB ของ GitHub) ส่วน `01_ชุดข้อมูลและโมเดล_AI/Dataset/` (~3.8 GB), `_OLD/` และ `ระบบงาน/.venv/` ถูกกันออกใน `.gitignore` แล้ว
- **อย่าเผลอลบไฟล์ซ้ำใน `ระบบงาน/`:** แม้ไฟล์ HTML/PDF/Diagram จะมีอยู่ใน `03_แผนภาพระบบ_Diagrams/` และ `04_สไลด์และบทพูดนำเสนอ/` แต่สำเนาใน `ระบบงาน/` ยังจำเป็นต่อ `ระบบงาน/Dockerfile` และ Route ของ `app.py`
- **ไฟล์ชั่วคราว:** ภาพที่อัปโหลดทดสอบ (`ระบบงาน/static/uploads/`) และภาพผลทำนาย (`ระบบงาน/static/results/`) ถูก ignore ใน `.gitignore` และ `app.py` จะสร้างโฟลเดอร์ทั้งสองให้อัตโนมัติเมื่อเริ่มต้นทำงาน
