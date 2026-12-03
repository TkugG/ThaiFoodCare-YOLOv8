"""
สคริปต์สร้างแผนภาพ Flowchart บทที่ 3 (การจำแนกภาพถ่ายอาหารไทยด้วย YOLOv8)
จัดเลย์เอาต์และรูปแบบเส้นให้ตรงตามมาตรฐานและตัวอย่างแผนภาพ
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.font_manager as fm

def generate_flowchart(output_path='flowchart_chapter3.png'):
    # ตั้งค่ารูปภาพ (ความละเอียดสูง 300 DPI เหมาะสำหรับเล่มโครงงาน/วิทยานิพนธ์)
    fig, ax = plt.subplots(figsize=(9.5, 11), dpi=300)
    ax.set_xlim(50, 950)
    ax.set_ylim(0, 1100)
    ax.invert_yaxis()  # จุด (0,0) อยู่มุมบนซ้าย เพื่อการจัดตำแหน่งแบบ Flowchart
    ax.axis('off')

    # เลือกฟอนต์ภาษาไทย Tahoma
    font_path = 'C:/Windows/Fonts/tahoma.ttf'
    if not os.path.exists(font_path):
        font_path = 'tahoma'
        
    prop = fm.FontProperties(fname=font_path, size=11)
    prop_small = fm.FontProperties(fname=font_path, size=10)

    # ฟังก์ชันวาดกล่องข้อความ (Node)
    def draw_box(x_center, y_center, width, height, text):
        rect = patches.Rectangle(
            (x_center - width/2, y_center - height/2),
            width, height,
            facecolor='white',
            edgecolor='black',
            linewidth=1.2,
            zorder=3
        )
        ax.add_patch(rect)
        
        lines = text.split('\n')
        if len(lines) == 1:
            ax.text(x_center, y_center, lines[0], fontproperties=prop, ha='center', va='center', zorder=4, color='black')
        else:
            spacing = height * 0.28
            ax.text(x_center, y_center - spacing/2, lines[0], fontproperties=prop, ha='center', va='center', zorder=4, color='black')
            ax.text(x_center, y_center + spacing/2 + 2, lines[1], fontproperties=prop_small if len(lines[1]) > 25 else prop, ha='center', va='center', zorder=4, color='black')

    # ฟังก์ชันวาดลูกศรแบบตรง
    def draw_arrow(x1, y1, x2, y2):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(
                        arrowstyle='-|>', 
                        lw=1.2, 
                        mutation_scale=13,
                        facecolor='black',
                        edgecolor='black'
                    ),
                    zorder=2)

    # ฟังก์ชันวาดเส้นตรงธรรมดา
    def draw_line(x1, y1, x2, y2):
        ax.plot([x1, x2], [y1, y2], color='black', lw=1.2, zorder=2)

    # กำหนดพิกัดแกน X
    X_L = 290    # คอลัมน์ซ้าย (Train workflow)
    X_R = 710    # คอลัมน์ขวา (Test set)
    X_TOP = 500  # กล่องบนสุด (Dataset)
    X_EVAL = 650 # กล่องประเมินผล (Evaluate)

    # กำหนดพิกัดแกน Y
    y_A = 70
    y_B = 210
    y_D = 340
    y_E = 470
    y_F = 590
    y_G = 730
    y_H = 850
    y_I = 970

    y_C = 590    # ระดับเดียวกับ best.pt
    y_J = 850    # ระดับเดียวกับ Upload Image

    # วาดกล่องข้อความ (Nodes) ตามข้อมูลบทที่ 3 (เฉพาะ 10 คลาสที่ใช้)
    draw_box(X_TOP, y_A, 330, 60, 'Dataset (10 คลาส)\nชุดข้อมูลภาพถ่ายอาหารไทย 3,514 ภาพ')
    draw_box(X_L, y_B, 250, 56, 'Train Set (80%)\n2,811 ภาพ')
    draw_box(X_L, y_D, 340, 62, 'Data Augmentation\nขยายภาพและแก้ไขปัญหาความไม่สมดุล')
    draw_box(X_L, y_E, 260, 56, 'Train YOLOv8\n(224x224 พิกเซล)')
    draw_box(X_L, y_F, 240, 50, 'best.pt')
    draw_box(X_L, y_G, 280, 50, 'Python Flask User Interface')
    draw_box(X_L, y_H, 260, 50, 'Upload Image -> Predict')
    draw_box(X_L, y_I, 350, 54, 'แสดงผลการจำแนกอาหารไทยและส่วนผสม')

    draw_box(X_R, y_C, 230, 56, 'Test Set (20%)\n703 ภาพ')
    draw_box(X_EVAL, y_J, 320, 60, 'Evaluate\n(Accuracy, Precision, Recall, F1-Score)')

    # เส้นเชื่อม (Edges)
    # 1. จาก Dataset แยกออกซ้าย-ขวา
    y_fork1 = 135
    draw_line(X_TOP, y_A + 30, X_TOP, y_fork1)
    draw_line(X_L, y_fork1, X_R, y_fork1)
    draw_arrow(X_L, y_fork1, X_L, y_B - 28)
    draw_arrow(X_R, y_fork1, X_R, y_C - 28)

    # 2. คอลัมน์ซ้าย: Train Set -> Data Augmentation -> YOLOv8 -> best.pt
    draw_arrow(X_L, y_B + 28, X_L, y_D - 31)
    draw_arrow(X_L, y_D + 31, X_L, y_E - 28)
    draw_arrow(X_L, y_E + 28, X_L, y_F - 25)

    # 3. จาก best.pt: แยกไป Flask UI และแยกไป Evaluate
    y_fork2 = 655
    x_eval_in_best = X_EVAL - 60  # 590
    draw_arrow(X_L, y_F + 25, X_L, y_G - 25)
    draw_line(X_L, y_fork2, x_eval_in_best, y_fork2)
    draw_arrow(x_eval_in_best, y_fork2, x_eval_in_best, y_J - 30)

    # 4. Flask UI -> Upload -> แสดงผล
    draw_arrow(X_L, y_G + 25, X_L, y_H - 25)
    draw_arrow(X_L, y_H + 25, X_L, y_I - 27)

    # 5. Test set -> Evaluate (เส้นตรงดิ่งลงมา)
    draw_arrow(X_R, y_C + 28, X_R, y_J - 30)

    plt.tight_layout()
    plt.savefig('flowchart_chapter3.png', bbox_inches='tight', facecolor='white', edgecolor='none', dpi=300)
    plt.savefig('flowchart_chapter3.pdf', bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.savefig('flowchart_chapter3.svg', bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.close()
    print("Flowchart successfully generated: PNG, PDF, and SVG")

if __name__ == '__main__':
    generate_flowchart()
