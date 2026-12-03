import os
import random
import shutil
import sys
from PIL import Image, ImageEnhance

sys.stdout.reconfigure(encoding='utf-8')

# กำหนด Seed เพื่อความแม่นยำและทำซ้ำได้ (Reproducibility)
random.seed(42)

CLASSES = [
    ("BooPadPongali", "ปูผัดผงกะหรี่"),
    ("FriedKale", "ผัดคะน้า"),
    ("GaengJued", "แกงจืด"),
    ("KhaoMooTodGratiem", "ข้าวหมูทอดกระเทียม"),
    ("PadPakRuamMit", "ผัดผักรวมมิตร"),
    ("PadYordMala", "ผัดยอดมะระ"),
    ("PhatKaphrao", "ผัดกะเพรา"),
    ("TomKhaGai", "ต้มข่าไก่"),
    ("TomYumGoong", "ต้มยำกุ้ง"),
    ("YamWoonSen", "ยำวุ้นเส้น")
]

SRC_BASE = r"c:\Users\camer\OneDrive\Desktop\หัวข้อพิเศษ\Dataset\THFOOD50-v1"
DST_BASE = r"c:\Users\camer\OneDrive\Desktop\หัวข้อพิเศษ\Dataset\THFOOD10_Balanced_500"

TARGET_TRAIN = 400  # 80%
TARGET_VAL = 100    # 20%
TARGET_TOTAL = 500  # รวม 500 ภาพต่อคลาส

def apply_safe_food_augmentation(img: Image.Image) -> Image.Image:
    """
    Augmentation ที่ออกแบบเฉพาะสำหรับภาพอาหาร:
    - ไม่พลิกแนวตั้ง (เพราะอาหารคว่ำจะผิดธรรมชาติ)
    - หมุนเล็กน้อย (-12 ถึง +12 องศา)
    - ปรับแสงและคอนทราสต์อย่างนุ่มนวล (+/- 10-15%)
    - ซูม/ตัดขอบเล็กน้อย
    """
    # 1. พลิกซ้าย-ขวา 50%
    if random.random() > 0.5:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
        
    # 2. หมุนมุมเอียงเล็กน้อย (-12 ถึง +12 องศา) โดยคงขนาดเดิม
    angle = random.uniform(-12.0, 12.0)
    img = img.rotate(angle, resample=Image.BILINEAR, expand=False)
    
    # 3. ปรับความสว่าง (Brightness) 0.88 - 1.15
    b_factor = random.uniform(0.88, 1.15)
    img = ImageEnhance.Brightness(img).enhance(b_factor)
    
    # 4. ปรับคอนทราสต์ (Contrast) 0.90 - 1.12
    c_factor = random.uniform(0.90, 1.12)
    img = ImageEnhance.Contrast(img).enhance(c_factor)
    
    # 5. ปรับความอิ่มตัวสี (Color Saturation) 0.92 - 1.10
    s_factor = random.uniform(0.92, 1.10)
    img = ImageEnhance.Color(img).enhance(s_factor)
    
    return img

print("=" * 70)
print("🚀 เริ่มต้นกระบวนการสร้างชุดข้อมูล Balanced 500 ภาพ/คลาส (รวม 5,000 ภาพ)")
print("=" * 70)

summary_stats = []

for class_en, class_th in CLASSES:
    train_src_dir = os.path.join(SRC_BASE, "train", class_en)
    val_src_dir = os.path.join(SRC_BASE, "val", class_en)
    
    # รวบรวมภาพจริงทั้งหมดของคลาสนี้
    all_real_files = []
    if os.path.exists(train_src_dir):
        for f in os.listdir(train_src_dir):
            if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                all_real_files.append(os.path.join(train_src_dir, f))
    if os.path.exists(val_src_dir):
        for f in os.listdir(val_src_dir):
            if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                all_real_files.append(os.path.join(val_src_dir, f))
                
    total_real = len(all_real_files)
    random.shuffle(all_real_files)
    
    # แยก Val Set 100 ภาพ (เป็นภาพจริงแท้ 100% ห้ามมี Augment เพื่อให้วัด Accuracy ได้เที่ยงตรงที่สุด)
    val_files = all_real_files[:TARGET_VAL]
    train_pool_files = all_real_files[TARGET_VAL:]
    
    # จัดเตรียมโฟลเดอร์ปลายทาง
    train_dst_dir = os.path.join(DST_BASE, "train", class_en)
    val_dst_dir = os.path.join(DST_BASE, "val", class_en)
    os.makedirs(train_dst_dir, exist_ok=True)
    os.makedirs(val_dst_dir, exist_ok=True)
    
    # 1. คัดลอกภาพจริงเข้า Val Set (100 ภาพ)
    for i, fpath in enumerate(val_files, 1):
        dst_name = f"val_real_{i:03d}.jpg"
        shutil.copy2(fpath, os.path.join(val_dst_dir, dst_name))
        
    # 2. จัดเตรียม Train Set (400 ภาพ)
    train_real_copied = 0
    train_aug_created = 0
    
    # 2.1 ใส่ภาพจริงที่มีอยู่ก่อน (สูงสุดไม่เกิน 400 ภาพ)
    real_train_to_use = train_pool_files[:TARGET_TRAIN]
    for i, fpath in enumerate(real_train_to_use, 1):
        dst_name = f"train_real_{i:03d}.jpg"
        shutil.copy2(fpath, os.path.join(train_dst_dir, dst_name))
        train_real_copied += 1
        
    # 2.2 ถ้าภาพจริงใน Train ยังไม่ถึง 400 ให้ทำ Data Augmentation จากชุด Train เท่านั้น (Zero Leakage)
    shortage = TARGET_TRAIN - train_real_copied
    if shortage > 0:
        aug_idx = 1
        while aug_idx <= shortage:
            # สุ่มเลือกภาพต้นแบบจาก train_pool_files
            src_img_path = random.choice(real_train_to_use)
            try:
                with Image.open(src_img_path) as im:
                    im = im.convert("RGB")
                    aug_img = apply_safe_food_augmentation(im)
                    aug_name = f"train_aug_{aug_idx:03d}.jpg"
                    aug_img.save(os.path.join(train_dst_dir, aug_name), "JPEG", quality=95)
                    train_aug_created += 1
                    aug_idx += 1
            except Exception as e:
                print(f"Error augmenting {src_img_path}: {e}")
                
    summary_stats.append({
        "en": class_en,
        "th": class_th,
        "total_real": total_real,
        "train_real": train_real_copied,
        "train_aug": train_aug_created,
        "train_total": train_real_copied + train_aug_created,
        "val_real": len(val_files),
        "grand_total": (train_real_copied + train_aug_created) + len(val_files)
    })
    
    print(f"✅ {class_th:<18} ({class_en}): ภาพเดิม {total_real:3d} -> Train={train_real_copied+train_aug_created:3d} (จริง {train_real_copied:3d} + Aug {train_aug_created:3d}), Val={len(val_files):3d} (จริง 100%), รวม={TARGET_TOTAL} ภาพ")

print("-" * 70)
print(f"🎉 สร้างสำเร็จเรียบร้อยแล้วที่: {DST_BASE}")
