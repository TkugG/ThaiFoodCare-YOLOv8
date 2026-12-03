"""
สคริปต์สร้างไฟล์ pad_diagram.drawio (รูปแบบมาตรฐาน Draw.io / diagrams.net XML)
แบบ Grayscale พื้นหลังสีขาว/โปร่งใส ขอบสีดำ ปรับแต่ง Text Gap ให้กระชับสวยงาม
สามารถเปิดแก้ไขได้ทันทีในโปรแกรม Draw.io หรือ https://app.diagrams.net
"""

import html

def create_drawio():
    xml_content = """<mxfile host="app.diagrams.net" modified="2026-09-22T08:00:00.000Z" agent="Antigravity" version="21.0.0" type="device">
  <diagram id="PAD_Diagram" name="Problem Analysis Diagram">
    <mxGraphModel dx="1422" dy="850" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="1169" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- Title -->
        <mxCell id="title" value="&lt;b&gt;&lt;font style=&quot;font-size: 20px;&quot;&gt;แผนภาพการวิเคราะห์ปัญหา (Problem Analysis Diagram : PAD)&lt;/font&gt;&lt;/b&gt;&lt;br&gt;&lt;font style=&quot;font-size: 14px; color: #555555;&quot;&gt;โครงการ: ระบบจำแนกภาพถ่ายอาหารไทย 10 ชนิดและแสดงข้อมูลส่วนผสมด้วยแบบจำลอง YOLOv8&lt;/font&gt;" style="text;html=1;align=center;verticalAlign=middle;resizable=0;points=[];autosize=1;strokeColor=none;fillColor=none;fontFamily=Kanit, Tahoma, sans-serif;" vertex="1" parent="1">
          <mxGeometry x="380" y="25" width="890" height="60" as="geometry" />
        </mxCell>

        <!-- Section 1 Header: Effects -->
        <mxCell id="sec_effects" value="▲ ผลกระทบที่เกิดขึ้น (EFFECTS / CONSEQUENCES) ▲" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f3f4f6;strokeColor=#222222;strokeWidth=1;arcSize=6;fontFamily=Kanit, Tahoma, sans-serif;fontStyle=1;fontSize=13;fontColor=#000000;" vertex="1" parent="1">
          <mxGeometry x="540" y="95" width="570" height="32" as="geometry" />
        </mxCell>

        <!-- Effect 1 -->
        <mxCell id="eff1" value="&lt;b&gt;1. เสี่ยงต่อสุขภาพและการแพ้อาหาร&lt;/b&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #ccc;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.45;&quot;&gt;• ไม่ทราบวัตถุดิบและสารก่อภูมิแพ้ในอาหารอย่างชัดเจน&lt;br&gt;• เสี่ยงอันตรายต่อผู้มีประวัติแพ้อาหารเฉพาะอย่าง&lt;br&gt;• ขาดความมั่นใจในการเลือกรับประทานอาหารไทย&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=1.5;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="90" y="140" width="440" height="115" as="geometry" />
        </mxCell>

        <!-- Effect 2 -->
        <mxCell id="eff2" value="&lt;b&gt;2. อุปสรรคและความผิดพลาดในการสั่งอาหาร&lt;/b&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #ccc;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.45;&quot;&gt;• สั่งอาหารไม่ตรงกับความต้องการและรสชาติที่ชอบ&lt;br&gt;• เกิดความล่าช้าในการสื่อสารระหว่างผู้ซื้อกับร้านอาหาร&lt;br&gt;• สื่อสารผิดพลาดเนื่องจากความไม่คุ้นเคยในชื่อเมนู&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=1.5;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="605" y="140" width="440" height="115" as="geometry" />
        </mxCell>

        <!-- Effect 3 -->
        <mxCell id="eff3" value="&lt;b&gt;3. เสียโอกาสด้านการท่องเที่ยวและวัฒนธรรม&lt;/b&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #ccc;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.45;&quot;&gt;• ลดทอนประสบการณ์การท่องเที่ยวเชิงอาหาร (Gastronomy)&lt;br&gt;• เสียโอกาสในการเผยแพร่วัฒนธรรมอาหารไทย (Soft Power)&lt;br&gt;• ขาดข้อมูลส่งเสริมเอกลักษณ์สตรีทฟู้ดไทยอย่างถูกต้อง&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=1.5;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="1120" y="140" width="440" height="115" as="geometry" />
        </mxCell>

        <!-- Core Problem -->
        <mxCell id="core" value="&lt;b&gt;&lt;font style=&quot;font-size: 14px;&quot;&gt;[ ปัญหาหลักของระบบ (CORE PROBLEM) ]&lt;/font&gt;&lt;/b&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #ccc;&quot;&gt;&lt;div style=&quot;margin-top: 6px; line-height: 1.5; font-size: 15px;&quot;&gt;&lt;b&gt;ผู้ใช้งานและชาวต่างชาติไม่สามารถระบุชื่อเมนูอาหารไทย&lt;br&gt;และข้อมูลส่วนประกอบจากภาพถ่ายได้อย่างถูกต้องและรวดเร็ว&lt;/b&gt;&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=2.2;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontColor=#000000;spacing=10;" vertex="1" parent="1">
          <mxGeometry x="350" y="300" width="950" height="105" as="geometry" />
        </mxCell>

        <!-- Connectors: Core -> Effects -->
        <mxCell id="edge_c_e1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;exitX=0.2;exitY=0;exitDx=0;exitDy=0;entryX=0.5;entryY=1;entryDx=0;entryDy=0;strokeColor=#000000;strokeWidth=1.5;endArrow=block;endFill=1;" edge="1" parent="1" source="core" target="eff1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="edge_c_e2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=0.5;entryY=1;entryDx=0;entryDy=0;strokeColor=#000000;strokeWidth=1.5;endArrow=block;endFill=1;" edge="1" parent="1" source="core" target="eff2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="edge_c_e3" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;exitX=0.8;exitY=0;exitDx=0;exitDy=0;entryX=0.5;entryY=1;entryDx=0;entryDy=0;strokeColor=#000000;strokeWidth=1.5;endArrow=block;endFill=1;" edge="1" parent="1" source="core" target="eff3">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Section 2 Header: Causes Banner -->
        <mxCell id="sec_causes" value="▼ สาเหตุรากเหง้าของปัญหา (ROOT CAUSES - 4 มิติ) ▼" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f3f4f6;strokeColor=#222222;strokeWidth=1;arcSize=6;fontFamily=Kanit, Tahoma, sans-serif;fontStyle=1;fontSize=13;fontColor=#000000;" vertex="1" parent="1">
          <mxGeometry x="540" y="445" width="570" height="32" as="geometry" />
        </mxCell>

        <!-- Cause 1 -->
        <mxCell id="c1" value="&lt;b&gt;1. ด้านลักษณะอาหารไทย&lt;/b&gt;&lt;br&gt;&lt;font color=&quot;#666666&quot; style=&quot;font-size: 11px;&quot;&gt;(Food Characteristics)&lt;/font&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #888;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.4;&quot;&gt;• อาหารหลายเมนูมีรูปลักษณ์และสีสันใกล้เคียงกัน เช่น ผัดคะน้า vs ผัดยอดมะระ vs ผัดผักรวมมิตร&lt;br&gt;• มุมกล้อง แสง และการจัดแต่งจานมีความหลากหลายสูงในแต่ละร้าน&lt;br&gt;• อาหารมีส่วนผสมคลุกเคล้าในชามเดียว ทำให้สังเกตด้วยสายตาได้ยาก&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=1.5;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="90" y="505" width="340" height="240" as="geometry" />
        </mxCell>

        <!-- Cause 2 -->
        <mxCell id="c2" value="&lt;b&gt;2. ด้านผู้ใช้งานและภาษา&lt;/b&gt;&lt;br&gt;&lt;font color=&quot;#666666&quot; style=&quot;font-size: 11px;&quot;&gt;(Users &amp; Language Barrier)&lt;/font&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #888;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.4;&quot;&gt;• ชาวต่างชาติขาดความรู้และไม่คุ้นเคยกับชื่ออาหารและวัฒนธรรมอาหารไทย&lt;br&gt;• อุปสรรคทางภาษา ไม่สามารถอ่านหรือออกเสียงชื่ออาหารภาษาไทยได้&lt;br&gt;• ไม่สามารถสื่อสารสอบถามพ่อค้าแม่ค้าได้ชัดเจน ทำให้กังวลเรื่องวัตถุดิบและสารก่อภูมิแพ้&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=1.5;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="470" y="505" width="340" height="240" as="geometry" />
        </mxCell>

        <!-- Cause 3 -->
        <mxCell id="c3" value="&lt;b&gt;3. ด้านระบบและการค้นหาเดิม&lt;/b&gt;&lt;br&gt;&lt;font color=&quot;#666666&quot; style=&quot;font-size: 11px;&quot;&gt;(Search &amp; Tools Limitations)&lt;/font&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #888;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.4;&quot;&gt;• การค้นหาข้อมูลทั่วไปต้องพิมพ์ชื่อเมนู ซึ่งทำไม่ได้หากไม่รู้ชื่อตั้งแต่แรก&lt;br&gt;• ขาดระบบอัตโนมัติที่ช่วยจำแนกอาหารไทยจากภาพถ่ายแบบทันที (Real-time)&lt;br&gt;• ระบบค้นหาทั่วไปให้ข้อมูลกระจัดกระจาย ไม่มีข้อมูลส่วนประกอบอาหารที่สรุปชัดเจน&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=1.5;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="850" y="505" width="340" height="240" as="geometry" />
        </mxCell>

        <!-- Cause 4 -->
        <mxCell id="c4" value="&lt;b&gt;4. ด้านโมเดลและคุณภาพข้อมูล&lt;/b&gt;&lt;br&gt;&lt;font color=&quot;#666666&quot; style=&quot;font-size: 11px;&quot;&gt;(Model &amp; Data Quality)&lt;/font&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #888;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.4;&quot;&gt;• ชุดข้อมูลอาหารไทยบางคลาสมีความไม่สมดุล (Imbalance) ต้องเสริม Data Augmentation&lt;br&gt;• หากไม่มีระบบกรองความเชื่อมั่น (Conf) จะเกิด False Positive ในภาพที่ไม่ใช่อาหาร&lt;br&gt;• ต้องกำหนดเกณฑ์ Threshold &gt; 75% เพื่อแจ้ง &quot;ไม่พบข้อมูล&quot; ป้องกันการทายมั่ว&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=1.5;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="1220" y="505" width="340" height="240" as="geometry" />
        </mxCell>

        <!-- Connectors: Causes -> Core Problem -->
        <mxCell id="edge_causes_bus" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#000000;strokeWidth=1.8;endArrow=block;endFill=1;entryX=0.5;entryY=1;entryDx=0;entryDy=0;" edge="1" parent="1" source="sec_causes" target="core">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="line_c1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=none;strokeColor=#000000;strokeWidth=1.2;entryX=0.2;entryY=1;entryDx=0;entryDy=0;" edge="1" parent="1" source="c1" target="sec_causes">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="line_c2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=none;strokeColor=#000000;strokeWidth=1.2;entryX=0.4;entryY=1;entryDx=0;entryDy=0;" edge="1" parent="1" source="c2" target="sec_causes">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="line_c3" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=none;strokeColor=#000000;strokeWidth=1.2;entryX=0.6;entryY=1;entryDx=0;entryDy=0;" edge="1" parent="1" source="c3" target="sec_causes">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="line_c4" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=none;strokeColor=#000000;strokeWidth=1.2;entryX=0.8;entryY=1;entryDx=0;entryDy=0;" edge="1" parent="1" source="c4" target="sec_causes">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Section 3 Outer Box: Solution -->
        <mxCell id="sol_box" value="&lt;b&gt;[ แนวทางแก้ไขปัญหาและผลลัพธ์ของระบบ (PROPOSED SOLUTION &amp; OBJECTIVES) ]&lt;/b&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;strokeWidth=2;arcSize=6;fontFamily=Kanit, Tahoma, sans-serif;fontSize=13;fontColor=#000000;align=center;verticalAlign=top;spacingTop=12;" vertex="1" parent="1">
          <mxGeometry x="90" y="780" width="1470" height="260" as="geometry" />
        </mxCell>

        <!-- Solution 1 -->
        <mxCell id="s1" value="&lt;b&gt;1. แบบจำลอง AI (YOLOv8 Large)&lt;/b&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #888;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.4;&quot;&gt;• เทรนโมเดลจำแนกอาหารไทย 10 คลาสหลัก&lt;br&gt;• ใช้ภาพฝึกสอน 3,514 ภาพ (Train 80% / Test 20%)&lt;br&gt;• มีกระบวนการ Data Augmentation ปรับความสมดุล&lt;br&gt;• ให้ผลลัพธ์ค่าความแม่นยำสูง (High Accuracy)&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#444444;strokeWidth=1.2;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="120" y="830" width="440" height="180" as="geometry" />
        </mxCell>

        <!-- Solution 2 -->
        <mxCell id="s2" value="&lt;b&gt;2. ระบบเว็บแอปพลิเคชัน (Flask + UI)&lt;/b&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #888;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.4;&quot;&gt;• รองรับทั้งการอัปโหลดไฟล์ภาพ และใส่ URL ภาพ&lt;br&gt;• รองรับ Quick Link บันทึกลิงก์ภาพที่ใช้บ่อย&lt;br&gt;• ออกแบบส่วนต่อประสานตามหลัก Bootstrap 5 สะอาดตา&lt;br&gt;• บันทึก System Logs การใช้งานและตรวจจับอัตโนมัติ&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#444444;strokeWidth=1.2;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="605" y="830" width="440" height="180" as="geometry" />
        </mxCell>

        <!-- Solution 3 -->
        <mxCell id="s3" value="&lt;b&gt;3. ระบบตรวจสอบความเชื่อมั่น (Threshold)&lt;/b&gt;&lt;hr style=&quot;margin: 6px 0; border: 0.5px solid #888;&quot;&gt;&lt;div style=&quot;text-align: left; line-height: 1.4;&quot;&gt;• กำหนด Confidence Threshold ที่ 75%&lt;br&gt;• หากค่าความมั่นใจ &lt;= 75% ให้แจ้งเตือน &quot;ไม่พบข้อมูล&quot;&lt;br&gt;• ป้องกันการทายมั่วกรณีภาพไม่ชัดหรือไม่ใช่อาหาร&lt;br&gt;• แสดงชื่อเมนูทั้งไทย-อังกฤษ และข้อมูลส่วนประกอบ&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#444444;strokeWidth=1.2;arcSize=8;fontFamily=Kanit, Tahoma, sans-serif;fontSize=12;fontColor=#000000;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="1090" y="830" width="440" height="180" as="geometry" />
        </mxCell>

        <!-- Connector: Causes to Solution -->
        <mxCell id="edge_causes_sol" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#000000;strokeWidth=1.5;dashed=1;endArrow=block;endFill=1;entryX=0.5;entryY=0;entryDx=0;entryDy=0;" edge="1" parent="1" target="sol_box">
          <mxGeometry relative="1" as="geometry">
            <mxPoint x="825" y="745" as="sourcePoint" />
          </mxGeometry>
        </mxCell>

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
    with open('pad_diagram.drawio', 'w', encoding='utf-8') as f:
        f.write(xml_content.strip())
    print("pad_diagram.drawio successfully generated!")

if __name__ == '__main__':
    create_drawio()
