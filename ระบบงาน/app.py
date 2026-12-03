# ==============================================================================
# โครงการ: ระบบรู้จำและจำแนกประเภทอาหารไทยด้วย YOLOv8 (Thai Food Recognition)
# ไฟล์: app.py (เว็บแอปพลิเคชันหลัก พัฒนาด้วย Flask Framework)
# ฟีเจอร์เพิ่มเติม: ระบบตรวจจับการแพ้อาหาร (Food Allergy & Allergen Alert System)
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. การนำเข้าไลบรารีและโมดูลที่จำเป็น (Import Libraries)
# ------------------------------------------------------------------------------
import os              # ใช้จัดการระบบไฟล์ โฟลเดอร์ และตรวจสอบเส้นทางไฟล์ (Path)
import json            # ใช้แปลงข้อมูล Python (Dict/List) เป็นไฟล์ JSON และอ่านข้อมูล JSON
import datetime        # ใช้จัดการวันและเวลา สำหรับบันทึก Timestamp ในประวัติการทำงาน (Logs)
import urllib.request  # ใช้ส่งคำขอผ่านเครือข่าย เพื่อดาวน์โหลดภาพจากลิงก์ URL ที่ผู้ใช้ป้อนเข้ามา
import uuid            # ใช้สร้างรหัสสุ่มเฉพาะ (Universally Unique Identifier) เพื่อตั้งชื่อไฟล์ไม่ให้ซ้ำกัน

# นำเข้าคลาสและฟังก์ชันจาก Flask สำหรับจัดการระบบเว็บเซิร์ฟเวอร์
from flask import (
    Flask,             # คลาสหลักสำหรับสร้างอินสแตนซ์ของเว็บแอปพลิเคชัน Flask
    render_template,   # ฟังก์ชันสำหรับประมวลผลและแสดงผลไฟล์เทมเพลต HTML
    request,           # ออบเจกต์สำหรับรับข้อมูลที่ส่งมาจากผู้ใช้ (Form, Files, URL Query)
    redirect,          # ฟังก์ชันสั่งให้เบราว์เซอร์เปลี่ยนเส้นทาง URL ไปยังหน้าที่ต้องการ
    url_for,           # ฟังก์ชันสร้าง URL ของ Static files หรือ Endpoint ฟังก์ชันต่างๆ
    jsonify,           # ฟังก์ชันแปลงข้อมูลให้อยู่ในรูปแบบ JSON ส่งกลับไปยัง Frontend
    send_file          # ฟังก์ชันส่งไฟล์เอกสารหรือรูปภาพกลับไปให้ผู้ใช้เปิดดูหรือดาวน์โหลด
)

from werkzeug.utils import secure_filename  # กรองชื่อไฟล์ที่อัปโหลดให้ปลอดภัย ป้องกันช่องโหว่ความปลอดภัย
from ultralytics import YOLO                # นำเข้าโมดูลโมเดล YOLOv8 จาก Ultralytics เพื่อใช้ทำนายรูปภาพอาหาร

# นำเข้าฐานข้อมูลวัตถุดิบ ส่วนผสม และสารก่อภูมิแพ้ของอาหารไทย 10 ชนิด (ภาษาไทยและอังกฤษ)
from food_data import ALLERGEN_CATEGORIES, FOOD_DETAILS

# ------------------------------------------------------------------------------
# 2. การกำหนดค่าเริ่มต้นของเว็บแอปพลิเคชัน (Flask App Configuration)
# ------------------------------------------------------------------------------
# หาไดเรกทอรีหลักของไฟล์ app.py เพื่อให้การอ้างอิงไฟล์ทำงานได้ถูกต้องทุกสภาพแวดล้อม (Local & Docker)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# สร้างอินสแตนซ์ของ Flask สำหรับเป็นตัวควบคุมระบบเว็บทั้งหมด
app = Flask(__name__)

# กำหนดโฟลเดอร์สำหรับจัดเก็บไฟล์ภาพต้นฉบับที่ผู้ใช้อัปโหลดเข้ามา
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'static', 'uploads')

# กำหนดโฟลเดอร์สำหรับจัดเก็บไฟล์ภาพผลลัพธ์ที่ผ่านการทำนายของ YOLOv8 แล้ว
app.config['RESULT_FOLDER'] = os.path.join(BASE_DIR, 'static', 'results')

# กำหนด Secret Key สำหรับความปลอดภัยและการจัดการเซสชัน (Session) ภายในระบบ
app.secret_key = 'supersecretkey'

# ตรวจสอบและสร้างโฟลเดอร์ uploads อัตโนมัติ (หากยังไม่มีโฟลเดอร์นี้) โดย exist_ok=True จะไม่แจ้ง Error หากโฟลเดอร์มีอยู่แล้ว
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ตรวจสอบและสร้างโฟลเดอร์ results อัตโนมัติ (หากยังไม่มีโฟลเดอร์นี้)
os.makedirs(app.config['RESULT_FOLDER'], exist_ok=True)

# ------------------------------------------------------------------------------
# 3. การโหลดโมเดลตรวจจับอาหารไทย YOLOv8 (Model Loading)
# ------------------------------------------------------------------------------
# กำหนดที่อยู่ไฟล์น้ำหนักของโมเดล YOLOv8 ที่ผ่านการเทรนแล้ว (Model Weights)
MODEL_PATH = os.path.join(BASE_DIR, 'phukhao_thai_food.pt') 

try:
    # ทำการโหลดโมเดล YOLOv8 เข้าสู่หน่วยความจำเพื่อเตรียมใช้งานตรวจจับ
    model = YOLO(MODEL_PATH)
except Exception as e:
    # หากเกิดข้อผิดพลาดในการโหลดโมเดล ให้พิมพ์ข้อความแจ้งเตือนลงบนคอนโซล
    print(f"Failed to load model: {e}")
    # กำหนดค่าโมเดลให้เป็น None เพื่อให้ระบบสลับไปใช้โหมดสำรอง (Fallback) โดยที่เว็บไม่แครช
    model = None

# ------------------------------------------------------------------------------
# 4. พจนานุกรมแปลชื่อคลาสอาหารเป็นภาษาไทย (Thai Class Mapping Dictionary)
# ------------------------------------------------------------------------------
# จับคู่ชื่อคลาสภาษาอังกฤษที่โมเดลส่งออกมา ให้แสดงผลเป็นชื่อเมนูอาหารไทยที่เข้าใจง่าย
THAI_CLASS_MAP = {
    "PhatKaphrao": "ผัดกะเพรา",
    "KhaoMooTodGratiem": "ข้าวหมูทอดกระเทียม",
    "FriedKale": "ผัดคะน้า",
    "PadPakRuamMit": "ผัดผักรวมมิตร",
    "PadYordMala": "ผัดยอดมะระ",
    "BooPadPongali": "ปูผัดผงกะหรี่",
    "TomYumGoong": "ต้มยำกุ้ง",
    "TomKhaGai": "ต้มข่าไก่",
    "GaengJued": "แกงจืด",
    "YamWoonSen": "ยำวุ้นเส้น"
}

# กำหนดชื่อไฟล์จัดเก็บลิงก์ด่วน (Quick Links) และไฟล์ประวัติการทำงาน (Logs)
QUICK_LINKS_FILE = os.path.join(BASE_DIR, 'quick_links.json')
LOGS_FILE = os.path.join(BASE_DIR, 'logs.json')

# ฟังก์ชันช่วยค้นหาพาธไฟล์เอกสาร รองรับทั้งใน BASE_DIR และ Parent Directory
def resolve_file(filename):
    """ฟังก์ชันช่วยหาที่อยู่ไฟล์เอกสาร/แผนภาพ รองรับทั้งใน BASE_DIR และโฟลเดอร์แม่"""
    p = os.path.join(BASE_DIR, filename)
    if os.path.exists(p):
        return p
    parent_p = os.path.join(BASE_DIR, '..', filename)
    if os.path.exists(parent_p):
        return parent_p
    return p

# ------------------------------------------------------------------------------
# 5. ฟังก์ชันช่วยเหลือสำหรับอ่านและเขียนข้อมูล JSON (Helper Functions)
# ------------------------------------------------------------------------------
def load_json(filepath):
    """ฟังก์ชันสำหรับอ่านข้อมูลจากไฟล์ JSON และคืนค่าเป็น List"""
    # ตรวจสอบว่าไฟล์ JSON นั้นมีอยู่จริงในระบบหรือไม่
    if os.path.exists(filepath):
        # เปิดไฟล์ในโหมดอ่าน (read) โดยระบุการเข้ารหัส UTF-8 เพื่อรองรับภาษาไทย
        with open(filepath, 'r', encoding='utf-8') as f:
            try:
                # แปลงข้อมูล JSON เป็น Python List/Dictionary
                return json.load(f)
            except json.JSONDecodeError:
                # หากไฟล์เสียหายหรือไม่ตรงตามรูปแบบ JSON ให้คืนค่าเป็น List ว่าง
                return []
    # หากไม่มีไฟล์ ให้คืนค่าเป็น List ว่าง
    return []

def save_json(filepath, data):
    """ฟังก์ชันสำหรับบันทึกข้อมูล Python ลงไฟล์ JSON"""
    # เปิดไฟล์ในโหมดเขียนทับ (write) พร้อมกำหนด UTF-8
    with open(filepath, 'w', encoding='utf-8') as f:
        # บันทึกข้อมูลเป็น JSON โดยตั้ง indent=4 ให้อ่านง่าย และ ensure_ascii=False เพื่อให้อ่านภาษาไทยออก
        json.dump(data, f, ensure_ascii=False, indent=4)

def log_activity(action, details):
    """ฟังก์ชันบันทึกกิจกรรมและประวัติการทำงานลงในไฟล์ logs.json"""
    # โหลดประวัติเดิมขึ้นมาก่อน
    logs = load_json(LOGS_FILE)
    # เพิ่มกิจกรรมใหม่ พร้อมระบุวันเวลาปัจจุบัน (Timestamp)
    logs.append({
        'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), # บันทึกเวลา เช่น 2026-10-05 09:30:00
        'action': action,                                                    # ประเภทกิจกรรม เช่น Upload, Prediction
        'details': details                                                   # รายละเอียดของกิจกรรม
    })
    # บันทึกข้อมูลประวัติที่อัปเดตแล้วลงไฟล์ logs.json
    save_json(LOGS_FILE, logs)

# ------------------------------------------------------------------------------
# 6. ส่วนการจัดการเส้นทางหน้าเว็บ (Routing & Views)
# ------------------------------------------------------------------------------

# เส้นทางหน้าแรกของระบบ (Homepage)
@app.route('/')
def index():
    # โหลดรายการลิงก์รูปภาพด่วนที่เคยบันทึกไว้
    quick_links = load_json(QUICK_LINKS_FILE)
    # โหลดประวัติกิจกรรมทั้งหมด
    logs = load_json(LOGS_FILE)
    # ทำการกลับลำดับประวัติ และเลือกมาเฉพาะ 10 รายการล่าสุด เพื่อแสดงผลบนหน้าจอ
    recent_logs = list(reversed(logs))[:10]
    # ส่งข้อมูลไปยังหน้า index.html เพื่อเรนเดอร์หน้าเว็บ พร้อมข้อมูลสารก่อภูมิแพ้และส่วนผสม
    return render_template(
        'index.html',
        classes=list(THAI_CLASS_MAP.values()),
        quick_links=quick_links,
        logs=recent_logs,
        allergen_categories=ALLERGEN_CATEGORIES,
        food_details=FOOD_DETAILS
    )

# เส้นทาง API ส่งรายการฐานข้อมูลอาหาร 10 ชนิดให้หน้าบ้านใช้งาน
@app.route('/api/food_details')
def api_food_details():
    return jsonify(FOOD_DETAILS)

# เส้นทาง API ส่งหมวดหมู่วัตถุดิบและสารก่อภูมิแพ้
@app.route('/api/allergens')
def api_allergens():
    return jsonify(ALLERGEN_CATEGORIES)

# เส้นทางสำหรับดาวน์โหลดไฟล์ Flowchart ตามนามสกุลที่ต้องการ (PNG, PDF, SVG)
@app.route('/download/flowchart')
@app.route('/download/flowchart/<fmt>')
def download_flowchart(fmt='png'):
    fmt = fmt.lower() # แปลงฟอร์แมตเป็นตัวพิมพ์เล็ก
    if fmt == 'pdf':
        filename = 'flowchart_chapter3.pdf'
        mimetype = 'application/pdf'
    elif fmt == 'svg':
        filename = 'flowchart_chapter3.svg'
        mimetype = 'image/svg+xml'
    else:
        filename = 'flowchart_chapter3.png'
        mimetype = 'image/png'
    # ส่งไฟล์ให้ผู้ใช้ดาวน์โหลดลงเครื่องทันที (as_attachment=True)
    target = resolve_file(filename)
    return send_file(target, as_attachment=True, download_name=filename, mimetype=mimetype)

# เส้นทางเปิดดูแผนภาพ Flowchart บนเบราว์เซอร์
@app.route('/flowchart')
def view_flowchart():
    return send_file(resolve_file('Export_Flowchart.html'))

# เส้นทางเปิดดูแผนภาพกระแสข้อมูล (Data Flow Diagram - DFD) บนเบราว์เซอร์
@app.route('/dfd')
def view_dfd():
    return send_file(resolve_file('Export_DFD.html'))

# เส้นทางเปิดดูแผนภาพ Problem Analysis Diagram (PAD) บนเบราว์เซอร์
@app.route('/pad')
def view_pad():
    return send_file(resolve_file('Export_PAD.html'))

# เส้นทางสำหรับดาวน์โหลดแผนภาพ PAD Diagram ตามฟอร์แมตต่างๆ (PNG, PDF, SVG, Draw.io)
@app.route('/download/pad')
@app.route('/download/pad/<fmt>')
def download_pad(fmt='png'):
    fmt = fmt.lower()
    if fmt == 'pdf':
        filename = 'pad_diagram.pdf'
        mimetype = 'application/pdf'
    elif fmt == 'svg':
        filename = 'pad_diagram.svg'
        mimetype = 'image/svg+xml'
    elif fmt == 'drawio' or fmt == 'xml':
        filename = 'pad_diagram.drawio'
        mimetype = 'application/xml'
    else:
        filename = 'pad_diagram.png'
        mimetype = 'image/png'
    target = resolve_file(filename)
    return send_file(target, as_attachment=True, download_name=filename, mimetype=mimetype)

# เส้นทางเปิดดูเอกสารสไลด์สรุปการทำงานของระบบ (Presentation Web)
@app.route('/presentation')
def view_presentation():
    return send_file(resolve_file('System_Workflow_Presentation_Summary.html'))

# เส้นทางเปิดดูสไลด์นำเสนอหน้าห้องแบบ Interactive พร้อมบทพูด (Presentation Slides Mode)
@app.route('/slides')
@app.route('/presentation-slides')
def view_slides():
    return send_file(resolve_file('Presentation_Slides_ThaiFood_YOLOv8.html'))

# เส้นทางดาวน์โหลดเอกสารสรุปการทำงานของระบบเป็นไฟล์ PDF
@app.route('/download/presentation')
def download_presentation():
    target = resolve_file('สรุปการทำงานของระบบ_ThaiFood_YOLOv8.pdf')
    return send_file(target, as_attachment=True, download_name='สรุปการทำงานของระบบ_ThaiFood_YOLOv8.pdf', mimetype='application/pdf')

# เส้นทางดาวน์โหลดสไลด์นำเสนอหน้าห้องพร้อมรูปภาพเป็นไฟล์ PDF
@app.route('/download/slides')
@app.route('/download/slides-pdf')
def download_slides_pdf():
    candidates = [
        'สไลด์นำเสนอ_ThaiFood_YOLOv8_Visual.pdf',
        'สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8_Updated.pdf',
        'สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8.pdf'
    ]
    for c in candidates:
        target = resolve_file(c)
        if os.path.exists(target):
            return send_file(target, as_attachment=True, download_name='สไลด์นำเสนอ_ThaiFood_YOLOv8.pdf', mimetype='application/pdf')
    return "File not found", 404

# ------------------------------------------------------------------------------
# 7. เส้นทางหลักสำหรับประมวลผลและทำนายเมนูอาหาร (Predict Route)
# ------------------------------------------------------------------------------
@app.route('/predict', methods=['POST'])
def predict():
    # รับวิธีการส่งภาพเข้ามาจากแบบฟอร์ม ('upload' หรือ 'url')
    upload_method = request.form.get('method')
    # ตรวจสอบว่าผู้ใช้ติ๊กเลือกบันทึก URL เป็น Quick Link หรือไม่
    save_quick_link = request.form.get('save_quick_link') == 'on'
    
    # รับรายการสารก่อภูมิแพ้หรือวัตถุดิบที่ผู้ใช้ระบุว่าแพ้ (ส่งมาเป็น JSON String หรือ List)
    user_allergies = []
    raw_allergies = request.form.get('allergies')
    if raw_allergies:
        try:
            user_allergies = json.loads(raw_allergies)
        except Exception:
            user_allergies = request.form.getlist('allergies')
    else:
        user_allergies = request.form.getlist('allergies')
    
    # กรองเฉพาะค่าที่ไม่ว่าง
    user_allergies = [a.strip() for a in user_allergies if a and str(a).strip()]

    img_path = None # ตัวแปรเก็บที่อยู่ไฟล์ภาพบนเครื่องเซิร์ฟเวอร์
    filename = None # ตัวแปรเก็บชื่อไฟล์ภาพ
    
    # กรณีที่ 1: ผู้ใช้อัปโหลดไฟล์รูปภาพจากเครื่อง
    if upload_method == 'upload':
        file = request.files.get('file') # รับไฟล์ภาพที่ส่งมา
        if file and file.filename != '':
            # ทำความสะอาดชื่อไฟล์ ป้องกันอักขระแปลกปลอม
            filename = secure_filename(file.filename)
            # เติมรหัส UUID สุ่มนำหน้า เพื่อป้องกันชื่อไฟล์ซ้ำกัน
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            # กำหนดเส้นทางบันทึกไฟล์ภาพลงโฟลเดอร์ uploads
            img_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            # บันทึกไฟล์ภาพลงในโฟลเดอร์ uploads
            file.save(img_path)
            filename = unique_filename
            # บันทึกประวัติกิจกรรมลง logs.json
            log_activity('Upload File', f'Uploaded file: {file.filename}')
    
    # กรณีที่ 2: ผู้ใช้ป้อนลิงก์รูปภาพ (Image URL)
    elif upload_method == 'url':
        url = request.form.get('url') # ดึงค่า URL ที่ผู้ใช้ป้อนเข้ามา
        if url:
            # หากผู้ใช้เลือกให้บันทึกลิงก์ลัด
            if save_quick_link:
                links = load_json(QUICK_LINKS_FILE)
                # ตรวจสอบว่า URL นี้ยังไม่มีอยู่ในระบบ เพื่อไม่ให้บันทึกซ้ำ
                if url not in [l['url'] for l in links]:
                    # นำส่วนท้ายของ URL มาตั้งเป็นชื่อเมนูลัดย่อ
                    name = url.split('/')[-1]
                    if len(name) > 20 or not name:
                        name = "Saved Image URL"
                    links.append({'url': url, 'name': name})
                    # บันทึกรายการลิงก์ลัดลงไฟล์ JSON
                    save_json(QUICK_LINKS_FILE, links)
                    log_activity('Quick Link', f'Saved URL as Quick Link')
            
            try:
                # สร้างคำขอดาวน์โหลดภาพ โดยใส่ Header User-Agent ป้องกันไม่ให้เว็บไซต์ต้นทางบล็อกการดาวน์โหลด
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                # สุ่มตั้งชื่อไฟล์ใหม่ด้วย UUID นามสกุล .jpg
                filename = f"{uuid.uuid4().hex}.jpg"
                img_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                # ดาวน์โหลดข้อมูลรูปภาพจากอินเทอร์เน็ต แล้วเขียนลงไฟล์ในโฟลเดอร์ uploads
                with urllib.request.urlopen(req) as response, open(img_path, 'wb') as out_file:
                    out_file.write(response.read())
                log_activity('Upload URL', f'Downloaded image from URL')
            except Exception as e:
                # หากไม่สามารถดาวน์โหลดภาพได้ ให้บันทึก Error และส่งข้อความแจ้งเตือนกลับไปยัง Frontend
                log_activity('Error', f'Failed to download URL: {str(e)}')
                return jsonify({'error': f'Failed to download image from URL: {str(e)}'})

    # ตรวจสอบว่ามีไฟล์รูปภาพและไฟล์นั้นอยู่จริงบนเซิร์ฟเวอร์หรือไม่
    if not img_path or not os.path.exists(img_path):
        return jsonify({'error': 'No image provided or failed to load'})

    # กำหนดชื่อและพาธสำหรับเก็บไฟล์รูปภาพผลลัพธ์ที่จะแสดง Bounding Box / ผลการทำนาย
    result_filename = f"res_{filename}"
    result_path = os.path.join(app.config['RESULT_FOLDER'], result_filename)
    
    # --------------------------------------------------------------------------
    # การตั้งค่าเกณฑ์ความมั่นใจและการประมวลผลด้วยโมเดล YOLOv8
    # --------------------------------------------------------------------------
    CONF_THRESHOLD = 0.70  # เกณฑ์ค่าความมั่นใจขั้นต่ำ 70% (0.70) หากไม่ถึงเกณฑ์จะถือว่าไม่พบข้อมูล
    predictions = []       # ลิสต์เก็บข้อความผลการทำนายที่จะนำไปแสดงผล
    is_found = False       # ตัวแปรสถานะ: True = พบเมนูอาหาร, False = ไม่พบข้อมูล
    notifier = None        # ข้อความแจ้งเตือนสถานะเพิ่มเติม (กรณีไม่พบข้อมูล)
    max_conf = 0.0         # ตัวแปรเก็บค่าความมั่นใจสูงสุดที่โมเดลทำนายได้
    top_class_id = None    # รหัสคลาสที่ตรวจพบอันดับ 1 (สำหรับดึงข้อมูลวัตถุดิบ)

    # ตรวจสอบว่าโมเดลพร้อมใช้งานหรือไม่
    if model:
        try:
            # นำรูปภาพส่งเข้าโมเดล YOLOv8 เพื่อทำการวิเคราะห์และทำนาย
            results = model(img_path)
            res = results[0] # รับผลลัพธ์แรกของการทำนาย
            
            # สั่งให้ YOLO วาดผลลัพธ์และบันทึกภาพลงในโฟลเดอร์ results
            res.save(filename=result_path)
            
            # ตรวจสอบกรณีที่ 1: โมเดลเป็นแบบ Image Classification (จำแนกทั้งภาพ)
            if hasattr(res, 'probs') and res.probs is not None:
                # ดึง 5 อันดับแรกที่มีความน่าจะเป็นสูงสุด
                top5_indices = res.probs.top5
                top5_confs = res.probs.top5conf.tolist()
                
                # หาค่าความมั่นใจอันดับสูงสุด (Top-1)
                if top5_confs:
                    max_conf = float(top5_confs[0])

                # ตรวจสอบว่าค่าความมั่นใจสูงสุด เกินเกณฑ์ 70% (CONF_THRESHOLD) หรือไม่
                if max_conf > CONF_THRESHOLD:
                    is_found = True # ยืนยันว่าพบอาหารที่ตรงตามเกณฑ์
                    # บันทึกรหัสคลาสอันดับที่ 1
                    top_idx = int(top5_indices[0])
                    top_class_id = res.names[top_idx] if top_idx in res.names else str(top_idx)

                    num_preds = min(3, len(top5_indices)) # เลือกแสดงผล 3 อันดับแรก
                    for i in range(num_preds):
                        idx = int(top5_indices[i])       # ดัชนีของคลาสอาหาร
                        conf = float(top5_confs[i])      # ค่าความมั่นใจของคลาสนั้น
                        # หาชื่อคลาสภาษาอังกฤษ
                        eng_name = res.names[idx] if idx in res.names else str(idx)
                        # แปลงเป็นชื่ออาหารภาษาไทยจาก Dictionary
                        thai_name = THAI_CLASS_MAP.get(eng_name, eng_name)
                        # กำหนดไอคอน: อันดับที่ 1 ได้เหรียญทอง 🏆, อันดับรองลงมาได้จุด 🔹
                        prefix = "🏆 " if i == 0 else "🔹 "
                        # จัดฟอร์แมตข้อความ เช่น "🏆 ผัดกะเพรา (92.5%)"
                        predictions.append(f"{prefix}{thai_name} ({conf*100:.1f}%)")
                else:
                    # หากความมั่นใจสูงสุดไม่ถึง 70% ถือว่าไม่พบอาหารที่มั่นใจเพียงพอ
                    is_found = False
                    notifier = "ไม่พบข้อมูล"
                    predictions = ["ไม่พบข้อมูล"]

            # ตรวจสอบกรณีที่ 2: โมเดลเป็นแบบ Object Detection (ตรวจจับกล่อง Bounding Box)
            elif hasattr(res, 'boxes') and res.boxes is not None:
                # กรองเฉพาะกล่องที่มีค่าความมั่นใจสูงกว่าเกณฑ์ 70% เท่านั้น
                valid_boxes = [box for box in res.boxes if float(box.conf[0]) > CONF_THRESHOLD]
                
                # หาค่าความมั่นใจที่สูงที่สุดในบรรดากล่องทั้งหมดที่ตรวจจับได้
                if res.boxes:
                    max_conf = max([float(box.conf[0]) for box in res.boxes])

                # หากมีกล่องที่ผ่านเกณฑ์ความมั่นใจ 70%
                if valid_boxes:
                    is_found = True
                    # หากล่องที่มีค่าความมั่นใจสูงสุด
                    best_box = max(valid_boxes, key=lambda b: float(b.conf[0]))
                    best_cls_id = int(best_box.cls[0])
                    top_class_id = res.names[best_cls_id] if best_cls_id in res.names else str(best_cls_id)

                    for box in valid_boxes:
                        cls_id = int(box.cls[0])       # รหัสคลาสของวัตถุ
                        conf = float(box.conf[0])      # ค่าความมั่นใจของวัตถุ
                        eng_name = res.names[cls_id] if cls_id in res.names else str(cls_id)
                        thai_name = THAI_CLASS_MAP.get(eng_name, eng_name)
                        predictions.append(f"📦 {thai_name} ({conf*100:.1f}%)")
                else:
                    # หากไม่มีกล่องใดเลยที่ความมั่นใจถึง 70%
                    is_found = False
                    notifier = "ไม่พบข้อมูล"
                    predictions = ["ไม่พบข้อมูล"]
            else:
                # กรณีโมเดลไม่ส่งผลลัพธ์ probs หรือ boxes ออกมา
                is_found = False
                notifier = "ไม่พบข้อมูล"
                predictions = ["ไม่พบข้อมูล"]
                
            # บันทึกประวัติกิจกรรมผลการทำนายลง logs.json
            if is_found:
                log_activity('Prediction', f'Detected: {", ".join(predictions)}')
            else:
                log_activity('Prediction', f'ไม่พบข้อมูล (ความมั่นใจสูงสุด {max_conf*100:.1f}% <= 70%)')

        except Exception as e:
            # กรณีเกิดข้อผิดพลาดในการประมวลผลของโมเดล
            log_activity('Error', f'Prediction failed: {str(e)}')
            # ก็อปปี้ภาพต้นฉบับไปเป็นภาพผลลัพธ์ เพื่อไม่ให้หน้าเว็บแสดงผลรูปภาพขาดหาย
            import shutil
            shutil.copy(img_path, result_path)
            notifier = "เกิดข้อผิดพลาดในการประมวลผล"
    else:
        # กรณีไม่มีโมเดล หรือโหลดโมเดลไม่สำเร็จตั้งแต่แรก (Fallback)
        import shutil
        shutil.copy(img_path, result_path)
        log_activity('Warning', 'No YOLO model loaded. Displaying uploaded image.')
        notifier = "ยังไม่ได้โหลดโมเดล YOLO"

    # --------------------------------------------------------------------------
    # การประมวลผลระบบตรวจสอบการแพ้อาหาร (Food Allergy Matching System)
    # --------------------------------------------------------------------------
    food_info = None
    matched_allergens = []
    allergy_status = 'unspecified'  # 'unspecified' (ไม่ได้ติ๊ก), 'safe' (ปลอดภัย), 'danger' (พบส่วนผสมที่แพ้)

    if is_found and top_class_id:
        # ดึงข้อมูลส่วนผสมและวัตถุดิบของอาหารจานที่ตรวจพบ
        food_info = FOOD_DETAILS.get(top_class_id)
        if food_info:
            ingredients = food_info.get('ingredients', [])
            
            # ตรวจสอบว่าในอาหารจานนี้ มีส่วนผสมใดที่ตรงกับที่ผู้ใช้ติ๊กว่าแพ้หรือไม่
            if user_allergies:
                for ing in ingredients:
                    if ing.get('key') in user_allergies:
                        matched_allergens.append(ing)

                # สรุปผลสถานะความปลอดภัย
                if len(matched_allergens) > 0:
                    allergy_status = 'danger'  # ⚠️ พบวัตถุดิบที่ผู้ใช้แพ้
                    log_activity('Allergy Warning', f'Allergen found in {food_info["name_th"]}: {", ".join([i["name_th"] for i in matched_allergens])}')
                else:
                    allergy_status = 'safe'    # ✅ ปลอดภัย ไม่พบวัตถุดิบที่ระบุว่าแพ้
            else:
                allergy_status = 'unspecified' # ยังไม่ได้ระบุการแพ้

    # ส่งผลลัพธ์ทั้งหมดกลับไปยังหน้าเว็บในรูปแบบ JSON
    return jsonify({
        'original': url_for('static', filename=f'uploads/{filename}'),       # URL ของภาพต้นฉบับ
        'result': url_for('static', filename=f'results/{result_filename}'),   # URL ของภาพผลลัพธ์
        'predictions': predictions,                                           # รายการข้อความเมนูอาหารที่ตรวจพบ
        'is_found': is_found,                                                 # สถานะพบหรือไม่พบอาหาร (>70%)
        'notifier': notifier,                                                 # ข้อความแจ้งเตือน (กรณีไม่พบข้อมูลหรือ error)
        'max_conf': round(max_conf * 100, 1),                                 # เปอร์เซ็นต์ความมั่นใจสูงสุด (ปัดทศนิยม 1 ตำแหน่ง)
        'top_class_id': top_class_id,                                         # รหัสคลาสอาหารที่ตรวจพบ
        'food_info': food_info,                                               # ข้อมูลวัตถุดิบและส่วนผสมทั้งหมด (ไทย-อังกฤษ)
        'matched_allergens': matched_allergens,                               # รายการวัตถุดิบที่ผู้ใช้แพ้และพบในอาหารนี้
        'allergy_status': allergy_status,                                     # สถานะความปลอดภัย ('safe', 'danger', 'unspecified')
        'user_allergies': user_allergies                                      # รายการคีย์ที่ผู้ใช้ติ๊กไว้
    })

# ------------------------------------------------------------------------------
# 8. ส่วนเริ่มต้นการทำงานของเซิร์ฟเวอร์ (Application Entry Point)
# ------------------------------------------------------------------------------
if __name__ == '__main__':
    # รองรับการรับ PORT จาก Environment Variable ของ Cloud Server (Railway, Render, Fly, Docker)
    port = int(os.environ.get('PORT', 5000))
    # host='0.0.0.0' เพื่อให้สามารถเชื่อมต่อเข้ามาจากภายนอก Docker Container ได้
    app.run(host='0.0.0.0', port=port, debug=False)