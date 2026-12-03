"""
สคริปต์สร้างแผนภาพ Problem Analysis Diagram (PAD) แบบ Grayscale คุณภาพสูง
- ใช้ฟอนต์ Google Kanit ภาษาไทยโดยเฉพาะ (คมชัด สระไม่ซ้อนทับ)
- ไม่มีสีพื้นหลังของกรอบ (Grayscale สะอาดตา เหมาะกับเล่มวิทยานิพนธ์)
- จัดการ Text และ Line ป้องกันปัญหาเส้นพาดทับตัวหนังสือ 100% (ใช้ Orthogonal Bus Connectors)
- ปรับขนาดฟอนต์ให้อ่านง่าย ชัดเจน และใช้พื้นที่อย่างคุ้มค่า ไม่มี Gap ว่างเกินไป
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.font_manager as fm

def generate_pad():
    # กำหนดขนาด Canvas 1400 x 1060 พิกเซล สัดส่วนมาตรฐาน ความละเอียด 300 DPI
    fig, ax = plt.subplots(figsize=(14, 10.6), dpi=300)
    ax.set_xlim(0, 1400)
    ax.set_ylim(0, 1060)
    ax.invert_yaxis()
    ax.axis('off')

    # โหลดฟอนต์ Google Kanit ภาษาไทยโดยเฉพาะ
    base_dir = os.path.dirname(os.path.abspath(__file__))
    font_dir = os.path.join(base_dir, '..', '04_สไลด์และบทพูดนำเสนอ', 'fonts')
    if not os.path.exists(font_dir):
        font_dir = os.path.join(base_dir, 'fonts')

    f_title = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Bold.ttf'), size=16.5)
    f_sub = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Regular.ttf'), size=11.0)
    f_banner = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Bold.ttf'), size=11.5)
    f_header = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Bold.ttf'), size=11.0)
    f_core_title = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Bold.ttf'), size=11.8)
    f_core = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Bold.ttf'), size=12.2)
    f_body = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Regular.ttf'), size=9.0)
    f_small = fm.FontProperties(fname=os.path.join(font_dir, 'Kanit-Medium.ttf'), size=9.0)

    # ฟังก์ชันวาดกล่อง Grayscale
    def draw_card(x, y, w, h, border_color='#000000', border_width=1.3, fill_color='#ffffff', radius=6):
        box = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=2,rounding_size={radius}",
            facecolor=fill_color,
            edgecolor=border_color,
            linewidth=border_width,
            zorder=3
        )
        ax.add_patch(box)
        return box

    # ฟังก์ชันวาดลูกศร
    def draw_arrow(x1, y1, x2, y2, color='#000000', lw=1.3, linestyle='solid'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(
                        arrowstyle='-|>',
                        lw=lw,
                        mutation_scale=10,
                        color=color,
                        linestyle=linestyle
                    ),
                    zorder=2)

    # 1. ส่วนหัวเรื่อง (Title Header)
    ax.text(700, 26, 'แผนภาพการวิเคราะห์ปัญหา (Problem Analysis Diagram : PAD)',
            fontproperties=f_title, ha='center', va='center', color='#000000')
    ax.text(700, 50, 'โครงการ: ระบบจำแนกภาพถ่ายอาหารไทย 10 ชนิดและแสดงข้อมูลส่วนผสมด้วยแบบจำลอง YOLOv8',
            fontproperties=f_sub, ha='center', va='center', color='#444444')

    # ==========================================
    # ส่วนที่ 1: ผลกระทบ (EFFECTS / CONSEQUENCES)
    # ==========================================
    eff_banner_y = 74
    draw_card(420, eff_banner_y, 560, 26, border_color='#222222', border_width=1.0, fill_color='#f3f4f6', radius=4)
    ax.text(700, eff_banner_y + 13, '▲ ผลกระทบที่เกิดขึ้น (EFFECTS / CONSEQUENCES) ▲',
            fontproperties=f_banner, ha='center', va='center', color='#000000')

    eff_y = 108
    eff_h = 142
    eff_w = 420
    eff_gap = 20
    eff_start_x = 50

    effects_data = [
        (
            '1. เสี่ยงต่อสุขภาพและการแพ้อาหาร',
            '• ไม่ทราบวัตถุดิบและสารก่อภูมิแพ้ในอาหารอย่างชัดเจน\n• เสี่ยงอันตรายต่อผู้มีประวัติแพ้อาหารเฉพาะอย่าง\n• ขาดความมั่นใจในการเลือกรับประทานอาหารไทย'
        ),
        (
            '2. อุปสรรคและความผิดพลาดในการสั่งอาหาร',
            '• สั่งอาหารไม่ตรงกับความต้องการและรสชาติที่ชอบ\n• เกิดความล่าช้าในการสื่อสารระหว่างผู้ซื้อกับร้านอาหาร\n• สื่อสารผิดพลาดเนื่องจากความไม่คุ้นเคยในชื่อเมนู'
        ),
        (
            '3. เสียโอกาสด้านการท่องเที่ยวและวัฒนธรรม',
            '• ลดทอนประสบการณ์การท่องเที่ยวเชิงอาหาร (Gastronomy)\n• เสียโอกาสในการเผยแพร่วัฒนธรรมอาหารไทย (Soft Power)\n• ขาดข้อมูลส่งเสริมเอกลักษณ์สตรีทฟู้ดไทยอย่างถูกต้อง'
        )
    ]

    eff_centers = []
    for i, (title, body) in enumerate(effects_data):
        x = eff_start_x + i * (eff_w + eff_gap)
        eff_centers.append(x + eff_w / 2)
        draw_card(x, eff_y, eff_w, eff_h, border_color='#222222', border_width=1.3)
        ax.text(x + 14, eff_y + 14, title, fontproperties=f_header, color='#000000', va='top')
        ax.plot([x + 12, x + eff_w - 12], [eff_y + 36, eff_y + 36], color='#d1d5db', lw=0.8)
        ax.text(x + 14, eff_y + 44, body, fontproperties=f_body, color='#111111', va='top', linespacing=1.20)

    # ==========================================
    # ส่วนที่ 2: ปัญหาหลัก (CORE PROBLEM)
    # ==========================================
    core_y = 292
    core_h = 136
    core_w = 1000
    core_x = (1400 - core_w) / 2  # 200

    # Orthogonal Bus จาก Core Problem ชี้ขึ้นไปหา 3 กล่อง Effects
    y_bus_effects = 270
    # 1. เส้นแนวตั้งจากยอด Core Problem ขึ้นมาที่ Bus
    ax.plot([700, 700], [core_y, y_bus_effects], color='#333333', lw=1.3, zorder=2)
    # 2. เส้นแนวนอน Bus
    ax.plot([eff_centers[0], eff_centers[2]], [y_bus_effects, y_bus_effects], color='#333333', lw=1.3, zorder=2)
    # 3. หัวลูกศรชี้ขึ้นตรงเข้าหากึ่งกลางด้านล่างของแต่ละกล่อง Effects
    for xc in eff_centers:
        draw_arrow(xc, y_bus_effects, xc, eff_y + eff_h + 3, color='#333333', lw=1.3)

    draw_card(core_x, core_y, core_w, core_h, border_color='#000000', border_width=2.2, radius=8)
    ax.text(700, core_y + 16, '[ ปัญหาหลักของระบบ (CORE PROBLEM) ]',
            fontproperties=f_core_title, ha='center', va='top', color='#000000')
    ax.plot([core_x + 20, core_x + core_w - 20], [core_y + 40, core_y + 40], color='#e5e7eb', lw=1.0)
    ax.text(700, core_y + 50, 'ผู้ใช้งานและชาวต่างชาติไม่สามารถระบุชื่อเมนูอาหารไทย\nและข้อมูลส่วนประกอบจากภาพถ่ายได้อย่างถูกต้องและรวดเร็ว',
            fontproperties=f_core, ha='center', va='top', color='#000000', linespacing=1.24)

    # ==========================================
    # ส่วนที่ 3: สาเหตุของปัญหา (ROOT CAUSES - 4 ด้าน)
    # ==========================================
    causes_banner_y = 460
    draw_card(420, causes_banner_y, 560, 26, border_color='#222222', border_width=1.0, fill_color='#f3f4f6', radius=4)
    ax.text(700, causes_banner_y + 13, '▼ สาเหตุรากเหง้าของปัญหา (ROOT CAUSES - 4 มิติ) ▼',
            fontproperties=f_banner, ha='center', va='center', color='#000000')

    # ลูกศรจาก Causes Banner ชี้ขึ้นตรงเข้าหาฐาน Core Problem
    draw_arrow(700, causes_banner_y, 700, core_y + core_h + 3, color='#000000', lw=1.8)

    causes_y = 520
    causes_h = 250
    causes_w = 310
    causes_gap = 20
    causes_start_x = 50

    causes_data = [
        (
            '1. ด้านลักษณะอาหารไทย',
            '(Food Characteristics)',
            '• อาหารหลายเมนูมีรูปลักษณ์และสีสันใกล้เคียงกัน\n  เช่น ผัดคะน้า vs ผัดยอดมะระ vs ผัดผักรวมมิตร\n• มุมกล้อง แสง และการจัดแต่งจานมีความ\n  หลากหลายสูงตามแต่ละร้านอาหาร\n• อาหารมีส่วนผสมคลุกเคล้าในชามเดียว\n  ทำให้สังเกตด้วยสายตาได้ยาก'
        ),
        (
            '2. ด้านผู้ใช้งานและภาษา',
            '(Users & Language Barrier)',
            '• ชาวต่างชาติขาดความรู้และไม่คุ้นเคยกับ\n  ชื่ออาหารและวัฒนธรรมอาหารไทย\n• อุปสรรคทางภาษา ไม่สามารถอ่านหรือ\n  ออกเสียงชื่ออาหารภาษาไทยได้\n• ไม่สามารถสื่อสารสอบถามพ่อค้าแม่ค้าได้ชัดเจน\n  ทำให้กังวลเรื่องวัตถุดิบและสารก่อภูมิแพ้'
        ),
        (
            '3. ด้านระบบและการค้นหาเดิม',
            '(Search & Tools Limitations)',
            '• การค้นหาข้อมูลทั่วไปต้องพิมพ์ชื่อเมนู\n  ซึ่งไม่สามารถทำได้หากไม่รู้ชื่อตั้งแต่แรก\n• ขาดระบบอัตโนมัติที่ช่วยจำแนกอาหารไทย\n  จากภาพถ่ายแบบทันที (Real-time)\n• ระบบค้นหาทั่วไปให้ข้อมูลกระจัดกระจาย\n  ไม่มีข้อมูลส่วนประกอบอาหารที่สรุปชัดเจน'
        ),
        (
            '4. ด้านโมเดลและคุณภาพข้อมูล',
            '(Model & Data Quality)',
            '• ชุดข้อมูลอาหารไทยบางคลาสมีความไม่สมดุล\n  (Imbalance) ต้องเสริม Data Augmentation\n• หากไม่มีระบบกรองความเชื่อมั่น (Conf)\n  จะเกิด False Positive ในภาพที่ไม่ใช่อาหาร\n• ต้องกำหนดเกณฑ์ Threshold > 75%\n  เพื่อแจ้ง "ไม่พบข้อมูล" ป้องกันการทายมั่ว'
        )
    ]

    # บัสเชื่อมจาก Causes Cards ขึ้นมายัง Causes Banner
    y_bus_causes = 502
    cx_list = []
    for i in range(4):
        cx = causes_start_x + i * (causes_w + causes_gap) + causes_w / 2
        cx_list.append(cx)
        ax.plot([cx, cx], [causes_y, y_bus_causes], color='#333333', lw=1.2, zorder=2)
    ax.plot([cx_list[0], cx_list[3]], [y_bus_causes, y_bus_causes], color='#333333', lw=1.2, zorder=2)
    # เชื่อมจากกึ่งกลางบัสขึ้นไปที่ฐานของ Causes Banner
    ax.plot([700, 700], [y_bus_causes, causes_banner_y + 26], color='#333333', lw=1.2, zorder=2)

    for i, (title_th, title_en, detail) in enumerate(causes_data):
        cx = causes_start_x + i * (causes_w + causes_gap)
        draw_card(cx, causes_y, causes_w, causes_h, border_color='#222222', border_width=1.3)
        ax.text(cx + causes_w / 2, causes_y + 12, title_th, fontproperties=f_header, color='#000000', ha='center', va='top')
        ax.text(cx + causes_w / 2, causes_y + 31, title_en, fontproperties=f_small, color='#555555', ha='center', va='top')
        ax.plot([cx + 12, cx + causes_w - 12], [causes_y + 48, causes_y + 48], color='#888888', lw=0.8)
        ax.text(cx + 12, causes_y + 56, detail, fontproperties=f_body, color='#111111', va='top', linespacing=1.18)

    # ==========================================
    # ส่วนที่ 4: แนวทางแก้ไข (PROPOSED SOLUTION)
    # ==========================================
    sol_y = 802
    sol_h = 230
    sol_w = 1300
    sol_x = 50

    draw_card(sol_x, sol_y, sol_w, sol_h, border_color='#000000', border_width=1.8, radius=8)
    ax.text(700, sol_y + 14, '[ แนวทางแก้ไขปัญหาและผลลัพธ์ของระบบ (PROPOSED SOLUTION & OBJECTIVES) ]',
            fontproperties=f_banner, ha='center', va='top', color='#000000')

    # เส้นประจาก Causes Cards ลงมาหา Solution Box
    draw_arrow(700, causes_y + causes_h + 3, 700, sol_y - 2, color='#222222', lw=1.4, linestyle='dashed')

    sol_w_card = 406
    sol_gap = 21
    sol_start_x = 65

    sol_items = [
        (
            '1. แบบจำลอง AI (YOLOv8 Large)',
            '• เทรนโมเดลจำแนกอาหารไทย 10 คลาสหลัก\n• ใช้ภาพฝึกสอน 3,514 ภาพ (Train 80% / Test 20%)\n• มีกระบวนการ Data Augmentation ปรับความสมดุล\n• ให้ผลลัพธ์ค่าความแม่นยำสูง (High Accuracy)'
        ),
        (
            '2. ระบบเว็บแอปพลิเคชัน (Flask + UI)',
            '• รองรับทั้งการอัปโหลดไฟล์ภาพ และใส่ URL ภาพ\n• รองรับ Quick Link บันทึกลิงก์ภาพที่ใช้บ่อย\n• ออกแบบส่วนต่อประสานตามหลัก Bootstrap 5 สะอาดตา\n• บันทึก System Logs การใช้งานและตรวจจับอัตโนมัติ'
        ),
        (
            '3. ระบบตรวจสอบความเชื่อมั่น (Threshold)',
            '• กำหนด Confidence Threshold ที่ 75%\n• หากค่าความมั่นใจ <= 75% ให้แจ้งเตือน "ไม่พบข้อมูล"\n• ป้องกันการทายมั่วกรณีภาพไม่ชัดหรือไม่ใช่อาหาร\n• แสดงชื่อเมนูทั้งไทย-อังกฤษ และข้อมูลส่วนประกอบ'
        )
    ]

    for i, (stitle, sbody) in enumerate(sol_items):
        sx = sol_start_x + i * (sol_w_card + sol_gap)
        draw_card(sx, sol_y + 42, sol_w_card, 172, border_color='#444444', border_width=1.0)
        ax.text(sx + 14, sol_y + 54, stitle, fontproperties=f_header, color='#000000', va='top')
        ax.plot([sx + 12, sx + sol_w_card - 12], [sol_y + 74, sol_y + 74], color='#d1d5db', lw=0.8)
        ax.text(sx + 14, sol_y + 82, sbody, fontproperties=f_body, color='#111111', va='top', linespacing=1.20)

    # บันทึกไฟล์ทั้ง 3 ชนิด
    plt.tight_layout()
    plt.savefig(os.path.join(base_dir, 'pad_diagram.png'), bbox_inches='tight', facecolor='white', edgecolor='none', dpi=300)
    plt.savefig(os.path.join(base_dir, 'pad_diagram.pdf'), bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.savefig(os.path.join(base_dir, 'pad_diagram.svg'), bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.close()
    print("Kanit Grayscale PAD Diagram successfully generated: PNG (300 DPI), PDF, SVG")


if __name__ == '__main__':
    generate_pad()

