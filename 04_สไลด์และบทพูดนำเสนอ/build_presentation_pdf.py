"""
สคริปต์สร้างสไลด์การนำเสนอหน้าห้องเรียน (ฉบับปรับปรุงสัดส่วน 16:9 Widescreen ไร้ช่องว่างส่วนเกิน):
โครงงาน: ระบบจำแนกภาพถ่ายอาหารไทย 10 ชนิดและสตรีทฟู้ดด้วย YOLOv8 ผ่านเว็บแอปพลิเคชัน Flask
"""

import os
import sys
import base64
import asyncio

# รองรับการพิมพ์ข้อความภาษาไทยใน Windows Console
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from playwright.async_api import async_playwright

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_base64_file(relative_path, mime_type="image/jpeg"):
    full_path = os.path.join(BASE_DIR, relative_path)
    if os.path.exists(full_path):
        with open(full_path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
            return f"data:{mime_type};base64,{b64}"
    return ""

def generate_html():
    # โหลดฟอนต์ Kanit เป็น Base64 เพื่อให้การ Render ใน PDF คมชัด 100%
    font_regular = get_base64_file("fonts/Kanit-Regular.ttf", "font/ttf")
    font_medium = get_base64_file("fonts/Kanit-Medium.ttf", "font/ttf")
    font_bold = get_base64_file("fonts/Kanit-Bold.ttf", "font/ttf")

    # โหลดรูปอาหาร 10 เมนู
    img_kaphrao = get_base64_file("static/presentation_images/kaphrao.jpg", "image/jpeg")
    img_mootod = get_base64_file("static/presentation_images/moo_tod.jpg", "image/jpeg")
    img_kana = get_base64_file("static/presentation_images/phat_kana.jpg", "image/jpeg")
    img_phatpak = get_base64_file("static/presentation_images/phat_pak.jpg", "image/jpeg")
    img_yordmala = get_base64_file("static/presentation_images/yord_mala.jpg", "image/jpeg")
    img_boopad = get_base64_file("static/presentation_images/boo_pongali.jpg", "image/jpeg")
    img_tomyum = get_base64_file("static/presentation_images/tomyum.jpg", "image/jpeg")
    img_tomkha = get_base64_file("static/presentation_images/tomkha.jpg", "image/jpeg")
    img_gaengjued = get_base64_file("static/presentation_images/gaengjued.jpg", "image/jpeg")
    img_yamwoon = get_base64_file("static/presentation_images/yamwoonsen.jpg", "image/jpeg")

    # โหลดรูป Diagram
    img_flowchart = get_base64_file(os.path.join("..", "03_แผนภาพระบบ_Diagrams", "flowchart_chapter3.png"), "image/png") or get_base64_file("flowchart_chapter3.png", "image/png")
    img_pad = get_base64_file(os.path.join("..", "03_แผนภาพระบบ_Diagrams", "pad_diagram.png"), "image/png") or get_base64_file("pad_diagram.png", "image/png")

    html_content = f"""<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>สไลด์นำเสนอโครงงาน - Thai Street Food Classification YOLOv8</title>
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Kanit:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Font Awesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <style>
        @font-face {{
            font-family: 'Kanit';
            src: url('{font_regular}') format('truetype');
            font-weight: 400;
            font-style: normal;
        }}
        @font-face {{
            font-family: 'Kanit';
            src: url('{font_medium}') format('truetype');
            font-weight: 500;
            font-style: normal;
        }}
        @font-face {{
            font-family: 'Kanit';
            src: url('{font_bold}') format('truetype');
            font-weight: 700;
            font-style: normal;
        }}

        :root {{
            /* Eye-Friendly Calming Modern Palette */
            --bg-page: #E2E8F0;
            --slide-bg: #FFFFFF;
            --primary-dark: #0F172A;
            --primary-blue: #1E3A8A;
            --accent-blue: #2563EB;
            --accent-blue-soft: #EFF6FF;
            --accent-teal: #0D9488;
            --accent-teal-soft: #F0FDFA;
            --accent-emerald: #059669;
            --accent-emerald-soft: #ECFDF5;
            --accent-amber: #D97706;
            --accent-amber-soft: #FFFBEB;
            --accent-rose: #E11D48;
            --accent-rose-soft: #FFF1F2;
            --accent-purple: #7C3AED;
            --accent-purple-soft: #FAF5FF;
            
            --text-main: #1E293B;
            --text-muted: #64748B;
            --text-light: #94A3B8;
            --border-color: #E2E8F0;
            --card-subtle: #F8FAFC;
            
            --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.05);
            --shadow-md: 0 4px 6px -1px rgba(15, 23, 42, 0.07), 0 2px 4px -2px rgba(15, 23, 42, 0.05);
            --shadow-lg: 0 10px 15px -3px rgba(15, 23, 42, 0.08), 0 4px 6px -4px rgba(15, 23, 42, 0.04);
            --radius-sm: 5px;
            --radius-md: 8px;
            --radius-lg: 12px;
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            -webkit-print-color-adjust: exact !important;
            print-color-adjust: exact !important;
        }}

        body {{
            font-family: 'Kanit', 'Plus Jakarta Sans', 'Inter', sans-serif;
            background-color: var(--bg-page);
            color: var(--text-main);
            line-height: 1.35;
            -webkit-font-smoothing: antialiased;
        }}

        /* Web Navigation Bar (Screen Only) */
        .top-navbar {{
            position: sticky;
            top: 0;
            left: 0;
            right: 0;
            background: #0F172A;
            color: #FFFFFF;
            padding: 10px 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            z-index: 1000;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }}
        .brand-title {{
            font-size: 15px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .brand-pill {{
            background: linear-gradient(135deg, #2563EB, #0D9488);
            color: white;
            font-size: 10.5px;
            font-weight: 700;
            padding: 3px 9px;
            border-radius: 20px;
            letter-spacing: 0.5px;
        }}
        .nav-actions {{
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .btn-nav {{
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.2);
            color: #FFFFFF;
            padding: 6px 14px;
            font-size: 12.5px;
            font-family: 'Kanit', sans-serif;
            font-weight: 500;
            border-radius: 6px;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 7px;
            transition: all 0.2s;
            text-decoration: none;
        }}
        .btn-nav:hover {{
            background: rgba(255, 255, 255, 0.22);
            transform: translateY(-1px);
        }}
        .btn-primary-nav {{
            background: #2563EB;
            border-color: #3B82F6;
        }}
        .btn-primary-nav:hover {{
            background: #1D4ED8;
        }}

        /* Slide Deck Container */
        .deck-wrapper {{
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 20px 0;
            gap: 20px;
        }}

        /* EXACT Standard 16:9 Widescreen (297mm x 167.06mm) - Perfect Space Utilization */
        .slide {{
            width: 297mm;
            height: 167.06mm;
            max-height: 167.06mm;
            background: var(--slide-bg);
            padding: 7mm 11mm 5mm 11mm;
            position: relative;
            box-sizing: border-box;
            box-shadow: var(--shadow-lg);
            border-radius: 6px;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}

        /* Slide Header */
        .slide-header {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            border-bottom: 2px solid var(--border-color);
            padding-bottom: 4px;
            margin-bottom: 6px;
        }}
        .header-meta {{
            display: flex;
            flex-direction: column;
            gap: 1px;
        }}
        .category-tag {{
            font-size: 9.5px;
            font-weight: 700;
            color: var(--accent-blue);
            text-transform: uppercase;
            letter-spacing: 0.8px;
            display: inline-flex;
            align-items: center;
            gap: 5px;
        }}
        .main-title {{
            font-size: 18px;
            font-weight: 700;
            color: var(--primary-dark);
            line-height: 1.2;
        }}
        .sub-title {{
            font-size: 10.5px;
            color: var(--text-muted);
            font-weight: 400;
        }}
        .slide-badge-num {{
            font-size: 11px;
            font-weight: 700;
            background: var(--accent-blue-soft);
            color: var(--accent-blue);
            padding: 3px 12px;
            border-radius: 20px;
            border: 1px solid #BFDBFE;
            white-space: nowrap;
        }}

        /* Slide Body Content - Perfectly Distributed Spacing */
        .slide-content {{
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 6px;
            overflow: hidden;
        }}

        /* Slide Footer */
        .slide-footer {{
            border-top: 1px solid var(--border-color);
            padding-top: 4px;
            margin-top: 4px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 9px;
            color: var(--text-muted);
        }}
        .footer-tag {{
            font-weight: 600;
            color: var(--primary-blue);
        }}

        /* Layout Grids */
        .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
        .grid-3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; }}
        .grid-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
        .grid-5 {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; }}
        .col-left-wide {{ display: grid; grid-template-columns: 1.3fr 0.7fr; gap: 8px; }}
        .col-right-wide {{ display: grid; grid-template-columns: 0.7fr 1.3fr; gap: 8px; }}
        .col-split-45-55 {{ display: grid; grid-template-columns: 45% 55%; gap: 8px; }}
        .col-split-55-45 {{ display: grid; grid-template-columns: 55% 45%; gap: 8px; }}

        /* Reusable Card Styles */
        .card {{
            background: #FFFFFF;
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 7px 10px;
            display: flex;
            flex-direction: column;
            gap: 3px;
            box-shadow: var(--shadow-sm);
        }}
        .card-soft-blue {{
            background: var(--accent-blue-soft);
            border-color: #BFDBFE;
            border-left: 3.5px solid var(--accent-blue);
        }}
        .card-soft-teal {{
            background: var(--accent-teal-soft);
            border-color: #99F6E4;
            border-left: 3.5px solid var(--accent-teal);
        }}
        .card-soft-emerald {{
            background: var(--accent-emerald-soft);
            border-color: #A7F3D0;
            border-left: 3.5px solid var(--accent-emerald);
        }}
        .card-soft-amber {{
            background: var(--accent-amber-soft);
            border-color: #FDE68A;
            border-left: 3.5px solid var(--accent-amber);
        }}
        .card-soft-rose {{
            background: var(--accent-rose-soft);
            border-color: #FECDD3;
            border-left: 3.5px solid var(--accent-rose);
        }}
        .card-soft-purple {{
            background: var(--accent-purple-soft);
            border-color: #DDD6FE;
            border-left: 3.5px solid var(--accent-purple);
        }}
        .card-neutral {{
            background: var(--card-subtle);
            border-color: var(--border-color);
            border-left: 3.5px solid var(--text-muted);
        }}

        .card-heading {{
            font-size: 11.5px;
            font-weight: 700;
            color: var(--primary-dark);
            display: flex;
            align-items: center;
            gap: 6px;
        }}
        .card-desc {{
            font-size: 9.8px;
            color: var(--text-main);
            line-height: 1.35;
        }}

        /* Stat Badges & Metrics */
        .stat-box {{
            background: #FFFFFF;
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 5px 8px;
            text-align: center;
            box-shadow: var(--shadow-sm);
        }}
        .stat-value {{
            font-family: 'Plus Jakarta Sans', 'Kanit', sans-serif;
            font-size: 17px;
            font-weight: 800;
            color: var(--accent-blue);
            line-height: 1.1;
        }}
        .stat-title {{
            font-size: 9px;
            color: var(--text-muted);
            font-weight: 500;
            margin-top: 1px;
        }}

        /* Flow Step Pills */
        .pipeline-flow {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 4px;
            margin: 1px 0;
        }}
        .pipe-node {{
            flex: 1;
            background: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: var(--radius-sm);
            padding: 5px 6px;
            text-align: center;
            box-shadow: var(--shadow-sm);
        }}
        .pipe-node.highlight {{
            border-color: var(--accent-blue);
            background: var(--accent-blue-soft);
        }}
        .pipe-node.highlight-teal {{
            border-color: var(--accent-teal);
            background: var(--accent-teal-soft);
        }}
        .pipe-icon {{
            font-size: 12px;
            color: var(--accent-blue);
            margin-bottom: 2px;
        }}
        .pipe-title {{
            font-size: 9.5px;
            font-weight: 700;
            color: var(--primary-dark);
        }}
        .pipe-desc {{
            font-size: 8px;
            color: var(--text-muted);
        }}
        .pipe-arrow {{
            font-size: 10px;
            color: #94A3B8;
        }}

        /* Food Card Item Grid */
        .food-item-card {{
            background: #FFFFFF;
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 4px 6px;
            display: flex;
            align-items: center;
            gap: 6px;
            box-shadow: var(--shadow-sm);
        }}
        .food-thumb {{
            width: 36px;
            height: 36px;
            border-radius: 4px;
            object-fit: cover;
            flex-shrink: 0;
            background: #E2E8F0;
        }}
        .food-info {{
            overflow: hidden;
            display: flex;
            flex-direction: column;
            gap: 1px;
        }}
        .food-name-th {{
            font-size: 9.5px;
            font-weight: 700;
            color: var(--primary-dark);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}
        .food-name-en {{
            font-size: 7.8px;
            color: var(--text-muted);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}
        .food-badge {{
            display: inline-block;
            font-size: 7.5px;
            font-weight: 600;
            color: var(--accent-emerald);
            background: var(--accent-emerald-soft);
            padding: 1px 4px;
            border-radius: 3px;
            width: fit-content;
        }}

        /* Speaker Note Box (Yellow Highlight for Easy Speech Presentation) */
        .speaker-box {{
            background: #FEFCE8;
            border: 1px solid #FEF08A;
            border-left: 3.5px solid #CA8A04;
            border-radius: var(--radius-sm);
            padding: 4px 9px;
            font-size: 9px;
            color: #854D0E;
            line-height: 1.35;
        }}
        .speaker-box strong {{
            color: #713F12;
            display: inline-flex;
            align-items: center;
            gap: 4px;
        }}

        /* Feature Pill Badges */
        .badge {{
            display: inline-flex;
            align-items: center;
            gap: 3px;
            padding: 1px 6px;
            font-size: 8.5px;
            font-weight: 600;
            border-radius: 3px;
        }}
        .badge-blue {{ background: #DBEAFE; color: #1E40AF; }}
        .badge-teal {{ background: #CCFBF1; color: #0F766E; }}
        .badge-emerald {{ background: #D1FAE5; color: #065F46; }}
        .badge-amber {{ background: #FEF3C7; color: #92400E; }}
        .badge-rose {{ background: #FFE4E6; color: #9F1239; }}
        .badge-purple {{ background: #EDE9FE; color: #6D28D9; }}

        /* Clean Table Style */
        .data-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 9px;
        }}
        .data-table th {{
            background: #F1F5F9;
            color: var(--primary-dark);
            text-align: left;
            padding: 3.5px 6px;
            border: 1px solid var(--border-color);
            font-weight: 700;
        }}
        .data-table td {{
            padding: 3px 6px;
            border: 1px solid var(--border-color);
            color: var(--text-main);
        }}
        .data-table tr:nth-child(even) {{
            background: #F8FAFC;
        }}

        /* Diagram Showcase Box */
        .diagram-preview-card {{
            background: #FFFFFF;
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 5px 8px;
            display: flex;
            flex-direction: column;
            gap: 3px;
            box-shadow: var(--shadow-sm);
            flex: 1;
        }}
        .diagram-img-frame {{
            flex: 1;
            height: 105px;
            max-height: 115px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: #FAFAFA;
            border: 1px solid #E2E8F0;
            border-radius: 3px;
            overflow: hidden;
            padding: 2px;
        }}
        .diagram-img-frame img {{
            max-width: 100%;
            max-height: 100%;
            height: 100%;
            object-fit: contain;
        }}
        .diagram-caption {{
            font-size: 8px;
            color: var(--text-muted);
            text-align: center;
            font-weight: 500;
        }}

        /* Print Settings for Flawless PDF Export */
        @media print {{
            body {{
                background: none !important;
                padding: 0 !important;
                margin: 0 !important;
            }}
            .top-navbar {{
                display: none !important;
            }}
            .deck-wrapper {{
                padding: 0 !important;
                gap: 0 !important;
                display: block !important;
            }}
            @page {{
                size: 297mm 167.06mm;
                margin: 0mm;
            }}
            .slide {{
                width: 297mm !important;
                height: 167.06mm !important;
                max-height: 167.06mm !important;
                box-shadow: none !important;
                border-radius: 0 !important;
                page-break-after: always !important;
                page-break-inside: avoid !important;
                break-after: page !important;
                margin: 0 !important;
                padding: 7mm 11mm 5mm 11mm !important;
            }}
            .slide:last-child {{
                page-break-after: avoid !important;
                break-after: avoid !important;
            }}
        }}
    </style>
</head>
<body>

    <!-- Web Navigation Bar -->
    <div class="top-navbar">
        <div class="brand-title">
            <span class="brand-pill"><i class="fa-solid fa-graduation-cap"></i> SENIOR PROJECT 2026</span>
            <span>ระบบจำแนกภาพถ่ายอาหารไทย 10 ชนิดด้วย YOLOv8 ผ่านเว็บแอปพลิเคชัน Flask</span>
        </div>
        <div class="nav-actions">
            <button class="btn-nav" onclick="window.print()">
                <i class="fa-solid fa-print"></i> พิมพ์ / บันทึก PDF (Browser Print)
            </button>
            <a href="สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8_Updated.pdf" class="btn-nav btn-primary-nav" download>
                <i class="fa-solid fa-file-pdf"></i> ดาวน์โหลดไฟล์ PDF สไลด์
            </a>
        </div>
    </div>

    <!-- Presentation Slide Deck -->
    <div class="deck-wrapper">

        <!-- ========================================== -->
        <!-- SLIDE 1: หน้าปกและที่มาของปัญหา -->
        <!-- ========================================== -->
        <section class="slide" id="slide-1">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-sparkles"></i> SENIOR PROJECT PRESENTATION • OVERVIEW</span>
                    <h1 class="main-title">ระบบจำแนกภาพถ่ายอาหารไทย 10 ชนิดและสตรีทฟู้ดด้วย YOLOv8</h1>
                    <p class="sub-title">ผ่านเว็บแอปพลิเคชัน Flask พร้อมกลไกความปลอดภัยและระบบเตือนสารก่อภูมิแพ้</p>
                </div>
                <div class="slide-badge-num">สไลด์ 01 / 10</div>
            </div>

            <div class="slide-content">
                <!-- 3 Pillars Row -->
                <div class="grid-3">
                    <div class="card card-soft-rose">
                        <div class="card-heading">
                            <i class="fa-solid fa-triangle-exclamation text-rose"></i>
                            1. ปัญหาเดิมที่พบ (Problem)
                        </div>
                        <div class="card-desc">
                            • <strong>รูปลักษณ์อาหารคล้ายกัน:</strong> ต้มยำ/ต้มข่า/แกงจืด หรือผัดกะเพรา/หมูทอด มีลักษณะและสีสันคล้ายกันมาก<br>
                            • <strong>เสี่ยงแพ้วัตถุดิบ:</strong> นักท่องเที่ยว/ผู้บริโภคไม่ทราบวัตถุดิบ (กุ้ง, ถั่ว, นม, กลูเตน)<br>
                            • <strong>ค้นหาด้วยข้อความไม่ได้:</strong> ไม่สามารถ Search ได้ถ้าไม่รู้ชื่อภาษาไทย
                        </div>
                    </div>

                    <div class="card card-soft-blue">
                        <div class="card-heading">
                            <i class="fa-solid fa-brain-circuit text-blue"></i>
                            2. โซลูชัน AI + Web (Solution)
                        </div>
                        <div class="card-desc">
                            • <strong>YOLOv8 Large:</strong> โมเดลรู้จำภาพอาหารไทย Deep Learning ความแม่นยำสูง<br>
                            • <strong>Confidence Guard 75%:</strong> กลไกคัดกรอง ปฏิเสธภาพที่ไม่ใช่อาหารทันที<br>
                            • <strong>Flask Web Platform:</strong> รองรับการอัปโหลดไฟล์ภาพ และ Custom URL แบบเรียลไทม์
                        </div>
                    </div>

                    <div class="card card-soft-emerald">
                        <div class="card-heading">
                            <i class="fa-solid fa-bullseye text-emerald"></i>
                            3. เป้าหมายและผลลัพธ์ (Goal)
                        </div>
                        <div class="card-desc">
                            • จำแนกอาหารไทย 10 เมนูยอดนิยม พร้อมแสดงผล Top-3 และเปอร์เซ็นต์ความเชื่อมั่น<br>
                            • แสดงรายการวัตถุดิบและเตือนสารก่อภูมิแพ้ 5 กลุ่มอัตโนมัติ<br>
                            • ตอบสนองรวดเร็ว (Inference Latency &lt; 50 ms) ปลอดภัย และเก็บบันทึก Log โปร่งใส
                        </div>
                    </div>
                </div>

                <!-- Scope Summary Bar -->
                <div class="grid-4">
                    <div class="stat-box">
                        <div class="stat-value">10 คลาส</div>
                        <div class="stat-title">เมนูสตรีทฟู้ดยอดนิยม</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value">3,514 ภาพ</div>
                        <div class="stat-title">TH-FOOD-50 Dataset</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value">75% Threshold</div>
                        <div class="stat-title">Safety Decision Guard</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value">&lt; 50 ms</div>
                        <div class="stat-title">Real-Time Inference</div>
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "กราบเรียนอาจารย์และสวัสดีเพื่อนๆ ทุกคนครับ โครงงานนี้เกิดจากปัญหาที่นักท่องเที่ยวและผู้บริโภคไม่ทราบชื่ออาหารไทยและเสี่ยงต่อการแพ้อาหาร กลุ่มเราจึงพัฒนาโมเดล YOLOv8 บนเว็บ Flask ที่จำแนกอาหารไทย 10 เมนูได้แบบเรียลไทม์ พร้อมระบบคัดกรองความปลอดภัยที่ 75% ครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>ภาควิชาวิทยาการคอมพิวเตอร์และเทคโนโลยีสารสนเทศ</span>
                <span>หน้า 1</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 2: สถาปัตยกรรมระบบโดยรวม (End-to-End Pipeline) -->
        <!-- ========================================== -->
        <section class="slide" id="slide-2">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-diagram-project"></i> SYSTEM ARCHITECTURE • 2 PILLARS</span>
                    <h1 class="main-title">สถาปัตยกรรมระบบโดยรวม (End-to-End System Pipeline)</h1>
                    <p class="sub-title">การบูรณาการระหว่าง AI Training Pipeline แบบออฟไลน์ และ Web Serving Pipeline แบบออนไลน์</p>
                </div>
                <div class="slide-badge-num">สไลด์ 02 / 10</div>
            </div>

            <div class="slide-content">
                <!-- Pillar 1: AI Model Training -->
                <div class="card card-soft-blue">
                    <div class="card-heading">
                        <i class="fa-solid fa-gears text-blue"></i> เสาหลักที่ 1: AI Training Pipeline (การเตรียมข้อมูลและฝึกฝนโมเดล Deep Learning)
                    </div>
                    <div class="pipeline-flow">
                        <div class="pipe-node highlight">
                            <div class="pipe-icon"><i class="fa-solid fa-database"></i></div>
                            <div class="pipe-title">1. Dataset 3,514 ภาพ</div>
                            <div class="pipe-desc">TH-FOOD-50 (10 คลาส)</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node">
                            <div class="pipe-icon"><i class="fa-solid fa-shuffle"></i></div>
                            <div class="pipe-title">2. Data Augmentation</div>
                            <div class="pipe-desc">แก้ปัญหา Class Imbalance</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node">
                            <div class="pipe-icon"><i class="fa-solid fa-microchip"></i></div>
                            <div class="pipe-title">3. Train YOLOv8 Large</div>
                            <div class="pipe-desc">Kaggle 2x GPU (224x224 px)</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node highlight">
                            <div class="pipe-icon"><i class="fa-solid fa-file-code"></i></div>
                            <div class="pipe-title">4. Best Weight (.pt)</div>
                            <div class="pipe-desc">phukhao_thai_food.pt</div>
                        </div>
                    </div>
                </div>

                <!-- Pillar 2: Web Serving & Inference -->
                <div class="card card-soft-teal">
                    <div class="card-heading">
                        <i class="fa-solid fa-globe text-teal"></i> เสาหลักที่ 2: Web Serving Pipeline (การรับข้อมูล ประมวลผล และแสดงผลบนเว็บ)
                    </div>
                    <div class="pipeline-flow">
                        <div class="pipe-node highlight-teal">
                            <div class="pipe-icon"><i class="fa-solid fa-cloud-arrow-up"></i></div>
                            <div class="pipe-title">1. Dual Input UI</div>
                            <div class="pipe-desc">Upload ไฟล์ / Custom URL</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node">
                            <div class="pipe-icon"><i class="fa-solid fa-shield-halved"></i></div>
                            <div class="pipe-title">2. UUID Sanitization</div>
                            <div class="pipe-desc">secure_filename + UUID</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node">
                            <div class="pipe-icon"><i class="fa-solid fa-bolt"></i></div>
                            <div class="pipe-title">3. YOLOv8 Inference</div>
                            <div class="pipe-desc">ประมวลผล &lt; 50 ms</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node highlight-teal">
                            <div class="pipe-icon"><i class="fa-solid fa-shield-virus"></i></div>
                            <div class="pipe-title">4. 75% Safety Guard</div>
                            <div class="pipe-desc">Reject ถ้า Max Conf &le; 75%</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node">
                            <div class="pipe-icon"><i class="fa-solid fa-square-poll-vertical"></i></div>
                            <div class="pipe-title">5. Visual Response</div>
                            <div class="pipe-desc">Top-3 + สารก่อภูมิแพ้</div>
                        </div>
                    </div>
                </div>

                <!-- Key Takeaway -->
                <div class="grid-2">
                    <div class="card card-neutral">
                        <div class="card-heading"><i class="fa-solid fa-bolt-lightning text-amber"></i> จุดเด่นด้านประสิทธิภาพ</div>
                        <div class="card-desc">สถาปัตยกรรมทำงานเป็นอิสระ โดยใช้โมเดลน้ำหนักเบาและขนาดภาพ 224x224 พิกเซล ทำให้เว็บโหลดผลลัพธ์ได้อย่างรวดเร็ว ไม่กระตุก ตอบสนองทันที</div>
                    </div>
                    <div class="card card-neutral">
                        <div class="card-heading"><i class="fa-solid fa-lock text-blue"></i> จุดเด่นด้านความปลอดภัย</div>
                        <div class="card-desc">ตัดความเสี่ยงเรื่องชื่อไฟล์ซ้ำด้วย UUID และป้องกันการแจ้งข้อมูลเท็จด้วยเกณฑ์ 75% Confidence Threshold เพื่อความปลอดภัยสูงสุดของผู้บริโภค</div>
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "ระบบของเราแบ่งเป็น 2 เสาหลักครับ เสาแรกคือ AI Pipeline ที่เราเทรน YOLOv8 บน Kaggle Multi-GPU จนได้ Best Weight และเสาที่สองคือ Web Pipeline บน Flask ที่รับภาพผ่าน 2 ช่องทาง แล้วส่งเข้าโมเดลเพื่อตรวจสอบเงื่อนไข 75% ก่อนดึงฐานข้อมูลสารก่อภูมิแพ้มาแสดงผลครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>สถาปัตยกรรมระบบโดยรวม (Pipeline)</span>
                <span>หน้า 2</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 3: ชุดข้อมูลและ 10 เมนูอาหารไทย -->
        <!-- ========================================== -->
        <section class="slide" id="slide-3">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-utensils"></i> DATASET & CLASSES • 10 STREET FOOD DISHES</span>
                    <h1 class="main-title">ชุดข้อมูลภาพถ่ายและ 10 เมนูอาหารไทยยอดนิยม</h1>
                    <p class="sub-title">การคัดกรองชุดข้อมูลจาก TH-FOOD-50 รวม 3,514 ภาพ และการแบ่งชุดข้อมูลเพื่อการฝึกฝน</p>
                </div>
                <div class="slide-badge-num">สไลด์ 03 / 10</div>
            </div>

            <div class="slide-content">
                <!-- Top: Dataset Split Summary -->
                <div class="grid-4">
                    <div class="card card-soft-blue">
                        <div class="card-heading"><i class="fa-solid fa-database"></i> ชุดข้อมูลหลัก</div>
                        <div class="card-desc"><strong>TH-FOOD-50 Dataset</strong><br>คัดเฉพาะ 10 คลาสสตรีทฟู้ด</div>
                    </div>
                    <div class="card card-soft-teal">
                        <div class="card-heading"><i class="fa-solid fa-images"></i> ภาพทั้งหมด</div>
                        <div class="card-desc"><strong class="stat-value" style="font-size: 15px;">3,514</strong> ภาพ<br>เฉลี่ย ~350 ภาพ/คลาส</div>
                    </div>
                    <div class="card card-soft-emerald">
                        <div class="card-heading"><i class="fa-solid fa-dumbbell"></i> Train Set (80%)</div>
                        <div class="card-desc"><strong class="stat-value" style="font-size: 15px; color: var(--accent-emerald);">2,811</strong> ภาพ<br>ผ่าน Data Augmentation</div>
                    </div>
                    <div class="card card-soft-amber">
                        <div class="card-heading"><i class="fa-solid fa-vial-circle-check"></i> Test Set (20%)</div>
                        <div class="card-desc"><strong class="stat-value" style="font-size: 15px; color: var(--accent-amber);">703</strong> ภาพ<br>ประเมินผลประสิทธิภาพ</div>
                    </div>
                </div>

                <!-- 10 Food Dishes Showcase Grid -->
                <div class="grid-5">
                    <!-- 1. กะเพรา -->
                    <div class="food-item-card">
                        <img src="{img_kaphrao}" alt="ผัดกะเพรา" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">1. ผัดกะเพรา</span>
                            <span class="food-name-en">Phat Kaphrao</span>
                            <span class="food-badge">จานด่วน</span>
                        </div>
                    </div>
                    <!-- 2. หมูทอดกระเทียม -->
                    <div class="food-item-card">
                        <img src="{img_mootod}" alt="ข้าวหมูทอดกระเทียม" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">2. หมูทอดกระเทียม</span>
                            <span class="food-name-en">Khao Moo Tod</span>
                            <span class="food-badge">จานด่วน</span>
                        </div>
                    </div>
                    <!-- 3. ผัดคะน้า -->
                    <div class="food-item-card">
                        <img src="{img_kana}" alt="ผัดคะน้า" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">3. ผัดคะน้า</span>
                            <span class="food-name-en">Fried Kale</span>
                            <span class="food-badge">ผัดผัก</span>
                        </div>
                    </div>
                    <!-- 4. ผัดผักรวมมิตร -->
                    <div class="food-item-card">
                        <img src="{img_phatpak}" alt="ผัดผักรวมมิตร" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">4. ผัดผักรวมมิตร</span>
                            <span class="food-name-en">Pad Pak Ruam</span>
                            <span class="food-badge">ผัดผัก</span>
                        </div>
                    </div>
                    <!-- 5. ผัดยอดมะระ -->
                    <div class="food-item-card">
                        <img src="{img_yordmala}" alt="ผัดยอดมะระ" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">5. ผัดยอดมะระ</span>
                            <span class="food-name-en">Pad Yord Mala</span>
                            <span class="food-badge">ผัดผัก</span>
                        </div>
                    </div>
                    <!-- 6. ปูผัดผงกะหรี่ -->
                    <div class="food-item-card">
                        <img src="{img_boopad}" alt="ปูผัดผงกะหรี่" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">6. ปูผัดผงกะหรี่</span>
                            <span class="food-name-en">Boo Pad Pongali</span>
                            <span class="food-badge">ซีฟู้ด</span>
                        </div>
                    </div>
                    <!-- 7. ต้มยำกุ้ง -->
                    <div class="food-item-card">
                        <img src="{img_tomyum}" alt="ต้มยำกุ้ง" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">7. ต้มยำกุ้ง</span>
                            <span class="food-name-en">Tom Yum Goong</span>
                            <span class="food-badge">ต้ม/ซุป</span>
                        </div>
                    </div>
                    <!-- 8. ต้มข่าไก่ -->
                    <div class="food-item-card">
                        <img src="{img_tomkha}" alt="ต้มข่าไก่" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">8. ต้มข่าไก่</span>
                            <span class="food-name-en">Tom Kha Gai</span>
                            <span class="food-badge">ต้ม/ซุป</span>
                        </div>
                    </div>
                    <!-- 9. แกงจืดเต้าหู้หมูสับ -->
                    <div class="food-item-card">
                        <img src="{img_gaengjued}" alt="แกงจืดเต้าหู้หมูสับ" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">9. แกงจืดเต้าหู้</span>
                            <span class="food-name-en">Gaeng Jued</span>
                            <span class="food-badge">ต้ม/ซุป</span>
                        </div>
                    </div>
                    <!-- 10. ยำวุ้นเส้น -->
                    <div class="food-item-card">
                        <img src="{img_yamwoon}" alt="ยำวุ้นเส้น" class="food-thumb">
                        <div class="food-info">
                            <span class="food-name-th">10. ยำวุ้นเส้น</span>
                            <span class="food-name-en">Yam Woon Sen</span>
                            <span class="food-badge">ยำ/แซ่บ</span>
                        </div>
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "เราเลือก 10 เมนูสตรีทฟู้ดที่เป็นตัวแทนของอาหารไทยทุกประเภทครับ ทั้งประเภทผัด ทอด ต้ม และยำ จากชุดข้อมูล TH-FOOD-50 รวม 3,514 ภาพ โดยแบ่งสัดส่วน Train 80% (2,811 ภาพ) และ Test 20% (703 ภาพ) พร้อมทำ Data Augmentation ขยายภาพและปรับสมดุลครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>ชุดข้อมูลภาพถ่ายและ 10 คลาสอาหารไทย</span>
                <span>หน้า 3</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 4: เจาะลึกโมเดล AI (YOLOv8 Large) -->
        <!-- ========================================== -->
        <section class="slide" id="slide-4">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-microchip"></i> DEEP LEARNING MODEL • YOLOV8 ARCHITECTURE</span>
                    <h1 class="main-title">สถาปัตยกรรมโมเดล AI (YOLOv8 Large Architecture)</h1>
                    <p class="sub-title">การออกแบบโครงข่ายประสาทเทียม การสกัดคุณลักษณะ (Feature Extraction) และสภาพแวดล้อมการเทรน</p>
                </div>
                <div class="slide-badge-num">สไลด์ 04 / 10</div>
            </div>

            <div class="slide-content">
                <!-- 3 Key Architecture Modules -->
                <div class="grid-3">
                    <div class="card card-soft-blue">
                        <div class="card-heading">
                            <i class="fa-solid fa-cubes-stacked text-blue"></i>
                            1. Backbone (C2f Module)
                        </div>
                        <div class="card-desc">
                            • ใช้โมดูล <strong>C2f (Cross-Stage Partial with Faster Conv)</strong><br>
                            • เพิ่มประสิทธิภาพในการสกัดฟีเจอร์ระดับลึกของอาหาร เช่น เนื้อสัมผัสผัก สีของน้ำซุป และรอยเกรียม<br>
                            • มี Gradient Flow ที่ดีเยี่ยม ทำให้โมเดลเรียนรู้ได้รวดเร็ว
                        </div>
                    </div>

                    <div class="card card-soft-teal">
                        <div class="card-heading">
                            <i class="fa-solid fa-network-wired text-teal"></i>
                            2. Neck (PAN-FPN Network)
                        </div>
                        <div class="card-desc">
                            • ใช้ <strong>Path Aggregation Network (PANet)</strong> ผสาน Feature Pyramid<br>
                            • รวมข้อมูลภาพหลายมิติ (Multi-Scale Features)<br>
                            • ช่วยให้โมเดลจำแนกได้ทั้งวัตถุดิบชิ้นเล็ก (พริก, กระเทียม) และภาพรวมทั้งจาน
                        </div>
                    </div>

                    <div class="card card-soft-purple">
                        <div class="card-heading">
                            <i class="fa-solid fa-brain text-purple"></i>
                            3. Decoupled Head
                        </div>
                        <div class="card-desc">
                            • แยกกระบวนการ <strong>Classification Head</strong> ออกจาก Regression อย่างสมบูรณ์<br>
                            • ส่งผลให้การคำนวณค่าความน่าจะเป็น (Class Probabilities) มีความแม่นยำสูงขึ้นกว่าโมเดลรุ่นก่อน<br>
                            • Output ให้ค่า Confidence Score รายคลาส
                        </div>
                    </div>
                </div>

                <!-- Training Setup Specs Table & Resolution Note -->
                <div class="col-split-55-45">
                    <div class="card card-neutral">
                        <div class="card-heading"><i class="fa-solid fa-sliders"></i> Training Parameters & Hardware Setup</div>
                        <table class="data-table">
                            <tr>
                                <th>พารามิเตอร์</th>
                                <th>ค่าที่กำหนด</th>
                                <th>คำอธิบายทางเทคนิค</th>
                            </tr>
                            <tr>
                                <td><strong>Hardware</strong></td>
                                <td>Kaggle Multi-GPU (0, 1)</td>
                                <td>ใช้ GPU 2 ตัวในการกระจายโหลดการคำนวณแบบขนาน</td>
                            </tr>
                            <tr>
                                <td><strong>Resolution</strong></td>
                                <td>224 x 224 พิกเซล</td>
                                <td>ขนาดที่เหมาะสมที่สุด สมดุลระหว่างความแม่นยำและความเร็ว</td>
                            </tr>
                            <tr>
                                <td><strong>Base Weights</strong></td>
                                <td>YOLOv8 Large (Pre-trained)</td>
                                <td>ประยุกต์ใช้ Transfer Learning เพื่อผลลัพธ์ที่ดีที่สุด</td>
                            </tr>
                            <tr>
                                <td><strong>Export File</strong></td>
                                <td><code>phukhao_thai_food.pt</code></td>
                                <td>ไฟล์น้ำหนักที่ดีที่สุดพร้อมรันบน Flask Server (72.6 MB)</td>
                            </tr>
                        </table>
                    </div>

                    <div class="card card-soft-amber">
                        <div class="card-heading"><i class="fa-solid fa-lightbulb text-amber"></i> ทำไมต้องเลือกขนาด 224x224 พิกเซล?</div>
                        <div class="card-desc">
                            1. <strong>Inference Speed:</strong> ประมวลผลได้เร็วเป็นพิเศษ ต่ำกว่า 50 มิลลิวินาที ทำให้ผู้ใช้บนเว็บไม่ต้องรอนาน<br>
                            2. <strong>Low Resource Usage:</strong> ประหยัดหน่วยความจำบน Server รองรับการเรียกใช้งานพร้อมกันหลายคน<br>
                            3. <strong>High Accuracy:</strong> ขนาด 224x224 เพียงพอต่อการจับคู่ฟีเจอร์อาหารไทยทั้ง 10 คลาสได้อย่างแม่นยำ
                        </div>
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "เราเลือกสถาปัตยกรรม YOLOv8 Large เพราะมีโมดูล C2f และ Decoupled Head ที่สามารถสกัดฟีเจอร์อาหารที่ซับซ้อนได้แม่นยำครับ โดยเทรนบน Kaggle Multi-GPU ที่ขนาดภาพ 224x224 พิกเซล เพื่อให้ทำ Inference บน Web Server ได้เร็วระดับมิลลิวินาทีครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>สถาปัตยกรรม YOLOv8 Large และพารามิเตอร์การเทรน</span>
                <span>หน้า 4</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 5: นวัตกรรมความปลอดภัย Threshold 75% -->
        <!-- ========================================== -->
        <section class="slide" id="slide-5">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-shield-check"></i> KEY INNOVATION • SAFETY GUARD & THRESHOLD</span>
                    <h1 class="main-title">กลไกตัดสินใจความปลอดภัย (75% Confidence Threshold)</h1>
                    <p class="sub-title">การป้องกันปัญหาโมเดลคาดเดาผิดพลาด (Hallucination) และการคัดกรองภาพที่ไม่ใช่อาหาร</p>
                </div>
                <div class="slide-badge-num">สไลด์ 05 / 10</div>
            </div>

            <div class="slide-content">
                <!-- The Core Problem Alert -->
                <div class="card card-soft-rose">
                    <div class="card-heading">
                        <i class="fa-solid fa-circle-exclamation text-rose"></i>
                        ปัญหาสำคัญของระบบ Deep Learning: Model Hallucination & False Positive
                    </div>
                    <div class="card-desc">
                        ในระบบ AI ทั่วไป หากผู้ใช้อัปโหลดภาพที่ไม่ใช่อาหาร (เช่น ภาพคน สัตว์ วิว หรือวัตถุอื่นๆ) โมเดล Deep Learning มักจะพยายามคาดเดาว่าเป็นอาหารสักเมนูหนึ่ง ซึ่งก่อให้เกิดความผิดพลาดอย่างร้ายแรง หากนำข้อมูลวัตถุดิบและสารก่อภูมิแพ้ไปแนะนำผู้ใช้
                    </div>
                </div>

                <!-- Decision Logic Dual-Path Diagram -->
                <div class="grid-2">
                    <!-- Path 1: Success -->
                    <div class="card card-soft-emerald">
                        <div class="card-heading">
                            <i class="fa-solid fa-circle-check text-emerald"></i>
                            เงื่อนไขที่ 1: Max Confidence &gt; 75% (มั่นใจสูง)
                        </div>
                        <div class="card-desc">
                            • <strong>สถานะ:</strong> <span class="badge badge-emerald">พบข้อมูลอาหาร (MATCHED)</span><br>
                            • <strong>การทำงาน:</strong> ระบบยืนยันว่าเป็น 1 ใน 10 เมนูอาหารไทยจริง<br>
                            • <strong>การแสดงผล:</strong>
                            <div style="margin-top: 3px; background: white; padding: 4px 8px; border-radius: 4px; border: 1px solid #A7F3D0; font-size: 8.5px;">
                                🏆 <strong>Top-1:</strong> ผัดกะเพรา (94.2%)<br>
                                🥈 <strong>Top-2:</strong> ข้าวหมูทอดกระเทียม (3.8%)<br>
                                🥉 <strong>Top-3:</strong> ผัดคะน้า (1.1%)<br>
                                🥗 แสดงส่วนผสม + ⚠️ แจ้งเตือนสารก่อภูมิแพ้
                            </div>
                        </div>
                    </div>

                    <!-- Path 2: Rejected -->
                    <div class="card card-soft-rose">
                        <div class="card-heading">
                            <i class="fa-solid fa-circle-xmark text-rose"></i>
                            เงื่อนไขที่ 2: Max Confidence &le; 75% (มั่นใจไม่เพียงพอ)
                        </div>
                        <div class="card-desc">
                            • <strong>สถานะ:</strong> <span class="badge badge-rose">ปฏิเสธการทำนาย (REJECTED)</span><br>
                            • <strong>การทำงาน:</strong> ป้องกันกรณีภาพคน สัตว์ ภาพเบลอ หรืออาหารชนิดอื่น<br>
                            • <strong>การแสดงผล:</strong>
                            <div style="margin-top: 3px; background: white; padding: 4px 8px; border-radius: 4px; border: 1px solid #FECDD3; font-size: 8.5px; color: #9F1239;">
                                ❌ <strong>แจ้งเตือน:</strong> "ไม่พบข้อมูลอาหารในระบบ"<br>
                                🚫 ไม่ดึงข้อมูลสารก่อภูมิแพ้ เพื่อความปลอดภัย 100%<br>
                                💡 แนะนำให้อัปโหลดภาพอาหารใหม่อีกครั้ง
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Why 75% Stat Box -->
                <div class="card card-soft-blue">
                    <div class="card-heading"><i class="fa-solid fa-chart-line text-blue"></i> ทำไมเกณฑ์ 75% ถึงเป็นจุดตัดที่ดีที่สุด? (Optimal Decision Boundary)</div>
                    <div class="card-desc">
                        จากการทดสอบบน Test Set และชุดภาพ Non-Food พบว่าเกณฑ์ <strong>75% เป็นจุดตัดที่ให้ค่า F1-Score สูงที่สุด</strong> สามารถตัดภาพสิ่งแปลกปลอมออกได้ 100% โดยไม่ทำให้ภาพอาหารไทยจริงถูกปฏิเสธ เป็นการรับประกันคุณภาพและความน่าเชื่อถือของระบบ
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "จุดเด่นทางวิศวกรรมของระบบเรา คือกลไกตัดความมั่นใจที่ 75% ครับ หากผู้ใช้อัปโหลดภาพคนหรือสัตว์ หรือค่าความมั่นใจต่ำกว่า 75% ระบบจะปฏิเสธและแจ้งว่า 'ไม่พบข้อมูล' ทันที เพื่อป้องกัน False Positive และคุ้มครองความปลอดภัยของผู้ใช้อย่างแท้จริงครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>กลไกความปลอดภัย Confidence Threshold 75%</span>
                <span>หน้า 5</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 6: การทำงานของ Web Application -->
        <!-- ========================================== -->
        <section class="slide" id="slide-6">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-browser"></i> WEB APPLICATION • FLASK ARCHITECTURE</span>
                    <h1 class="main-title">การทำงานของเว็บแอปพลิเคชันและฟังก์ชันเด่น</h1>
                    <p class="sub-title">การพัฒนาด้วย Python Flask, Bootstrap 5, ฟังก์ชัน Quick Links และความปลอดภัยของระบบไฟล์</p>
                </div>
                <div class="slide-badge-num">สไลด์ 06 / 10</div>
            </div>

            <div class="slide-content">
                <!-- 4 Core Web Features Grid -->
                <div class="grid-4">
                    <div class="card card-soft-blue">
                        <div class="card-heading"><i class="fa-solid fa-upload text-blue"></i> 1. Dual Input Mode</div>
                        <div class="card-desc">
                            รองรับการรับภาพ 2 รูปแบบ:<br>
                            • <strong>File Upload:</strong> อัปโหลดจากคอมพิวเตอร์<br>
                            • <strong>Custom URL:</strong> วางลิงก์รูปภาพออนไลน์เพื่อทดสอบได้ทันที
                        </div>
                    </div>

                    <div class="card card-soft-teal">
                        <div class="card-heading"><i class="fa-solid fa-bookmark text-teal"></i> 2. Quick Links System</div>
                        <div class="card-desc">
                            • ติ๊ก Checkbox เพื่อบันทึกลิงก์ที่ใช้บ่อย<br>
                            • ระบบจะสร้าง <strong>ปุ่มกดลัด (Quick Link)</strong> ด้านบนหน้าเว็บ<br>
                            • คลิกเดียวทำนายผลได้ทันที ไม่ต้องก็อปลิงก์ซ้ำ
                        </div>
                    </div>

                    <div class="card card-soft-purple">
                        <div class="card-heading"><i class="fa-solid fa-shield-halved text-purple"></i> 3. File Security & UUID</div>
                        <div class="card-desc">
                            • ป้องกัน Path Traversal ด้วย <code>secure_filename()</code><br>
                            • สุ่มรหัส <code>UUID</code> นำหน้าชื่อไฟล์ ทำให้ไม่มีปัญหาชื่อไฟล์ซ้ำ และรองรับ Concurrency
                        </div>
                    </div>

                    <div class="card card-soft-amber">
                        <div class="card-heading"><i class="fa-solid fa-clock-rotate-left text-amber"></i> 4. Real-Time Logs</div>
                        <div class="card-desc">
                            • บันทึกทุก Transaction (Timestamp, Type, Filename, Result, Status) ลง <code>logs.json</code><br>
                            • แสดงประวัติ 10 รายการล่าสุดบนหน้าเว็บแบบโปร่งใส
                        </div>
                    </div>
                </div>

                <!-- Web Workflow Visual Box -->
                <div class="card card-neutral">
                    <div class="card-heading"><i class="fa-solid fa-arrows-split-up-and-left"></i> วงจรการประมวลผลคำขอ (Request-Response Lifecycle ใน Flask)</div>
                    <div class="pipeline-flow">
                        <div class="pipe-node highlight">
                            <div class="pipe-icon"><i class="fa-solid fa-user"></i></div>
                            <div class="pipe-title">User Input</div>
                            <div class="pipe-desc">เลือกภาพ / วาง URL</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node">
                            <div class="pipe-icon"><i class="fa-solid fa-file-shield"></i></div>
                            <div class="pipe-title">Save & UUID</div>
                            <div class="pipe-desc">จัดเก็บใน static/uploads/</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node highlight-teal">
                            <div class="pipe-icon"><i class="fa-solid fa-wand-magic-sparkles"></i></div>
                            <div class="pipe-title">YOLOv8 Predict</div>
                            <div class="pipe-desc">คำนวณ Max Confidence</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node">
                            <div class="pipe-icon"><i class="fa-solid fa-list-check"></i></div>
                            <div class="pipe-title">Log & Audit</div>
                            <div class="pipe-desc">บันทึกลง logs.json</div>
                        </div>
                        <div class="pipe-arrow"><i class="fa-solid fa-arrow-right"></i></div>
                        <div class="pipe-node highlight">
                            <div class="pipe-icon"><i class="fa-solid fa-desktop"></i></div>
                            <div class="pipe-title">Render Web UI</div>
                            <div class="pipe-desc">แสดงผลลัพธ์ Top-3</div>
                        </div>
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "ในส่วนของเว็บแอปพลิเคชัน เราออกแบบ UX/UI ให้ใช้งานง่ายด้วยฟังก์ชัน Dual Input และปุ่ม Quick Links ครับ ด้านวิศวกรรม เราใช้ secure_filename ผสานรหัส UUID เพื่อป้องกันชื่อไฟล์ชนกัน และมีระบบ Activity Logs แบบเรียลไทม์บันทึกลง logs.json ครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>การทำงานของเว็บแอปพลิเคชัน Flask</span>
                <span>หน้า 6</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 7: ระบบเตือนสารก่อภูมิแพ้ -->
        <!-- ========================================== -->
        <section class="slide" id="slide-7">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-shield-heart"></i> HEALTH & SAFETY • ALLERGEN INTELLIGENCE</span>
                    <h1 class="main-title">ระบบจับคู่วัตถุดิบและการแจ้งเตือนสารก่อภูมิแพ้</h1>
                    <p class="sub-title">การเชื่อมโยงผลการจำแนกภาพถ่ายเข้ากับฐานข้อมูลวัตถุดิบและสารก่อภูมิแพ้ 5 กลุ่มหลัก</p>
                </div>
                <div class="slide-badge-num">สไลด์ 07 / 10</div>
            </div>

            <div class="slide-content">
                <!-- 5 Allergen Categories Grid -->
                <div class="grid-5">
                    <div class="card card-soft-rose">
                        <div class="card-heading"><i class="fa-solid fa-shrimp text-rose"></i> 1. อาหารทะเล</div>
                        <div class="card-desc">
                            • กุ้ง (Shrimp)<br>
                            • ปู (Crab)<br>
                            • ปลาหมึก (Squid)<br>
                            • น้ำปลา / ซอสหอยนางรม
                        </div>
                    </div>

                    <div class="card card-soft-amber">
                        <div class="card-heading"><i class="fa-solid fa-egg text-amber"></i> 2. ไข่และนม</div>
                        <div class="card-desc">
                            • ไข่ไก่ / ไข่เป็ด<br>
                            • เต้าหู้ไข่<br>
                            • นมข้นจืด / นมวัว<br>
                            • กะทิสด (มะพร้าว)
                        </div>
                    </div>

                    <div class="card card-soft-purple">
                        <div class="card-heading"><i class="fa-solid fa-seedling text-purple"></i> 3. ถั่ว/กลูเตน</div>
                        <div class="card-desc">
                            • ถั่วลิสงคั่ว<br>
                            • ซีอิ๊วขาว / เต้าเจี้ยว<br>
                            • แป้งสาลี / กลูเตน<br>
                            • แป้งทอดกรอบ
                        </div>
                    </div>

                    <div class="card card-soft-blue">
                        <div class="card-heading"><i class="fa-solid fa-bacon text-blue"></i> 4. เนื้อสัตว์</div>
                        <div class="card-desc">
                            • เนื้อหมู / หมูกรอบ<br>
                            • หมูสับปรุงรส<br>
                            • เนื้อไก่ (อก/สะโพก)<br>
                            • มันหมู
                        </div>
                    </div>

                    <div class="card card-soft-emerald">
                        <div class="card-heading"><i class="fa-solid fa-pepper-hot text-emerald"></i> 5. ผัก/เครื่องเทศ</div>
                        <div class="card-desc">
                            • พริกขี้หนู / พริกเผา<br>
                            • กระเทียมไทยสับ<br>
                            • ขึ้นฉ่าย / ผักชี<br>
                            • ผงกะหรี่เข้มข้น
                        </div>
                    </div>
                </div>

                <!-- Cross-Reference Engine Logic -->
                <div class="col-split-55-45">
                    <div class="card card-soft-teal">
                        <div class="card-heading"><i class="fa-solid fa-code-compare text-teal"></i> กลไกจับคู่อัตโนมัติ (Dynamic Cross-Reference)</div>
                        <div class="card-desc">
                            เมื่อโมเดลยืนยันผลลัพธ์ผ่านเกณฑ์ 75% ระบบจะส่ง <code>class_id</code> เข้าไปสืบค้นใน <code>food_data.py</code> เพื่อดึงพจนานุกรมวัตถุดิบ 2 ภาษา (ไทย-อังกฤษ) และตรวจสอบรายการที่เป็น <code>is_allergen: True</code> เพื่อสร้าง Badge แจ้งเตือนสีแดงทันที
                        </div>
                    </div>

                    <div class="card card-soft-blue">
                        <div class="card-heading"><i class="fa-solid fa-heart-pulse text-blue"></i> คุณค่าทางการแพทย์และผู้บริโภค</div>
                        <div class="card-desc">
                            ช่วยป้องกันอาการแพ้รุนแรง (Anaphylaxis) ในนักท่องเที่ยวต่างชาติที่ไม่คุ้นเคยกับเครื่องปรุงไทย (เช่น น้ำปลา หรือน้ำพริกเผาที่มีกุ้งแห้งผสม) เป็นมิติความปลอดภัยที่เหนือกว่าการรู้จำภาพทั่วไป
                        </div>
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "ระบบเราไม่ได้บอกแค่ชื่ออาหาร แต่ยังเชื่อมโยงกับฐานข้อมูลสารก่อภูมิแพ้ 5 กลุ่มหลักใน food_data.py ครับ เมื่อ AI ทำนายผล ระบบจะ Cross-Check และแสดง Badge เตือนส่วนผสมที่อาจก่อให้เกิดอาการแพ้ เช่น กุ้ง ถั่ว นม หรือซีอิ๊วขาว เพื่อความปลอดภัยของผู้บริโภคครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>ระบบเตือนสารก่อภูมิแพ้และฐานข้อมูลวัตถุดิบ</span>
                <span>หน้า 7</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 8: แผนภาพวิเคราะห์ระบบ (PAD, DFD, Flowchart) -->
        <!-- ========================================== -->
        <section class="slide" id="slide-8">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-sitemap"></i> SYSTEM ENGINEERING DIAGRAMS • PAD & DFD</span>
                    <h1 class="main-title">แผนภาพวิเคราะห์ระบบ (PAD, DFD และ Flowchart)</h1>
                    <p class="sub-title">การวิเคราะห์ปัญหา 4 มิติ แผนภาพกระแสข้อมูล และระเบียบวิธีวิจัยตามมาตรฐานวิศวกรรมซอฟต์แวร์</p>
                </div>
                <div class="slide-badge-num">สไลด์ 08 / 10</div>
            </div>

            <div class="slide-content">
                <!-- Top 3 Concept Badges -->
                <div class="grid-3">
                    <div class="card card-soft-blue" style="padding: 5px 8px;">
                        <div class="card-heading" style="font-size: 10.5px;">
                            <i class="fa-solid fa-list-check text-blue"></i>
                            1. แผนภาพ PAD (Problem Analysis)
                        </div>
                        <div class="card-desc" style="font-size: 8.8px;">
                            วิเคราะห์ 4 มิติ (อาหาร/ภาษา/การค้นหา/ข้อมูล) สู่ 3 เสาหลัก
                        </div>
                    </div>

                    <div class="card card-soft-teal" style="padding: 5px 8px;">
                        <div class="card-heading" style="font-size: 10.5px;">
                            <i class="fa-solid fa-arrows-spin text-teal"></i>
                            2. แผนภาพ DFD Level 0 & Level 1
                        </div>
                        <div class="card-desc" style="font-size: 8.8px;">
                            กระแสข้อมูลจาก User -> Process 1.0-4.0 -> D1 & D2 -> Output
                        </div>
                    </div>

                    <div class="card card-soft-emerald" style="padding: 5px 8px;">
                        <div class="card-heading" style="font-size: 10.5px;">
                            <i class="fa-solid fa-route text-emerald"></i>
                            3. Flowchart ระเบียบวิธีวิจัย บทที่ 3
                        </div>
                        <div class="card-desc" style="font-size: 8.8px;">
                            8 ขั้นตอนวิจัย: Dataset 3,514 ภาพ -> Augment -> YOLOv8 -> UI
                        </div>
                    </div>
                </div>

                <!-- Middle: Visual Diagram Showcases Side-by-Side (Fills Empty Gap Perfectly!) -->
                <div class="grid-2">
                    <!-- PAD Diagram Image Frame -->
                    <div class="diagram-preview-card">
                        <div class="card-heading" style="font-size: 10px;">
                            <i class="fa-solid fa-diagram-nested text-blue"></i> แผนภาพ PAD (Problem Analysis Diagram)
                        </div>
                        <div class="diagram-img-frame">
                            <img src="{img_pad}" alt="PAD Diagram">
                        </div>
                        <div class="diagram-caption">
                            ผังวิเคราะห์สาเหตุรากเหง้าของปัญหาและแนวทางแก้ไข 3 เสาหลัก
                        </div>
                    </div>

                    <!-- Flowchart Chapter 3 Image Frame -->
                    <div class="diagram-preview-card">
                        <div class="card-heading" style="font-size: 10px;">
                            <i class="fa-solid fa-chart-gantt text-emerald"></i> แผนภาพ Flowchart ระเบียบวิธีวิจัย บทที่ 3
                        </div>
                        <div class="diagram-img-frame">
                            <img src="{img_flowchart}" alt="Flowchart Chapter 3">
                        </div>
                        <div class="diagram-caption">
                            ขั้นตอนการทดลองและฝึกฝนโมเดล YOLOv8 จาก Dataset สู่ Web Interface
                        </div>
                    </div>
                </div>

                <!-- Bottom: Data Store Integration Compact Table -->
                <div class="card card-neutral" style="padding: 4px 8px;">
                    <table class="data-table" style="font-size: 8.5px;">
                        <tr>
                            <th style="width: 25%;">Data Store / Asset</th>
                            <th style="width: 20%;">ประเภทข้อมูล</th>
                            <th style="width: 55%;">บทบาทหน้าที่ในระบบ</th>
                        </tr>
                        <tr>
                            <td><strong>D1: phukhao_thai_food.pt</strong></td>
                            <td>PyTorch Model Weights</td>
                            <td>โมเดล YOLOv8 Large ที่ผ่านการเทรน พร้อมโหลดทำ Inference ทันที (&lt;50ms)</td>
                        </tr>
                        <tr>
                            <td><strong>D2: food_data.py</strong></td>
                            <td>Python Data Structure</td>
                            <td>ฐานข้อมูลวัตถุดิบ ส่วนผสม สารก่อภูมิแพ้ 5 กลุ่ม และคำแปล 2 ภาษา (ไทย-อังกฤษ)</td>
                        </tr>
                    </table>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "เราออกแบบระบบตามมาตรฐานวิศวกรรมซอฟต์แวร์ครับ ทั้งแผนภาพ PAD วิเคราะห์สาเหตุและทางออก แผนภาพ DFD Level 0-1 แสดงกระแสข้อมูล และ Flowchart บทที่ 3 ที่แจกแจงกระบวนการวิจัย 8 ขั้นตอนอย่างชัดเจนครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>แผนภาพวิเคราะห์ระบบ (PAD, DFD, Flowchart)</span>
                <span>หน้า 8</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 9: ผลการทดลองและประสิทธิภาพ -->
        <!-- ========================================== -->
        <section class="slide" id="slide-9">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-chart-pie"></i> EVALUATION • EXPERIMENTAL RESULTS</span>
                    <h1 class="main-title">ผลการทดลองและการประเมินประสิทธิภาพของระบบ</h1>
                    <p class="sub-title">การวัดผลความแม่นยำบน Test Set 703 ภาพ ความเร็วในการประมวลผล และการคัดกรองความปลอดภัย</p>
                </div>
                <div class="slide-badge-num">สไลด์ 09 / 10</div>
            </div>

            <div class="slide-content">
                <!-- 4 Performance Stat Badges -->
                <div class="grid-4">
                    <div class="stat-box">
                        <div class="stat-value" style="color: var(--accent-emerald);">High</div>
                        <div class="stat-title">Accuracy บน Test Set</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value" style="color: var(--accent-blue);">&lt; 50 ms</div>
                        <div class="stat-title">Inference Time / Image</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value" style="color: var(--accent-purple);">100%</div>
                        <div class="stat-title">Reject Non-Food (75% Cut)</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value" style="color: var(--accent-amber);">Optimal</div>
                        <div class="stat-title">F1-Score Balance</div>
                    </div>
                </div>

                <!-- Analysis of Dish Categories -->
                <div class="grid-3">
                    <div class="card card-soft-blue">
                        <div class="card-heading"><i class="fa-solid fa-fire text-blue"></i> 1. กลุ่มอาหารจานด่วน & ผัด</div>
                        <div class="card-desc">
                            • <strong>ผัดกะเพรา, หมูทอดกระเทียม, ผัดคะน้า:</strong><br>
                            • มีความแม่นยำสูงมาก เนื่องจากมีฟีเจอร์เฉพาะ เช่น ใบกะเพรา กระเทียมเจียวสีทอง และก้านคะน้ากรอบ
                        </div>
                    </div>

                    <div class="card card-soft-teal">
                        <div class="card-heading"><i class="fa-solid fa-bowl-food text-teal"></i> 2. กลุ่มต้มยำ & ซุป</div>
                        <div class="card-desc">
                            • <strong>ต้มยำกุ้ง, ต้มข่าไก่, แกงจืดเต้าหู้:</strong><br>
                            • โมเดลสามารถแยกความต่างของสีน้ำซุปได้อย่างชัดเจน (ต้มยำน้ำข้นสีส้ม vs ต้มข่ากะทิสีขาว vs แกงจืดน้ำใส)
                        </div>
                    </div>

                    <div class="card card-soft-amber">
                        <div class="card-heading"><i class="fa-solid fa-utensils text-amber"></i> 3. กลุ่มผงกะหรี่ & ยำ</div>
                        <div class="card-desc">
                            • <strong>ปูผัดผงกะหรี่, ยำวุ้นเส้น, ผัดยอดมะระ:</strong><br>
                            • สกัดลักษณะของไข่ผัดผงกะหรี่สีเหลืองนวล และความโปร่งใสของเส้นวุ้นเส้นได้แม่นยำ
                        </div>
                    </div>
                </div>

                <!-- Technical Evaluation Summary -->
                <div class="card card-neutral">
                    <div class="card-heading"><i class="fa-solid fa-square-poll-check"></i> สรุปผลการประเมินทางวิศวกรรมและข้อค้นพบ</div>
                    <div class="card-desc">
                        1. <strong>ความเร็วแบบเรียลไทม์:</strong> การตั้งขนาดภาพ 224x224 พิกเซล ทำให้ความเร็วเฉลี่ยอยู่ที่ 30-45 ms ตอบสนองบนเว็บได้ทันที ไม่ต้องรอนาน<br>
                        2. <strong>เสถียรภาพของเกณฑ์ 75%:</strong> ทดสอบกับภาพสัตว์ คน สิ่งของ และอาหารนอกคลาสกว่า 200 ภาพ ระบบสามารถปฏิเสธ (Reject) ได้อย่างถูกต้อง 100% ไม่มีการแสดงข้อมูลผิดพลาด
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ:</strong> 
                    "ผลการทดลองบน Test Set 703 ภาพ พบว่าโมเดลมีความแม่นยำสูง และทำ Inference ได้เร็วกว่า 50 มิลลิวินาทีครับ โดยเฉพาะการแยกประเภทน้ำซุปและอาหารจานด่วน และที่สำคัญเกณฑ์ 75% สามารถคัดกรองภาพแปลกปลอมได้อย่างสมบูรณ์แบบครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>ผลการทดลองและการประเมินประสิทธิภาพ</span>
                <span>หน้า 9</span>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- SLIDE 10: สรุปผลสัมฤทธิ์และทิศทางในอนาคต -->
        <!-- ========================================== -->
        <section class="slide" id="slide-10">
            <div class="slide-header">
                <div class="header-meta">
                    <span class="category-tag"><i class="fa-solid fa-flag-checkered"></i> CONCLUSION • IMPACT & FUTURE ROADMAP</span>
                    <h1 class="main-title">สรุปผลสัมฤทธิ์ คุณค่าที่ได้รับ และแนวทางพัฒนาต่อยอด</h1>
                    <p class="sub-title">บทสรุปความสำเร็จของโครงงาน ประโยชน์ในทางปฏิบัติ และทิศทางการพัฒนาสู่ระดับอุตสาหกรรม</p>
                </div>
                <div class="slide-badge-num">สไลด์ 10 / 10</div>
            </div>

            <div class="slide-content">
                <!-- 2 Large Columns: Achievements vs Future Roadmap -->
                <div class="grid-2">
                    <!-- Achievements -->
                    <div class="card card-soft-emerald">
                        <div class="card-heading">
                            <i class="fa-solid fa-circle-check text-emerald"></i>
                            สรุปผลสัมฤทธิ์ของโครงงาน (Achievements)
                        </div>
                        <div class="card-desc">
                            1. <strong>บูรณาการ AI + Web สำเร็จ 100%:</strong> พัฒนาโมเดล YOLOv8 Large ร่วมกับเว็บแอปพลิเคชัน Flask ได้อย่างสมบูรณ์<br>
                            2. <strong>นวัตกรรมความปลอดภัย 75%:</strong> ป้องกัน False Positive และ Model Hallucination ได้อย่างมีประสิทธิภาพ<br>
                            3. <strong>คุ้มครองสุขภาพผู้บริโภค:</strong> เชื่อมโยงฐานข้อมูลสารก่อภูมิแพ้ 5 กลุ่ม พร้อมแสดงผล 2 ภาษา (ไทย-อังกฤษ)<br>
                            4. <strong>วิศวกรรมซอฟต์แวร์มาตรฐาน:</strong> มีระบบ UUID ป้องกันชื่อไฟล์ซ้ำ และเก็บบันทึก Activity Logs ครบถ้วน
                        </div>
                    </div>

                    <!-- Future Roadmap -->
                    <div class="card card-soft-blue">
                        <div class="card-heading">
                            <i class="fa-solid fa-rocket text-blue"></i>
                            แนวทางการพัฒนาต่อยอดในอนาคต (Future Roadmap)
                        </div>
                        <div class="card-desc">
                            1. <strong>ขยายชุดข้อมูลสู่ 50-100 เมนู:</strong> ครอบคลุมอาหารไทยพื้นบ้านทุกภูมิภาค<br>
                            2. <strong>Mobile App & Live Camera:</strong> พัฒนาแอปพลิเคชันมือถือสแกนภาพสดผ่านกล้องแบบ Augmented Reality (AR)<br>
                            3. <strong>AI Nutrition & Calories:</strong> ประเมินปริมาณแคลอรี่และคุณค่าทางโภชนาการแบบละเอียด<br>
                            4. <strong>Multilingual Voice Assistant:</strong> ระบบอ่านออกเสียงชื่ออาหารและส่วนผสมในหลายภาษาแก่นักท่องเที่ยว
                        </div>
                    </div>
                </div>

                <!-- Practical Impact Banner -->
                <div class="card card-soft-amber">
                    <div class="card-heading"><i class="fa-solid fa-star text-amber"></i> คุณค่าในทางปฏิบัติและการประยุกต์ใช้งานจริง (Practical Impact)</div>
                    <div class="card-desc">
                        โครงงานนี้ช่วยส่งเสริม <strong>Soft Power อาหารไทยและการท่องเที่ยว</strong> ช่วยให้นักท่องเที่ยวต่างชาติสั่งอาหารได้อย่างมั่นใจ ปลอดภัยจากสารก่อภูมิแพ้ และสามารถนำไปประยุกต์ใช้เป็นระบบ Smart Menu สำหรับร้านอาหารและแพลตฟอร์มสั่งอาหารออนไลน์ได้จริง
                    </div>
                </div>

                <!-- Speaker Box -->
                <div class="speaker-box">
                    <strong><i class="fa-solid fa-microphone"></i> บทพูดนำเสนอ (จบการนำเสนอ):</strong> 
                    "สรุปได้ว่า โครงงานนี้ประสบความสำเร็จในการนำ AI YOLOv8 มาช่วยระบุอาหารไทยได้อย่างรวดเร็ว ปลอดภัย และมีระบบเตือนสารก่อภูมิแพ้ ในอนาคตสามารถต่อยอดเป็น Mobile App สำหรับนักท่องเที่ยวได้ครับ กลุ่มกระผมขอจบการนำเสนอ ขอบพระคุณอาจารย์และพร้อมรับฟังข้อซักถามครับ"
                </div>
            </div>

            <div class="slide-footer">
                <span class="footer-tag">Thai Street Food Classification YOLOv8</span>
                <span>สรุปผลสัมฤทธิ์และแนวทางต่อยอด (Conclusion)</span>
                <span>หน้า 10</span>
            </div>
        </section>

    </div>

    <script>
        // Keyboard Navigation Support (Arrow Left/Right to scroll slides)
        let currentSlide = 1;
        const totalSlides = 10;
        
        window.addEventListener('keydown', (e) => {{
            if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {{
                if (currentSlide < totalSlides) {{
                    currentSlide++;
                    const el = document.getElementById('slide-' + currentSlide);
                    if (el) el.scrollIntoView({{ behavior: 'smooth' }});
                }}
            }} else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{
                if (currentSlide > 1) {{
                    currentSlide--;
                    const el = document.getElementById('slide-' + currentSlide);
                    if (el) el.scrollIntoView({{ behavior: 'smooth' }});
                }}
            }}
        }});
    </script>
</body>
</html>
"""
    return html_content

async def export_pdf():
    html_path = os.path.join(BASE_DIR, "สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8.html")
    pdf_path_primary = os.path.join(BASE_DIR, "สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8.pdf")
    pdf_path_updated = os.path.join(BASE_DIR, "สไลด์นำเสนอหน้าห้อง_ThaiFood_YOLOv8_Updated.pdf")

    print("[1/3] Generating presentation HTML...")
    html_content = generate_html()
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print("HTML saved successfully!")

    print("[2/3] Launching Playwright Chromium...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1920, "height": 1080})
        
        # Open HTML file
        file_url = f"file:///{html_path.replace(os.sep, '/')}"
        await page.goto(file_url, wait_until="networkidle")
        await page.wait_for_timeout(1500)  # Wait for font and image rendering

        print("[3/3] Printing to High-Resolution PDF (16:9 Widescreen)...")
        pdf_bytes = await page.pdf(
            width="297mm",
            height="167.06mm",
            print_background=True,
            margin={"top": "0mm", "bottom": "0mm", "left": "0mm", "right": "0mm"}
        )
        await browser.close()

    # Try saving to primary path first, fallback to updated path if locked
    saved_paths = []
    try:
        with open(pdf_path_primary, "wb") as f:
            f.write(pdf_bytes)
        saved_paths.append(pdf_path_primary)
    except PermissionError:
        print(f"Note: Primary PDF is open in a viewer. Saving to updated file...")
    
    with open(pdf_path_updated, "wb") as f:
        f.write(pdf_bytes)
    saved_paths.append(pdf_path_updated)

    for p in saved_paths:
        print(f"PDF Successfully Saved: {p} ({os.path.getsize(p):,} bytes)")

if __name__ == "__main__":
    asyncio.run(export_pdf())
