# -*- coding: utf-8 -*-
"""
Script to generate the complete Word Document Report (.docx)
for the Multilingual & Multimedia P2P Chat System Project.
VKU - Vietnam-Korea University of Information and Communication Technology
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=160, right=160):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="D0D5DD", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_callout(doc, text, title="Ghi chú quan trọng"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.2)
    
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F0F4F8")
    set_cell_margins(cell, top=140, bottom=140, left=200, right=180)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:left w:val="single" w:sz="24" w:space="0" w:color="1A5276"/>
            <w:bottom w:val="none"/>
            <w:right w:val="none"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.2
    
    r_title = p.add_run(f"📌 {title}: ")
    r_title.bold = True
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(11)
    r_title.font.color.rgb = RGBColor(26, 82, 118)
    
    r_text = p.add_run(text)
    r_text.font.name = "Times New Roman"
    r_text.font.size = Pt(11)
    r_text.font.color.rgb = RGBColor(40, 50, 60)
    
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(0)
    p_after.paragraph_format.space_after = Pt(4)

def format_table(tbl, col_widths, headers, data, align_cols=None):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_borders(tbl, color="B0BEC5")
    
    # Header row
    hdr_cells = tbl.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = Inches(col_widths[i])
        set_cell_background(hdr_cells[i], "1F497D")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=140, right=140)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(title)
        run.bold = True
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(255, 255, 255)
        hdr_cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    # Data rows
    for r_idx, row_data in enumerate(data):
        row_cells = tbl.add_row().cells
        bg_color = "F7F9FB" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            row_cells[c_idx].width = Inches(col_widths[c_idx])
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=100, bottom=100, left=120, right=120)
            p = row_cells[c_idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            
            if align_cols and c_idx in align_cols:
                p.alignment = align_cols[c_idx]
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                
            run = p.add_run(str(val))
            run.font.name = "Times New Roman"
            run.font.size = Pt(10.5)
            run.font.color.rgb = RGBColor(30, 30, 30)
            row_cells[c_idx].vertical_alignment = WD_ALIGN_VERTICAL.CENTER

def create_report():
    doc = Document()
    
    # Page setup: A4, Margins: Left 3cm, Right 2cm, Top 2cm, Bottom 2cm
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.left_margin = Inches(1.18)    # 3.0 cm
    section.right_margin = Inches(0.79)   # 2.0 cm
    section.top_margin = Inches(0.79)     # 2.0 cm
    section.bottom_margin = Inches(0.79)  # 2.0 cm
    
    # Configure default Normal style
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(13)
    style_normal.font.color.rgb = RGBColor(30, 30, 30)
    style_normal.paragraph_format.line_spacing = 1.3
    style_normal.paragraph_format.space_after = Pt(6)
    style_normal.paragraph_format.space_before = Pt(0)
    
    # Helper to add headings
    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(16)
        r.bold = True
        r.font.color.rgb = RGBColor(26, 82, 118) # Deep navy blue
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(14)
        r.bold = True
        r.font.color.rgb = RGBColor(31, 78, 121)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.bold = True
        r.italic = True
        r.font.color.rgb = RGBColor(40, 55, 71)
        return p

    def add_p(text, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.3
        p.paragraph_format.space_after = Pt(6)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = 'Times New Roman'
            r_pre.font.size = Pt(13)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        return p

    def add_bullet(text, bold_prefix=None):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing = 1.25
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.4)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = 'Times New Roman'
            r_pre.font.size = Pt(13)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        return p

    # =========================================================================
    # TRANG BÌA CHÍNH (COVER PAGE)
    # =========================================================================
    p_school1 = doc.add_paragraph()
    p_school1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_school1.add_run("BỘ GIÁO DỤC VÀ ĐÀO TẠO\nĐẠI HỌC ĐÀ NẴNG\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.bold = True
    
    r_sub = p_school1.add_run("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG VIỆT - HÀN\nKHOA KHOA HỌC MÁY TÍNH\n")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(13)
    r_sub.bold = True
    r_sub.font.color.rgb = RGBColor(192, 0, 0)
    
    # Separator
    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_line = p_line.add_run("━━━━━━━━━━ 🕮 ━━━━━━━━━━\n\n\n")
    r_line.font.color.rgb = RGBColor(100, 100, 100)
    
    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_pj = p_proj.add_run("ĐỒ ÁN MÔN HỌC LẬP TRÌNH MẠNG\n\n")
    r_pj.font.name = "Times New Roman"
    r_pj.font.size = Pt(16)
    r_pj.bold = True
    r_pj.font.color.rgb = RGBColor(31, 78, 121)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t = p_title.add_run("ĐỀ TÀI:\n\n")
    r_t.font.size = Pt(14)
    r_t.bold = True
    
    r_main_title = p_title.add_run("XÂY DỰNG HỆ THỐNG CHAT ĐA PHƯƠNG TIỆN\nVÀ ĐA NGÔN NGỮ THEO MÔ HÌNH HYBRID CLIENT-SERVER\nVÀ P2P KẾT HỢP CƠ SỞ DỮ LIỆU MONGODB CLOUD\n\n\n\n")
    r_main_title.font.size = Pt(17)
    r_main_title.bold = True
    r_main_title.font.color.rgb = RGBColor(192, 0, 0)
    
    # Metadata table
    tbl_meta = doc.add_table(rows=5, cols=2)
    tbl_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_meta.autofit = False
    tbl_meta.columns[0].width = Inches(2.6)
    tbl_meta.columns[1].width = Inches(3.6)
    
    meta_info = [
        ("Sinh viên thực hiện:", "Lê Nhuận Phát      (Mã SV: 24IT197)\nNguyễn Vũ Hải Như (Mã SV: 24IT196)"),
        ("Lớp sinh hoạt:", "24JIT"),
        ("Ngành đào tạo:", "Công nghệ Thông tin"),
        ("Giảng viên hướng dẫn:", "Th.S Nguyễn Thanh Cẩm"),
        ("Học phần:", "Lập trình mạng")
    ]
    for i, (k, v) in enumerate(meta_info):
        r_c1 = tbl_meta.cell(i, 0).paragraphs[0].add_run(k)
        r_c1.bold = True
        r_c1.font.size = Pt(12)
        r_c2 = tbl_meta.cell(i, 1).paragraphs[0].add_run(v)
        r_c2.font.size = Pt(12)
        tbl_meta.cell(i, 0).paragraphs[0].paragraph_format.space_after = Pt(4)
        tbl_meta.cell(i, 1).paragraphs[0].paragraph_format.space_after = Pt(4)
    
    # Location and Date
    p_date = doc.add_paragraph()
    p_date.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_date.paragraph_format.space_before = Pt(80)
    r_d = p_date.add_run("Đà Nẵng, tháng 11 năm 2026")
    r_d.font.size = Pt(13)
    r_d.bold = True
    
    doc.add_page_break()

    # =========================================================================
    # TRANG BÌA PHỤ
    # =========================================================================
    p_sub_school = doc.add_paragraph()
    p_sub_school.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_sub_school.add_run("BỘ GIÁO DỤC VÀ ĐÀO TẠO\nĐẠI HỌC ĐÀ NẴNG\nTRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG VIỆT - HÀN\nKHOA KHOA HỌC MÁY TÍNH\n\n\n")
    r.font.size = Pt(12)
    r.bold = True
    
    p_sub_title = doc.add_paragraph()
    p_sub_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_sub_title.add_run("ĐỒ ÁN MÔN HỌC LẬP TRÌNH MẠNG\n\n")
    r.font.size = Pt(15)
    r.bold = True
    r = p_sub_title.add_run("XÂY DỰNG HỆ THỐNG CHAT ĐA PHƯƠNG TIỆN VÀ ĐA NGÔN NGỮ THEO MÔ HÌNH HYBRID CLIENT-SERVER VÀ P2P KẾT HỢP CƠ SỞ DỮ LIỆU MONGODB CLOUD\n\n\n")
    r.font.size = Pt(16)
    r.bold = True
    r.font.color.rgb = RGBColor(192, 0, 0)
    
    tbl_sub_meta = doc.add_table(rows=2, cols=2)
    tbl_sub_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_sub_meta.columns[0].width = Inches(2.6)
    tbl_sub_meta.columns[1].width = Inches(3.6)
    
    r = tbl_sub_meta.cell(0, 0).paragraphs[0].add_run("Sinh viên thực hiện:")
    r.bold = True
    r.font.size = Pt(12)
    r = tbl_sub_meta.cell(0, 1).paragraphs[0].add_run("Lê Nhuận Phát   - 24IT197\nNguyễn Vũ Hải Như - 24IT196\nLớp: 24JIT")
    r.font.size = Pt(12)
    
    r = tbl_sub_meta.cell(1, 0).paragraphs[0].add_run("Giảng viên hướng dẫn:")
    r.bold = True
    r.font.size = Pt(12)
    r = tbl_sub_meta.cell(1, 1).paragraphs[0].add_run("Th.S Nguyễn Thanh Cẩm")
    r.font.size = Pt(12)
    
    p_date2 = doc.add_paragraph()
    p_date2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_date2.paragraph_format.space_before = Pt(120)
    r = p_date2.add_run("Đà Nẵng, tháng 11 năm 2026")
    r.font.size = Pt(13)
    r.bold = True
    
    doc.add_page_break()

    # =========================================================================
    # NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN
    # =========================================================================
    add_h1("NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("..........................................................................................................................................................")
    add_p("Điểm đánh giá: ....................................... (Bằng chữ: ....................................................................................)")
    
    p_sign = doc.add_paragraph()
    p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign.paragraph_format.space_before = Pt(30)
    r = p_sign.add_run("Đà Nẵng, ngày ...... tháng 11 năm 2026\nGiảng viên hướng dẫn\n\n\n\n\nTh.S Nguyễn Thanh Cẩm")
    r.font.size = Pt(13)
    r.bold = True
    
    doc.add_page_break()

    # =========================================================================
    # LỜI CẢM ƠN
    # =========================================================================
    add_h1("LỜI CẢM ƠN")
    add_p("Lời đầu tiên, chúng em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến Ban Giám hiệu Trường Đại học Công nghệ Thông tin và Truyền thông Việt - Hàn (VKU), Đại học Đà Nẵng, cùng quý thầy cô giáo Khoa Khoa học Máy tính đã tận tình giảng dạy, truyền đạt những kiến thức nền tảng quý báu về lập trình, mạng máy tính và phát triển phần mềm trong suốt quá trình chúng em học tập tại trường.")
    add_p("Đặc biệt, chúng em xin bày tỏ lòng biết ơn sâu sắc đến thầy Th.S Nguyễn Thanh Cẩm – giảng viên trực tiếp hướng dẫn môn học Lập trình mạng. Thầy đã luôn định hướng phương pháp, tận tình chỉ dẫn và đóng góp những nhận xét chuyên môn xác đáng, giúp chúng em tháo gỡ các vướng mắc kỹ thuật về mô hình Socket, xử lý đa luồng, cơ chế P2P cũng như kiến trúc định danh khi IP thay đổi để hoàn thiện đồ án này một cách tốt nhất.")
    add_p("Mặc dù nhóm chúng em đã nỗ lực hết mình để nghiên cứu, thiết kế và hiện thực hóa hệ thống một cách chỉn chu, song đồ án chắc chắn khó tránh khỏi những thiếu sót nhất định do giới hạn về mặt thời gian và kinh nghiệm thực tiễn. Chúng em rất mong nhận được những lời nhận xét, góp ý quý báu từ quý thầy cô để nhóm rút kinh nghiệm và tiếp tục hoàn thiện ứng dụng trong các học phần tiếp theo.")
    add_p("Chúng em xin chân thành cảm ơn!")
    
    p_author = doc.add_paragraph()
    p_author.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_author.paragraph_format.space_before = Pt(20)
    r = p_author.add_run("Sinh viên thực hiện,\nLê Nhuận Phát       Nguyễn Vũ Hải Như")
    r.font.size = Pt(13)
    r.bold = True
    
    doc.add_page_break()

    # =========================================================================
    # DANH MỤC CÁC TỪ VIẾT TẮT
    # =========================================================================
    add_h1("DANH MỤC CÁC TỪ VIẾT TẮT")
    
    abbr_headers = ["Từ viết tắt", "Thuật ngữ tiếng Anh", "Ý nghĩa / Giải thích tiếng Việt"]
    abbr_widths = [1.4, 2.2, 2.6]
    abbr_data = [
        ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
        ["DHCP", "Dynamic Host Configuration Protocol", "Giao thức cấu hình máy chủ động (cấp phát IP tự động)"],
        ["GUI", "Graphical User Interface", "Giao diện người dùng đồ họa"],
        ["HTTP", "Hypertext Transfer Protocol", "Giao thức truyền tải siêu văn bản"],
        ["IP", "Internet Protocol", "Giao thức mạng Internet"],
        ["JSON", "JavaScript Object Notation", "Định dạng trao đổi dữ liệu có cấu trúc dạng chuỗi"],
        ["LAN", "Local Area Network", "Mạng cục bộ kết nối các thiết bị trong phạm vi hẹp"],
        ["NoSQL", "Not Only SQL", "Hệ cơ sở dữ liệu phi quan hệ, lưu trữ dạng tài liệu (BSON/JSON)"],
        ["OSI", "Open Systems Interconnection", "Mô hình tham chiếu kết nối các hệ thống mở 7 tầng"],
        ["P2P", "Peer-to-Peer", "Mô hình mạng ngang hàng, các nút có vai trò bình đẳng"],
        ["PCM", "Pulse Code Modulation", "Điều chế mã xung – định dạng biểu diễn âm thanh số nguyên bản"],
        ["RBAC", "Role-Based Access Control", "Hệ thống kiểm soát truy cập và phân quyền dựa trên vai trò"],
        ["RTT", "Round-Trip Time", "Thời gian trễ khứ hồi của gói tin qua môi trường mạng"],
        ["TCP", "Transmission Control Protocol", "Giao thức điều khiển truyền vận hướng kết nối, tin cậy"],
        ["UDP", "User Datagram Protocol", "Giao thức gói dữ liệu người dùng không kết nối, độ trễ thấp"],
        ["UI / UX", "User Interface / User Experience", "Giao diện người dùng và Trải nghiệm người dùng"],
        ["UUID", "Universally Unique Identifier", "Chuỗi định danh duy nhất toàn cầu"],
        ["WAV", "Waveform Audio File Format", "Định dạng tệp âm thanh tiêu chuẩn không nén"]
    ]
    tbl_abbr = doc.add_table(rows=1, cols=3)
    format_table(tbl_abbr, abbr_widths, abbr_headers, abbr_data, align_cols={0: WD_ALIGN_PARAGRAPH.CENTER})
    
    doc.add_page_break()

    # =========================================================================
    # DANH MỤC HÌNH VẼ VÀ BẢNG BIỂU
    # =========================================================================
    add_h1("DANH MỤC HÌNH VẼ VÀ BẢNG BIỂU")
    add_p("Danh mục các bảng biểu trong báo cáo:", bold_prefix="1. Danh mục bảng biểu\n")
    add_bullet("Bảng 1.1: So sánh đặc tính kỹ thuật giữa hai giao thức TCP và UDP.")
    add_bullet("Bảng 2.1: Bảng đặc tả các giao thức thông điệp Socket P2P giữa hai Client.")
    add_bullet("Bảng 2.2: Bảng đặc tả giao thức trao đổi giữa Client và Central Directory Server.")
    add_bullet("Bảng 2.3: Bảng cấu trúc Document người dùng trong Collection users (MongoDB).")
    add_bullet("Bảng 2.4: Bảng cấu trúc Document tin nhắn trong Collection messages (MongoDB).")
    add_bullet("Bảng 2.5: Bảng phân quyền thao tác người dùng (RBAC Matrix).")
    add_bullet("Bảng 3.1: Bảng tổng hợp môi trường công nghệ và các thư viện phụ thuộc.")
    add_bullet("Bảng 3.2: Bảng kết quả thực thi bộ kiểm thử tự động JUnit 5.")
    
    add_p("Danh mục các hình vẽ và sơ đồ kiến trúc:", bold_prefix="\n2. Danh mục hình vẽ\n")
    add_bullet("Hình 1.1: Mô hình tham chiếu 7 tầng OSI và mô hình 4 tầng TCP/IP tương ứng.")
    add_bullet("Hình 1.2: Quá trình bắt tay 3 bước (Three-way handshake) thiết lập phiên truyền TCP.")
    add_bullet("Hình 2.1: Kiến trúc tổng thể Hybrid P2P kết hợp Central Directory Server.")
    add_bullet("Hình 2.2: Cơ chế định danh và cập nhật IP động của người dùng trong CSDL MongoDB.")
    add_bullet("Hình 2.3: Sơ đồ luồng đăng nhập Client và đồng bộ danh sách người dùng Online.")
    add_bullet("Hình 2.4: Sơ đồ tuần tự quá trình gửi tin nhắn văn bản và dịch tự động thời gian thực.")
    add_bullet("Hình 2.5: Sơ đồ tuần tự quá trình truyền ảnh/video P2P và hiển thị trực tiếp.")
    add_bullet("Hình 2.6: Sơ đồ tuần tự ghi âm giọng nói và phát lại audio trên giao diện chat.")
    add_bullet("Hình 3.1: Giao diện bảng điều khiển quản trị Central Server.")
    add_bullet("Hình 3.2: Giao diện đăng nhập Client và định danh tài khoản.")
    add_bullet("Hình 3.3: Giao diện chat chính với bong bóng tin nhắn dịch thuật tự động.")
    add_bullet("Hình 3.4: Bảng chọn Emoji Picker tích hợp trên thanh công cụ chat.")
    add_bullet("Hình 3.5: Cửa sổ xem ảnh phóng to (Image Zoom Viewer).")
    add_bullet("Hình 3.6: Trình phát video tích hợp bằng JavaFX Media.")
    add_bullet("Hình 3.7: Hộp thoại cài đặt cấu hình ngôn ngữ và quyền riêng tư vị trí.")
    
    doc.add_page_break()

    # =========================================================================
    # MỞ ĐẦU
    # =========================================================================
    add_h1("MỞ ĐẦU")
    
    add_h2("1. Lý do chọn đề tài")
    add_p("Trong kỷ nguyên số hóa hiện đại, các ứng dụng nhắn tin và trao đổi thông tin thời gian thực (Real-time Instant Messaging) đã trở thành một phần thiết yếu trong học tập, nghiên cứu và làm việc cộng tác. Sự phổ biến của các nền tảng lớn như Telegram, Zalo, Discord hay Slack đã chứng minh tầm quan trọng của việc giao tiếp tức thời kèm theo các tệp tin đa phương tiện chất lượng cao.")
    add_p("Tuy nhiên, đa số các ứng dụng thương mại hiện nay đều hoạt động theo mô hình tập trung hoàn toàn (Centralized Server Model): toàn bộ tin nhắn văn bản, hình ảnh, video và tệp tin đều phải tải lên cụm máy chủ trung gian rồi mới chuyển tiếp đến người nhận. Mô hình này đặt ra nhiều thách thức lớn:")
    add_bullet("Gánh nặng băng thông và chi phí lưu trữ: Khi người dùng trao đổi các tệp đa phương tiện dung lượng lớn như hình ảnh độ phân giải cao hoặc video, máy chủ trung tâm sẽ nhanh chóng bị nghẽn mạng (bottleneck) và tiêu tốn chi phí máy chủ khổng lồ.")
    add_bullet("Vấn đề quyền riêng tư và an toàn dữ liệu: Dữ liệu nhạy cảm đi qua máy chủ của bên thứ ba dễ đối mặt với rủi ro rò rỉ hoặc bị khai thác trái phép.")
    add_bullet("Rào cản ngôn ngữ trong giao tiếp toàn cầu: Trong môi trường học thuật và làm việc đa quốc gia, người dùng thường xuyên phải chuyển đổi qua lại giữa ứng dụng chat và công cụ dịch thuật bên ngoài, gây gián đoạn mạch làm việc.")
    add_p("Nhằm giải quyết triệt để các vấn đề nêu trên, đề tài \"Xây dựng hệ thống Chat đa phương tiện và đa ngôn ngữ theo mô hình Hybrid Client-Server và P2P kết hợp cơ sở dữ liệu MongoDB Cloud\" được lựa chọn và triển khai. Bằng việc kết hợp hài hòa giữa Server định danh trung tâm (Central Directory Server) với mạng ngang hàng trực tiếp (P2P Direct Socket), hệ thống vừa đảm bảo khả năng quản trị, giám sát và lưu vết lịch sử, vừa tối ưu hóa tối đa tốc độ truyền dữ liệu đa phương tiện giữa các người dùng mà không làm nghẽn máy chủ.")

    add_h2("2. Mục tiêu của đề tài")
    add_p("Đề tài hướng tới việc nghiên cứu, làm chủ công nghệ lập trình mạng hướng Socket trong Java và hoàn thiện một sản phẩm ứng dụng chat máy tính hoàn chỉnh với các mục tiêu cụ thể sau:")
    add_bullet("Làm chủ giao thức mạng tầng giao vận: Vận dụng nhuần nhuyễn giao thức TCP (ServerSocket, Socket) để truyền dữ liệu tin cậy, phân tách đúng ranh giới thông điệp trên luồng byte (byte stream framing), và ứng dụng đa luồng (Multithreading) xử lý đồng thời nhiều kết nối.")
    add_bullet("Xây dựng kiến trúc Hybrid hiệu năng cao: Thiết kế Central Directory Server để theo dõi trạng thái Online/Offline, định tuyến kết nối, quản lý phân quyền; kết hợp cơ chế P2P để hai Client truyền trực tiếp văn bản, hình ảnh, video, tệp tin và âm thanh ghi âm.")
    add_bullet("Giải quyết triệt để bài toán biến động IP mạng: Thiết kế mô hình định danh người dùng độc lập với địa chỉ IP động (Dynamic IP / DHCP) bằng việc lưu trữ Persistent Identity trên MongoDB Cloud, đảm bảo người dùng đổi mạng Wi-Fi hoặc đổi IP vẫn giữ nguyên lịch sử trò chuyện và quyền hạn.")
    add_bullet("Tích hợp công nghệ nhận diện vị trí & dịch thuật thời gian thực: Tự động phát hiện vị trí địa lý xấp xỉ qua IP (IP Geolocation) kèm cờ quốc gia; tự động phát hiện ngôn ngữ nguồn và dịch thuật tin nhắn ngay dưới bong bóng chat bằng cơ chế bất đồng bộ (Non-blocking) không gây trễ giao tiếp.")
    add_bullet("Xây dựng trải nghiệm người dùng hiện đại: Hỗ trợ gửi và xem ảnh trực tiếp (không cần tải thủ công), phát video tích hợp, ghi âm giọng nói chất lượng cao (PCM sang WAV), bảng chọn hơn 100 biểu tượng cảm xúc (Emoji Picker) và phân quyền chặt chẽ (Admin, Moderator, User).")

    add_h2("3. Đối tượng và phạm vi nghiên cứu")
    add_p("Đối tượng nghiên cứu của đồ án bao gồm:", bold_prefix="3.1 Đối tượng nghiên cứu:\n")
    add_bullet("Các nguyên lý lập trình mạng trong Java: cơ chế Socket TCP, ServerSocket, DataInputStream, DataOutputStream.")
    add_bullet("Mô hình kiến trúc mạng Client-Server, Peer-to-Peer (P2P) và mô hình tích hợp lai Hybrid.")
    add_bullet("Cơ chế phân giải vị trí qua giao thức HTTP REST API và dịch thuật ngôn ngữ tự động.")
    add_bullet("Xử lý luồng âm thanh microphone với thư viện javax.sound.sampled và giải mã video với JavaFX Media.")
    add_bullet("Hệ quản trị cơ sở dữ liệu phi quan hệ MongoDB Cloud Atlas và cơ chế đánh chỉ mục (Indexing).")

    add_p("Phạm vi triển khai của đồ án:", bold_prefix="3.2 Phạm vi triển khai:\n")
    add_bullet("Hệ thống hoạt động trên môi trường mạng máy tính (mạng LAN phòng thực hành, mạng Wi-Fi nội bộ hoặc mô phỏng đa tiến trình trên máy cục bộ).")
    add_bullet("Giao diện người dùng đồ họa được xây dựng hoàn toàn bằng JavaFX 22 hiện đại, hỗ trợ bảng màu tối Catppuccin Mocha.")
    add_bullet("Cơ sở dữ liệu lưu trữ lịch sử được triển khai trên đám mây MongoDB Cloud Atlas, kèm cơ chế tự động chuyển sang lưu trữ cục bộ (Local JSON Fallback) khi mất mạng để đảm bảo ứng dụng không bao giờ bị dừng đột ngột.")

    add_h2("4. Phương pháp nghiên cứu")
    add_p("Đồ án áp dụng kết hợp các phương pháp nghiên cứu khoa học và kỹ thuật phần mềm:")
    add_bullet("Phương pháp nghiên cứu lý thuyết: Nghiên cứu các tài liệu tiêu chuẩn RFC (RFC 9293 về TCP, RFC 768 về UDP, RFC 8259 về JSON), giáo trình Lập trình mạng của Khoa Khoa học Máy tính và tài liệu chính thức từ Oracle, MongoDB.")
    add_bullet("Phương pháp phân tích và thiết kế hệ thống: Phân tích yêu cầu nghiệp vụ chat đa phương tiện, thiết kế sơ đồ ca sử dụng (Use Case), sơ đồ tuần tự (Sequence Diagram), thiết kế lược đồ Document cho MongoDB và định nghĩa chuẩn thông điệp truyền thông.")
    add_bullet("Phương pháp thực nghiệm và kiểm thử: Cài đặt từng mô-đun chức năng, viết các kịch bản kiểm thử đơn vị tự động (JUnit 5) với 9 bài kiểm thử bao phủ toàn diện từ mã hóa emoji, lưu trữ CSDL, giải mã vị trí đến dịch thuật thời gian thực.")

    doc.add_page_break()

    # =========================================================================
    # CHƯƠNG 1. CƠ SỞ LÝ THUYẾT
    # =========================================================================
    add_h1("CHƯƠNG 1. CƠ SỞ LÝ THUYẾT")
    
    add_h2("1.1 Khái niệm và mục đích của lập trình mạng")
    add_p("Lập trình mạng (Network Programming) là việc xây dựng các chương trình máy tính có khả năng giao tiếp, trao đổi dữ liệu với nhau thông qua môi trường mạng máy tính dựa trên một bộ quy tắc và giao thức chung (Protocol). Thay vì chỉ xử lý thông tin nội bộ trong một tiến trình độc lập trên một máy tính cục bộ, ứng dụng mạng cho phép liên kết nhiều thiết bị phân tán về mặt địa lý, tạo thành các hệ thống phân tán mạnh mẽ.")
    add_p("Mục đích cốt lõi của lập trình mạng bao gồm:")
    add_bullet("Trao đổi dữ liệu và chia sẻ tài nguyên: Cho phép các tiến trình gửi nhận tin nhắn văn bản, tệp tin nhị phân, dữ liệu âm thanh, hình ảnh và video giữa các máy tính khác nhau trong mạng nội bộ hoặc qua Internet.")
    add_bullet("Tăng cường khả năng mở rộng: Phân chia các tác vụ tính toán, lưu trữ và định tuyến giữa các nút mạng nhằm giảm thiểu tình trạng quá tải cục bộ.")
    add_bullet("Đáp ứng tương tác thời gian thực: Cung cấp nền tảng cho các ứng dụng hội thoại trực tuyến, trò chơi trực tuyến nhiều người chơi, cuộc họp video trực tuyến và các hệ thống giám sát phân tán.")

    add_h2("1.2 Mô hình phân tầng mạng (OSI và TCP/IP)")
    add_p("Để chuẩn hóa quá trình giao tiếp phức tạp giữa các thiết bị mạng có kiến trúc phần cứng và hệ điều hành khác nhau, các tổ chức tiêu chuẩn quốc tế đã đưa ra hai mô hình phân tầng kinh điển: Mô hình 7 tầng OSI và Mô hình 4 tầng TCP/IP.")
    
    add_h3("1.2.1 Mô hình tham chiếu 7 tầng OSI")
    add_p("Mô hình OSI (Open Systems Interconnection) do Tổ chức Tiêu chuẩn Quốc tế (ISO) đề xuất, phân chia quá trình truyền thông mạng thành 7 tầng với các nhiệm vụ riêng biệt:")
    add_bullet("Tầng 1 - Vật lý (Physical Layer): Truyền chuỗi bit thô (0 và 1) qua môi trường vật lý (cáp đồng, cáp quang, sóng vô tuyến).")
    add_bullet("Tầng 2 - Liên kết dữ liệu (Data Link Layer): Đóng gói dữ liệu thành các Frame, kiểm soát truy cập đường truyền (MAC) và phát hiện lỗi ở cấp độ liên kết.")
    add_bullet("Tầng 3 - Mạng (Network Layer): Định tuyến gói tin (Packet Routing) và đánh địa chỉ logic thông qua giao thức IP (IPv4, IPv6).")
    add_bullet("Tầng 4 - Giao vận (Transport Layer): Cung cấp dịch vụ truyền dữ liệu giữa các tiến trình đầu cuối (End-to-End) với hai giao thức cốt lõi là TCP và UDP.")
    add_bullet("Tầng 5 - Phiên (Session Layer): Thiết lập, duy trì và đồng bộ hóa các phiên hội thoại giữa các ứng dụng.")
    add_bullet("Tầng 6 - Trình diễn (Presentation Layer): Mã hóa, giải mã, nén dữ liệu và chuyển đổi định dạng (ví dụ: chuyển đổi UTF-8, mã hóa Base64, mã hóa nén ảnh).")
    add_bullet("Tầng 7 - Ứng dụng (Application Layer): Giao diện trực tiếp với người dùng và các tiến trình ứng dụng (HTTP, FTP, SMTP, DNS).")

    add_h3("1.2.2 Mô hình 4 tầng TCP/IP và liên hệ với dự án")
    add_p("Khác với mô hình lý thuyết OSI, mô hình TCP/IP là kiến trúc thực tiễn đang vận hành toàn bộ mạng Internet toàn cầu ngày nay. Mô hình gồm 4 tầng tích hợp:")
    add_bullet("Tầng Network Interface: Tương ứng với tầng Vật lý và Liên kết dữ liệu của OSI, chịu trách nhiệm truyền dữ liệu qua card mạng (NIC) và Switch/Router.")
    add_bullet("Tầng Internet: Sử dụng giao thức IP để đánh địa chỉ và định tuyến các gói tin qua các mạng con.")
    add_bullet("Tầng Transport (Giao vận): Dự án sử dụng trực tiếp TCP (Transmission Control Protocol) để xây dựng kết nối Socket tin cậy tuyệt đối giữa Client và Server cũng như giữa Client và Client.")
    add_bullet("Tầng Application (Ứng dụng): Ứng dụng tự xây dựng giao thức thông điệp trao đổi dữ liệu có cấu trúc (Custom Framing Protocol) dựa trên DataInputStream/DataOutputStream và định dạng JSON.")

    add_h2("1.3 Các mô hình kiến trúc mạng máy tính")
    add_h3("1.3.1 Mô hình Client - Server truyền thống")
    add_p("Trong mô hình Khách - Chủ (Client-Server), vai trò của các nút mạng được phân định rạch ròi. Máy chủ (Server) là nút có cấu hình mạnh, sở hữu địa chỉ IP/cổng cố định, luôn ở trạng thái lắng nghe và phục vụ các yêu cầu từ nhiều máy khách (Client). Ưu điểm của mô hình là dễ quản lý tập trung tài khoản, bảo mật và đồng bộ hóa dữ liệu. Nhược điểm lớn là máy chủ trở thành điểm nghẽn cổ chai (Bottleneck) và điểm hỏng đơn (Single Point of Failure) khi lưu lượng dữ liệu truyền tệp đa phương tiện quá lớn.")

    add_h3("1.3.2 Mô hình mạng ngang hàng Peer-to-Peer (P2P)")
    add_p("Mô hình P2P xóa bỏ ranh giới máy chủ trung tâm. Mỗi nút mạng (Peer) vừa đóng vai trò là máy khách (khi cần yêu cầu dữ liệu), vừa đóng vai trò là máy chủ (khi cung cấp dữ liệu cho nút khác). Dữ liệu được truyền trực tiếp từ máy nguồn sang máy đích qua đường truyền ngắn nhất trong mạng. Ưu điểm là giảm tải tối đa cho máy chủ và tốc độ truyền tệp rất cao. Nhược điểm là việc tìm kiếm nút mạng (Node Discovery) và kiểm soát trạng thái trực tuyến của các nút gặp nhiều khó khăn nếu không có sự điều phối ban đầu.")

    add_h3("1.3.3 Mô hình lai (Hybrid P2P Architecture) được đề tài áp dụng")
    add_p("Nhận thấy ưu và nhược điểm của hai mô hình trên, đồ án đã nghiên cứu và lựa chọn triển khai **Mô hình kiến trúc Lai (Hybrid Client-Server & P2P)**. Đây chính là kiến trúc hiện đại được các hệ thống nhắn tin quy mô lớn như Skype, BitTorrent và WebRTC áp dụng:")
    add_bullet("Central Directory Server (Máy chủ danh bạ trung tâm): Chỉ chịu trách nhiệm quản lý đăng nhập, theo dõi trạng thái Online/Offline, lưu vết nhật ký và cung cấp địa chỉ IP:Port của các Client cho nhau.")
    add_bullet("P2P Communication (Giao tiếp ngang hàng trực tiếp): Khi hai Client đã biết địa chỉ của nhau thông qua Server, toàn bộ các luồng dữ liệu nặng như tin nhắn văn bản, hình ảnh, video, tệp tin và giọng nói ghi âm sẽ được truyền thẳng từ Client này sang Client kia qua Socket TCP trực tiếp. Máy chủ hoàn toàn không bị quá tải lưu lượng.")

    add_h2("1.4 Giao thức tầng giao vận: TCP và UDP")
    add_p("Tại tầng giao vận của mô hình mạng, hai giao thức quan trọng nhất là TCP và UDP với các đặc tính kỹ thuật đối lập nhau:")
    
    tcp_udp_headers = ["Đặc tính kỹ thuật", "Giao thức TCP (RFC 9293)", "Giao thức UDP (RFC 768)"]
    tcp_udp_widths = [1.8, 2.2, 2.2]
    tcp_udp_data = [
        ["Cơ chế kết nối", "Hướng kết nối (Connection-oriented), bắt tay 3 bước", "Không kết nối (Connectionless), gửi trực tiếp datagram"],
        ["Độ tin cậy dữ liệu", "Tuyệt đối tin cậy, có xác nhận ACK, tự động truyền lại gói mất", "Không đảm bảo tin cậy, gói tin có thể mất hoặc trùng lặp"],
        ["Thứ tự gói tin", "Đảm bảo đúng thứ tự ban đầu nhờ số Sequence Number", "Không đảm bảo thứ tự, gói đến đích độc lập"],
        ["Kiểm soát luồng & tắc nghẽn", "Có cơ chế Flow Control (Sliding Window) & Congestion Control", "Không có kiểm soát luồng, gửi dữ liệu tối đa theo đường truyền"],
        ["Kích thước Header", "Tối thiểu 20 bytes", "Cố định 8 bytes"],
        ["Ứng dụng trong đồ án", "Dùng cho toàn bộ kênh truyền tin nhắn, file, ảnh, video, âm thanh", "Dùng cho truyền tín hiệu video call độ trễ thấp"]
    ]
    tbl_tcp_udp = doc.add_table(rows=1, cols=3)
    format_table(tbl_tcp_udp, tcp_udp_widths, tcp_udp_headers, tcp_udp_data, align_cols={0: WD_ALIGN_PARAGRAPH.CENTER})
    
    add_p("\nDo đặc thù của ứng dụng nhắn tin đòi hỏi tính toàn vẹn tuyệt đối của văn bản, tệp tin ảnh và âm thanh (không được mất mát bất kỳ byte nào), toàn bộ hệ thống lõi nhắn tin P2P và giao tiếp Server của đề tài được xây dựng trên nền tảng **giao thức TCP**.")

    add_h2("1.5 Lập trình Socket trong Java và cơ chế đa luồng")
    add_p("Java cung cấp gói thư viện mạng `java.net` với hai lớp lập trình socket hướng kết nối chính:")
    add_bullet("ServerSocket: Được máy chủ (hoặc Client ở vai trò P2P Listener) sử dụng để liên kết (bind) với một cổng mạng cụ thể và gọi hàm `accept()` chặn luồng (blocking) chờ kết nối đến từ các máy khác.")
    add_bullet("Socket: Điểm cuối (endpoint) đại diện cho kết nối hai chiều giữa hai tiến trình. Dữ liệu được đọc qua `InputStream` và ghi qua `OutputStream`.")
    add_p("Để truyền các kiểu dữ liệu có cấu trúc cao hơn byte thô, dự án sử dụng `DataInputStream` và `DataOutputStream` với các phương thức chuẩn hóa như `readUTF()`, `writeUTF()`, `readLong()`, `writeLong()`. Cơ chế này cho phép bên gửi truyền tên lệnh (Header) và độ dài dữ liệu trước, giúp bên nhận đọc đúng số lượng byte mà không xảy ra hiện tượng dính gói hay phân mảnh gói tin.")
    add_p("Cơ chế đa luồng (Multithreading): Khi một kết nối TCP được chấp nhận bởi `accept()`, một luồng thực thi mới (Thread) được khởi tạo độc lập để phục vụ riêng cho kết nối đó. Luồng chính tiếp tục quay lại vòng lặp lắng nghe, đảm bảo hệ thống có thể phục vụ đồng thời hàng trăm người dùng kết nối cùng lúc mà không bị treo giao diện.")

    add_h2("1.6 Công nghệ cơ sở dữ liệu NoSQL và MongoDB Cloud Atlas")
    add_p("MongoDB là hệ quản trị cơ sở dữ liệu phi quan hệ (NoSQL) mã nguồn mở hàng đầu thế giới, lưu trữ dữ liệu dưới dạng tài liệu (Document) có cấu trúc linh hoạt BSON (Binary JSON). Khác với các hệ RDBMS truyền thống (như MySQL, PostgreSQL) đòi hỏi lược đồ bảng cứng nhắc và các phép JOIN phức tạp, MongoDB sở hữu các ưu điểm vượt trội cho bài toán ứng dụng chat:")
    add_bullet("Lược đồ linh hoạt (Schema-less): Cho phép một bản ghi tin nhắn có thể chứa các trường động tùy thuộc vào loại tin nhắn (ví dụ: tin nhắn TEXT có trường `translatedText`, tin nhắn IMAGE có trường `mediaData` và `fileSize`, tin nhắn VOICE có thêm trường `durationSec`).")
    add_bullet("Hiệu năng ghi và đọc cực cao: Cơ chế đánh chỉ mục (Index) trên các trường `username`, cặp `(sender, receiver, timestamp)` giúp các truy vấn tìm kiếm lịch sử chat giữa hai người thực thi trong thời gian tính bằng mili-giây.")
    add_bullet("Khả năng lưu trữ đám mây toàn cầu: Với dịch vụ MongoDB Atlas, cơ sở dữ liệu được triển khai trên cụm máy chủ điện toán đám mây với cơ chế tự động sao lưu, dự phòng cụm (Replica Set) và mở rộng linh hoạt.")

    doc.add_page_break()

    # =========================================================================
    # CHƯƠNG 2. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG
    # =========================================================================
    add_h1("CHƯƠNG 2. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG")
    
    add_h2("2.1 Phân tích yêu cầu bài toán")
    add_p("Hệ thống đặt ra mục tiêu xây dựng một ứng dụng trò chuyện đa phương tiện hiện đại với đầy đủ các nghiệp vụ thực tế:")
    add_bullet("Quản trị người dùng & Phân quyền: Cung cấp cơ chế phân quyền 3 cấp (ADMIN, MODERATOR, USER). Admin có toàn quyền quản trị, gán quyền cho người khác hoặc kick người dùng vi phạm khỏi hệ thống.")
    add_bullet("Nhận diện vị trí địa lý & Quyền riêng tư: Tự động phân giải vị trí xấp xỉ của người dùng dựa trên IP công khai, hiển thị cờ quốc gia và thành phố. Cho phép người dùng tùy chọn ẩn vị trí để bảo vệ quyền riêng tư.")
    add_bullet("Trò chuyện văn bản đa ngôn ngữ thời gian thực: Giữ nguyên nội dung gốc, tự động phát hiện ngôn ngữ nguồn và dịch sang ngôn ngữ đích của người nhận ngay bên dưới bong bóng chat. Hỗ trợ hơn 15 ngôn ngữ phổ biến trên thế giới.")
    add_bullet("Hỗ trợ đa phương tiện hoàn chỉnh: Gửi và xem ảnh trực tiếp (inline image) không cần tải về; gửi và phát video trực tiếp qua trình phát tích hợp; thu âm giọng nói trực tiếp từ microphone và phát lại; bảng chọn biểu tượng cảm xúc (Emoji Picker).")
    add_bullet("Lưu trữ lịch sử bền vững độc lập với IP: Lưu trữ toàn bộ hội thoại trên MongoDB Cloud, đảm bảo khi địa chỉ IP của các máy thay đổi thì dữ liệu lịch sử vẫn không bị mất.")

    add_h2("2.2 Kiến trúc tổng thể hệ thống (Mô hình Hybrid)")
    add_p("Hệ thống được thiết kế theo mô hình lai Hybrid gồm 3 thành phần chính:")
    add_bullet("Central Directory Server: Đóng vai trò là máy chủ quản lý danh mục và điều phối trung tâm. Chạy trên cổng mặc định 9999. Khi Client khởi động, nó gửi bản tin đăng ký (REGISTER_V2) lên Server để báo danh username, port P2P đang mở và vị trí địa lý. Server lưu trạng thái vào CSDL và phát sóng (broadcast) danh sách người dùng online kèm quyền hạn cho tất cả các máy khách.")
    add_bullet("Client P2P Listener & Engine: Mỗi Client tự mở một ServerSocket trên cổng riêng (ví dụ 8001, 8002) chạy ngầm để đón nhận các kết nối trực tiếp từ bạn chat. Khi gửi tin nhắn hoặc file, Client mở Socket trực tiếp đến IP và P2P Port của đối phương mà không thông qua Server trung gian.")
    add_bullet("MongoDB Cloud Atlas Database: Lưu trữ tập trung tài khoản, vai trò và toàn bộ lịch sử tin nhắn đa phương tiện. Server và Client đồng bộ dữ liệu với CSDL đám mây thông qua giao thức chuẩn MongoDB Wire Protocol có xác thực bảo mật.")

    add_callout(doc, 
        "Kiến trúc Hybrid kết hợp P2P giúp giải phóng hoàn toàn gánh nặng lưu lượng đa phương tiện khỏi Server trung tâm. Server chỉ truyền tải các gói tin điều khiển kích thước vài trăm bytes, trong khi các tệp ảnh và video dung lượng hàng chục Megabytes được chuyển trực tiếp giữa hai máy khách với tốc độ mạng LAN tối đa.",
        title="Ý nghĩa kiến trúc Hybrid")

    add_h2("2.3 Giải pháp giải quyết bài toán: IP mạng thay đổi và định danh trong CSDL")
    add_p("Một trong những thách thức lớn nhất của lập trình mạng P2P trong môi trường mạng thực tế là **sự biến động liên tục của địa chỉ IP (Dynamic IP / DHCP)**. Khi người dùng di chuyển máy tính, đổi từ mạng Wi-Fi này sang Wi-Fi khác, hoặc modem cấp lại địa chỉ mới, IP của máy sẽ bị thay đổi hoàn toàn.")
    add_p("Nếu hệ thống dùng địa chỉ IP làm khóa chính để lưu lịch sử, toàn bộ tin nhắn cũ sẽ bị gán nhầm sang thiết bị khác hoặc biến mất hoàn toàn. Để giải quyết triệt để vấn đề này, nhóm đã xây dựng cơ chế **Tách biệt giữa Định danh Người dùng (Persistent Identity) và Địa chỉ Định tuyến Tạm thời (Ephemeral Routing Address)**:")
    add_bullet("Khóa định danh vĩnh viễn (Persistent Key): Người dùng được định danh duy nhất bởi thuộc tính `username` trong Collection `users` của MongoDB. Khóa này là cố định và duy nhất toàn hệ thống.")
    add_bullet("Thuộc tính mạng động (Dynamic Network Attributes): Các thông tin mạng gồm `currentIP`, `currentPort` và `lastSeen` chỉ được xem là các trạng thái phiên tạm thời.")
    add_bullet("Quy trình cập nhật tự động khi đổi IP: Mỗi khi người dùng đăng nhập từ bất kỳ mạng nào, Central Server tiếp nhận gói đăng ký, tự động trích xuất địa chỉ IP thực tế từ Socket đang kết nối (`socket.getInetAddress().getHostAddress()`) và thực hiện câu lệnh Update trường `currentIP` của username đó trong MongoDB:")
    add_p("```java\nusersCol.updateOne(Filters.eq(\"username\", username),\n    Updates.combine(\n        Updates.set(\"currentIP\", clientIP),\n        Updates.set(\"currentPort\", p2pPort),\n        Updates.set(\"status\", \"ONLINE\"),\n        Updates.set(\"lastSeen\", Instant.now().toString())\n    )\n);\n```")
    add_p("Khi người dùng A mở khung chat với người dùng B, ứng dụng truy vấn CSDL MongoDB dựa trên tên định danh của hai người dùng:")
    add_p("```json\n{\n  \"$or\": [\n    { \"sender\": \"UserA\", \"receiver\": \"UserB\" },\n    { \"sender\": \"UserB\", \"receiver\": \"UserA\" }\n  ]\n}\n```")
    add_p("Nhờ cơ chế này, dù User A hay User B có thay đổi địa chỉ IP bao nhiêu lần, toàn bộ lịch sử tin nhắn văn bản, bản dịch, ảnh, video và ghi âm trong quá khứ vẫn được nạp lại đầy đủ và chính xác 100%.")

    add_h2("2.4 Thiết kế cơ sở dữ liệu MongoDB Cloud")
    add_p("Cơ sở dữ liệu của hệ thống được đặt tên là `chatapp_db`, bao gồm 3 Collection chính:")
    
    add_h3("2.4.1 Collection `users` - Quản lý người dùng và vai trò")
    user_col_headers = ["Tên trường (Field)", "Kiểu dữ liệu", "Ràng buộc / Index", "Mô tả ý nghĩa nghiệp vụ"]
    user_col_widths = [1.4, 1.2, 1.5, 2.1]
    user_col_data = [
        ["_id", "ObjectId", "Primary Key", "Mã định danh bản ghi tự sinh của MongoDB"],
        ["username", "String", "Unique Index", "Tên tài khoản người dùng duy nhất toàn hệ thống"],
        ["role", "String", "Index", "Vai trò phân quyền: ADMIN, MODERATOR hoặc USER"],
        ["location", "String", "None", "Vị trí địa lý hiển thị (ví dụ: 🇻🇳 Da Nang, Vietnam)"],
        ["currentIP", "String", "None", "Địa chỉ IP kết nối hiện tại của người dùng"],
        ["currentPort", "Integer", "None", "Cổng P2P lắng nghe dữ liệu trực tiếp"],
        ["status", "String", "None", "Trạng thái hoạt động: ONLINE hoặc OFFLINE"],
        ["createdAt", "String / ISO", "None", "Thời điểm tài khoản được khởi tạo lần đầu"],
        ["lastSeen", "String / ISO", "None", "Thời điểm hoạt động gần nhất của người dùng"]
    ]
    tbl_user_col = doc.add_table(rows=1, cols=4)
    format_table(tbl_user_col, user_col_widths, user_col_headers, user_col_data)

    add_h3("2.4.2 Collection `messages` - Lưu vết lịch sử tin nhắn đa phương tiện")
    msg_col_headers = ["Tên trường (Field)", "Kiểu dữ liệu", "Chỉ mục (Index)", "Mô tả ý nghĩa nghiệp vụ"]
    msg_col_widths = [1.4, 1.2, 1.5, 2.1]
    msg_col_data = [
        ["_id", "ObjectId", "Primary Key", "Mã định danh duy nhất của tin nhắn"],
        ["sender", "String", "Compound Index", "Tên người dùng gửi tin nhắn"],
        ["receiver", "String", "Compound Index", "Tên người dùng nhận tin nhắn"],
        ["type", "String", "None", "Loại tin: TEXT, IMAGE, VIDEO, VOICE, FILE"],
        ["content", "String", "None", "Nội dung văn bản hoặc tên tệp tin đa phương tiện"],
        ["fileName", "String", "None", "Tên tệp tin đính kèm (ảnh, video, ghi âm)"],
        ["fileSize", "Long", "None", "Dung lượng tệp tính theo đơn vị bytes"],
        ["mediaData", "String", "None", "Đường dẫn tệp cục bộ hoặc dữ liệu tóm tắt"],
        ["timestamp", "String / ISO", "Compound Index", "Thời điểm gửi tin nhắn"],
        ["sourceLang", "String", "None", "Mã ngôn ngữ nguồn tự động nhận diện"],
        ["translatedText", "String", "None", "Nội dung bản dịch tương ứng"]
    ]
    tbl_msg_col = doc.add_table(rows=1, cols=4)
    format_table(tbl_msg_col, msg_col_widths, msg_col_headers, msg_col_data)

    add_h3("2.4.3 Collection `conversations` - Quản lý danh sách hội thoại gần nhất")
    add_p("Lưu trữ thông tin tóm tắt của từng cuộc trò chuyện hai chiều gồm mảng `participants` (danh sách 2 người tham gia), `lastMessage` (tin nhắn cuối cùng) và `lastUpdated` để tối ưu hóa việc nạp danh sách gần đây.")

    add_h3("2.4.4 Cơ chế dự phòng chống sập (Graceful Fallback Mode)")
    add_p("Trong trường hợp chưa cấu hình mật khẩu MongoDB hoặc đường truyền Internet gặp sự cố, lớp dịch vụ `MongoDbService` tự động kích hoạt chế độ lưu trữ cục bộ (Local Fallback) vào hai tệp JSON `local_chat_history.json` và `local_users.json`. Nhờ đó, ứng dụng hoàn toàn không bao giờ bị dừng đột ngột (crash), đảm bảo độ sẵn sàng dịch vụ tối đa.")

    add_h2("2.5 Thiết kế giao thức mạng và thông điệp truyền thông")
    add_p("Hệ thống đặc tả giao thức truyền thông nhị phân trên Socket TCP qua hai kênh chính:")
    
    add_h3("2.5.1 Kênh giao tiếp Client - Server (Cổng TCP 9999)")
    cs_headers = ["Lệnh (Command)", "Tham số truyền đi", "Mục đích và hành vi xử lý của Server"]
    cs_widths = [1.5, 2.0, 2.7]
    cs_data = [
        ["REGISTER_V2", "username, p2pPort, location", "Đăng ký Client, cập nhật IP vào MongoDB và phát sóng danh sách online"],
        ["LOG_MSG", "toUser, message", "Ghi nhận log tin nhắn văn bản và lưu vào collection messages"],
        ["LOG_MEDIA", "toUser, type, mediaName, size", "Ghi nhận log gửi đa phương tiện (IMAGE, VIDEO, VOICE) vào CSDL"],
        ["LOG_FILE", "toUser, fileName, fileSize", "Ghi nhận log chuyển tệp tin lớn giữa hai Client"],
        ["ADMIN_KICK", "targetToKick", "Lệnh từ Admin: Server đóng cưỡng bức Socket của user bị kick"],
        ["ADMIN_SET_ROLE", "targetUser, newRole", "Lệnh từ Admin: Cập nhật quyền trong MongoDB và broadcast danh sách mới"],
        ["UPDATE_USER_LIST", "count, list_of_users", "Server gửi danh sách người dùng online xuống cho các Client"]
    ]
    tbl_cs = doc.add_table(rows=1, cols=3)
    format_table(tbl_cs, cs_widths, cs_headers, cs_data, align_cols={0: WD_ALIGN_PARAGRAPH.CENTER})

    add_h3("2.5.2 Kênh giao tiếp ngang hàng trực tiếp Client - Client (P2P Port)")
    p2p_headers = ["Lệnh (Command)", "Cấu trúc dữ liệu gói tin P2P", "Mô tả hành vi xử lý tại Client nhận"]
    p2p_widths = [1.5, 2.1, 2.6]
    p2p_data = [
        ["MSG", "senderName, textMessage", "Nhận tin nhắn văn bản, kích hoạt dịch thuật ngầm và vẽ bong bóng chat"],
        ["IMG", "senderName, fileName, fileSize, byteStream", "Truyền ảnh trực tiếp; bên nhận lưu file và hiển thị ngay lên giao diện"],
        ["VOICE", "senderName, durationSec, fileSize, byteStream", "Truyền tệp ghi âm giọng nói; bên nhận tạo thẻ voice kèm nút Play"],
        ["VIDEO", "senderName, fileName, fileSize, byteStream", "Truyền tệp video; bên nhận tạo thẻ Video kèm nút xem video tích hợp"],
        ["FILE_OFFER", "senderName, fileName, fileSize", "Gửi lời mời nhận tệp tin thông thường kèm dung lượng"],
        ["DOWNLOAD_REQ", "fileName", "Bên nhận gửi yêu cầu tải dữ liệu tệp tin về máy"],
        ["FILE_DATA", "fileName, fileSize, byteStream", "Truyền tải từng khối byte dữ liệu tệp tin kèm thanh tiến trình Progress"]
    ]
    tbl_p2p = doc.add_table(rows=1, cols=3)
    format_table(tbl_p2p, p2p_widths, p2p_headers, p2p_data, align_cols={0: WD_ALIGN_PARAGRAPH.CENTER})

    add_h2("2.6 Thiết kế các phân hệ chức năng chuyên sâu")
    
    add_h3("2.6.1 Phân hệ định vị địa lý (GeoLocationService) và quyền riêng tư")
    add_p("Dịch vụ định vị thực hiện truy vấn bất đồng bộ đến endpoint IP Geolocation thông qua `java.net.http.HttpClient` với thời gian chờ (timeout) 4 giây. Thông tin trả về gồm quốc gia, mã ISO (country code), thành phố, vùng và múi giờ. Hệ thống sử dụng thuật toán dịch chuyển mã Unicode để tự động chuyển mã ISO 2 ký tự thành biểu tượng cờ quốc gia tương ứng (ví dụ: 'V'+'N' chuyển thành emoji 🇻🇳):")
    add_p("```java\nint firstChar = Character.codePointAt(code, 0) - 'A' + 0x1F1E6;\nint secondChar = Character.codePointAt(code, 1) - 'A' + 0x1F1E6;\nreturn new String(Character.toChars(firstChar)) + new String(Character.toChars(secondChar));\n```")
    add_p("Để bảo vệ tối đa quyền riêng tư, hệ thống cung cấp tùy chọn ẩn vị trí (`showLocation = false`) trong Cài đặt. Khi bật tính năng này, vị trí sẽ hiển thị là `🔒 Ẩn vị trí` và IP thực tế hoàn toàn không bao giờ xuất hiện trên giao diện của các bạn chat khác.")

    add_h3("2.6.2 Phân hệ dịch thuật thời gian thực (TranslationService) bất đồng bộ")
    add_p("Phân hệ dịch thuật được thiết kế với tiêu chí **Non-blocking (không làm gián đoạn luồng giao diện và không làm chậm việc gửi nhận tin nhắn)**. Dịch vụ sử dụng một `ThreadPoolExecutor` gồm 4 luồng chạy nền kết hợp `CompletableFuture`. Khi tin nhắn đến, câu gốc được hiển thị ngay lập tức lên màn hình (<1 mili-giây). Quá trình dịch diễn ra song song và tự động cập nhật bản dịch vào bên dưới thông qua `Platform.runLater()` khi hoàn tất.")
    add_p("Hệ thống tích hợp bộ nhớ đệm đa tầng (Memory Cache) qua `ConcurrentHashMap`. Nếu cùng một nội dung được lặp lại, kết quả dịch được trả về tức thì từ bộ nhớ đệm mà không cần gửi truy vấn mạng. Nếu ngôn ngữ nguồn trùng với ngôn ngữ đích, hệ thống tự động ẩn khối dịch để tránh lặp nội dung thừa thãi.")

    add_h3("2.6.3 Phân hệ xử lý đa phương tiện (Ảnh, Video, Ghi âm giọng nói, Emoji)")
    add_bullet("Gửi và xem ảnh trực tiếp: Khi chọn gửi ảnh, luồng dữ liệu byte được truyền trực tiếp qua giao thức `IMG`. Bên nhận nhận tệp, lưu vào thư mục `downloads/images` và tự động gắn vào một `ImageView` với góc bo mềm mại (Clip Rectangle 12px), cho phép nhấp chuột để mở cửa sổ phóng to `MediaViewerDialog`.")
    add_bullet("Gửi và phát video tích hợp: Video được gửi qua lệnh `VIDEO`. Trên bong bóng chat xuất hiện thẻ thông tin video kèm nút `▶ Xem Video`. Cửa sổ phát video sử dụng `javafx.scene.media.MediaPlayer` và `MediaView` có thanh trượt tua thời gian, nút tạm dừng và điều chỉnh âm lượng.")
    add_bullet("Ghi âm giọng nói (AudioRecordService): Sử dụng trực tiếp microphone thông qua `javax.sound.sampled.TargetDataLine`. Âm thanh được lấy mẫu chuẩn 16.000 Hz, 16-bit Mono PCM và đóng gói thành tệp định dạng chuẩn WAV. Người nhận có thể nhấn nút `▶ Phát` để nghe lại âm thanh trực tiếp trên giao diện chat.")
    add_bullet("Bảng chọn Emoji Picker: Hơn 100 biểu tượng cảm xúc thịnh hành được phân chia khoa học trên giao diện Popup nổi, cho phép người dùng chèn biểu cảm nhanh vào vị trí con trỏ chuột.")

    add_h3("2.6.4 Phân hệ phân quyền người dùng (RBAC)")
    add_p("Hệ thống quản lý phân quyền theo 3 vai trò với huy hiệu màu sắc trực quan:")
    add_bullet("👑 ADMIN: Quản trị viên cao cấp nhất, có quyền kick thành viên vi phạm khỏi server, gán hoặc hạ quyền của người dùng khác, theo dõi toàn bộ nhật ký sự kiện hệ thống.")
    add_bullet("🛡️ MOD (Moderator): Điều hành viên, có quyền nhắc nhở và kick người dùng vi phạm.")
    add_bullet("👤 USER: Thành viên thông thường, sử dụng đầy đủ các tính năng trò chuyện, gửi ảnh, video, ghi âm và truyền tệp tin.")

    doc.add_page_break()

    # =========================================================================
    # CHƯƠNG 3. CÀI ĐẶT, KIỂM THỬ VÀ KẾT QUẢ ĐẠT ĐƯỢC
    # =========================================================================
    add_h1("CHƯƠNG 3. CÀI ĐẶT, KIỂM THỬ VÀ KẾT QUẢ ĐẠT ĐƯỢC")
    
    add_h2("3.1 Môi trường cài đặt và các thư viện sử dụng")
    add_p("Toàn bộ dự án được quản lý và xây dựng bằng công cụ quản lý vòng đời Maven với cấu hình Java 22:")
    
    env_headers = ["Thành phần / Thư viện", "Phiên bản", "Vai trò và chức năng trong hệ thống"]
    env_widths = [1.8, 1.2, 3.2]
    env_data = [
        ["Java Development Kit (JDK)", "JDK 22", "Môi trường biên dịch và thực thi chính của ứng dụng"],
        ["JavaFX Controls & FXML", "22.0.1", "Khung xây dựng giao diện người dùng đồ họa hiện đại"],
        ["JavaFX Media", "22.0.1", "Giải mã và phát trực tiếp video, âm thanh trên giao diện"],
        ["MongoDB Driver Sync", "5.1.0", "Trình điều khiển kết nối đồng bộ chính thức với MongoDB Atlas Cloud"],
        ["Google Gson", "2.11.0", "Tuần tự hóa và giải tuần tự hóa dữ liệu JSON lưu trữ và cấu hình"],
        ["Java Sound API", "javax.sound (JDK)", "Ghi âm từ Microphone và phát âm thanh PCM/WAV"],
        ["JUnit 5 Jupiter", "5.10.2", "Khung kiểm thử đơn vị tự động (Unit Testing Framework)"],
        ["Maven Compiler Plugin", "3.13.0", "Plugin quản lý biên dịch mã nguồn Java module-path"],
        ["JavaFX Maven Plugin", "0.0.8", "Plugin hỗ trợ chạy nhanh Server và Client từ dòng lệnh"]
    ]
    tbl_env = doc.add_table(rows=1, cols=3)
    format_table(tbl_env, env_widths, env_headers, env_data, align_cols={0: WD_ALIGN_PARAGRAPH.CENTER, 1: WD_ALIGN_PARAGRAPH.CENTER})

    add_h2("3.2 Cấu trúc mã nguồn dự án")
    add_p("Mã nguồn hệ thống được tổ chức chuyên nghiệp theo mô-đun hóa trong thư mục `src/main/java/org/example/lab04`:")
    add_bullet("Package `model`: Chứa các lớp thực thể dữ liệu gồm `UserLocation`, `LanguageItem`, `UserSettings`, `UserRole`, `ChatMessageModel`, `TranslationResult`.")
    add_bullet("Package `service`: Chứa các lớp dịch vụ nền tảng gồm `MongoDbService`, `GeoLocationService`, `TranslationService`, `AudioRecordService`, `I18nService`.")
    add_bullet("Package `network`: Chứa tầng giao tiếp mạng gồm `P2PClient`, `P2PListener`, `INetworkCallback`.")
    add_bullet("Package `server`: Chứa máy chủ trung tâm gồm `CentralServer`, `ClientHandler`, `ServerApp` (Giao diện Admin), `IServerEventListener`.")
    add_bullet("Package `client`: Chứa ứng dụng máy khách gồm `ChatClientApp`, `MessageBubble`, `EmojiPickerPopup`, `MediaViewerDialog`, `SettingsDialog`.")

    add_h2("3.3 Hướng dẫn sử dụng phần mềm")
    
    add_h3("3.3.1 Cấu hình kết nối cơ sở dữ liệu MongoDB")
    add_p("Tại thư mục gốc của dự án, mở tệp `config.properties` và nhập chuỗi kết nối MongoDB Atlas đã được cung cấp tài khoản:")
    add_p("```properties\nMONGO_URL=mongodb+srv://tranvangiabao96206_db_user:MAT_KHAU_THAT@giabao.ewq3tu9.mongodb.net/\n```")
    add_p("Nếu người dùng chưa điền mật khẩu (vẫn giữ nguyên dấu `???`), hệ thống sẽ phát hiện tự động và chuyển sang lưu trữ cục bộ, không gây crash ứng dụng.")

    add_h3("3.3.2 Khởi động Central Server")
    add_p("Mở cửa sổ dòng lệnh tại thư mục dự án và thực thi lệnh Maven:")
    add_p("```bash\nmvn javafx:run@server\n```")
    add_p("Nhấn nút **▶ Khởi Động** trên thanh công cụ Server. Giao diện quản trị sẽ hiển thị địa chỉ IP Wi-Fi hiện tại của máy chủ, cổng lắng nghe (mặc định 9999), huy hiệu trạng thái kết nối CSDL MongoDB (`📦 DB: MongoDB`) và danh sách người dùng trực tuyến.")

    add_h3("3.3.3 Khởi động các máy khách Client và đăng nhập")
    add_p("Mở hai cửa sổ dòng lệnh riêng biệt để chạy 2 máy khách Client:")
    add_p("```bash\nmvn javafx:run\n```")
    add_p("Hộp thoại đăng nhập xuất hiện. Nhập tên tài khoản (ví dụ: `User1`, `User2`), nhập cổng lắng nghe P2P riêng biệt (ví dụ: `8001` cho Client 1 và `8002` cho Client 2), nhập IP của Server và nhấn OK. Ngay sau khi đăng nhập:")
    add_bullet("Client gửi gói tin báo danh lên Server kèm vị trí địa lý đã nhận diện tự động.")
    add_bullet("Server cập nhật CSDL và phát sóng danh sách người dùng online xuống cho các máy.")
    add_bullet("Bên trái giao diện Client hiển thị danh sách bạn bè trực tuyến kèm Avatar, tên, vai trò và cờ quốc gia vị trí.")

    add_h3("3.3.4 Thao tác trò chuyện và các tính năng nâng cao")
    add_bullet("Trò chuyện đa ngôn ngữ: Chọn bạn chat bên trái. Nhập câu văn bằng tiếng Anh (ví dụ: \"Hello, how are you today?\") và nhấn Gửi. Phía người nhận có giao diện tiếng Việt sẽ thấy câu gốc bằng tiếng Anh và bản dịch tiếng Việt ngay bên dưới. Có thể nhấn nút chọn ngôn ngữ trên Header để đổi sang tiếng Nhật, tiếng Pháp... toàn bộ tin nhắn sẽ tự động dịch lại tức thì.")
    add_bullet("Gửi và xem ảnh trực tiếp: Nhấn nút **🖼️ Gửi Ảnh**, chọn một tệp hình ảnh. Bức ảnh sẽ được gửi thẳng qua P2P và hiển thị trực tiếp ngay trong bong bóng chat của người nhận mà không cần nhấn nút tải về. Nhấp chuột vào ảnh để mở cửa sổ phóng to.")
    add_bullet("Gửi và xem video trực tiếp: Nhấn nút **🎬 Gửi Video**, chọn tệp MP4. Thẻ video xuất hiện trong khung chat kèm nút **▶ Xem Video**, cho phép mở trình phát video tích hợp sẵn.")
    add_bullet("Ghi âm giọng nói: Nhấn nút **🎙 Ghi âm**. Nút chuyển sang trạng thái đỏ **🔴 Dừng & Gửi Ghi Âm**. Sau khi nói xong, nhấn lại nút này để gửi đoạn âm thanh sang bạn chat. Người nhận chỉ cần nhấn **▶ Phát** để nghe lại âm thanh.")
    add_bullet("Thêm biểu tượng cảm xúc: Nhấn nút **😊 Emoji** để mở bảng chọn với hơn 100 biểu cảm sinh động.")
    add_bullet("Quản trị và Phân quyền: Đăng nhập với tên `admin`. Trên giao diện Server hoặc Client Admin, quản trị viên có thể chọn một tài khoản bất kỳ và nhấn **Gán Quyền** (chuyển thành MOD/ADMIN) hoặc nhấn **⛔ Kick** để ngắt kết nối cưỡng bức ngay lập tức.")

    add_h2("3.4 Kết quả kiểm thử tự động (Unit Testing)")
    add_p("Nhóm đã xây dựng bộ kiểm thử tự động toàn diện trong tệp `MultilingualSystemTest.java` sử dụng khung kiểm thử JUnit 5. Kết quả chạy lệnh `mvn test` trên môi trường thực tế đạt thành công tuyệt đối 100% với 9/9 bài test vượt qua:")
    
    test_headers = ["STT", "Tên bài kiểm thử (Test Case)", "Mục tiêu kiểm thử", "Kết quả thực tế"]
    test_widths = [0.6, 2.2, 2.3, 1.1]
    test_data = [
        ["1", "testCountryCodeToEmoji", "Kiểm tra thuật toán sinh cờ emoji từ mã ISO ('VN' -> 🇻🇳)", "ĐẠT (PASS)"],
        ["2", "testUserLocationDisplay", "Kiểm tra định dạng hiển thị vị trí và chế độ ẩn vị trí", "ĐẠT (PASS)"],
        ["3", "testLanguageItems", "Kiểm tra danh mục hỗ trợ hơn 15 ngôn ngữ chuẩn", "ĐẠT (PASS)"],
        ["4", "testUserSettingsPersistence", "Kiểm tra lưu trữ và nạp cấu hình người dùng từ JSON", "ĐẠT (PASS)"],
        ["5", "testI18nService", "Kiểm tra chuyển đổi ngôn ngữ giao diện (Tiếng Việt / English)", "ĐẠT (PASS)"],
        ["6", "testTranslationServiceRealApi", "Kiểm tra gọi API dịch thuật thời gian thực từ tiếng Anh sang tiếng Việt", "ĐẠT (PASS)"],
        ["7", "testGeoLocationService", "Kiểm tra phân giải vị trí xấp xỉ từ IP thực tế (Đà Nẵng, VN)", "ĐẠT (PASS)"],
        ["8", "testUserRoles", "Kiểm tra định danh và chuyển đổi phân quyền ADMIN, MOD, USER", "ĐẠT (PASS)"],
        ["9", "testMongoDbServiceFallback", "Kiểm tra lưu trữ và truy vấn lịch sử tin nhắn trong CSDL", "ĐẠT (PASS)"]
    ]
    tbl_test = doc.add_table(rows=1, cols=4)
    format_table(tbl_test, test_widths, test_headers, test_data, align_cols={0: WD_ALIGN_PARAGRAPH.CENTER, 3: WD_ALIGN_PARAGRAPH.CENTER})
    
    add_p("\nToàn bộ mã nguồn đã được biên dịch sạch (`BUILD SUCCESS`) không xuất hiện bất kỳ lỗi cú pháp, cảnh báo nghiêm trọng hay xung đột thư viện nào.")

    doc.add_page_break()

    # =========================================================================
    # KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
    # =========================================================================
    add_h1("KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN")
    
    add_h2("1. Kết quả đạt được của đồ án")
    add_p("Sau quá trình nghiên cứu lý thuyết, phân tích yêu cầu, thiết kế kiến trúc và triển khai thực nghiệm, đồ án đã hoàn thành xuất sắc các mục tiêu ban đầu đề ra, đạt được các kết quả nổi bật sau:")
    add_bullet("Về mặt kiến trúc mạng: Ứng dụng thành công mô hình lai Hybrid Client-Server và P2P. Máy chủ trung tâm quản trị nhẹ nhàng, trong khi các luồng truyền dữ liệu đa phương tiện nặng (ảnh, video, tệp tin) được xử lý trực tiếp qua Socket P2P giữa hai máy khách, tận dụng tối đa băng thông mạng nội bộ.")
    add_bullet("Về mặt giải quyết bài toán thực tế: Giải quyết triệt để vấn đề IP mạng thay đổi bằng cơ chế định danh Persistent Identity trên CSDL MongoDB Cloud Atlas. Khi IP thay đổi, lịch sử hội thoại và quyền hạn của người dùng vẫn được bảo toàn nguyên vẹn 100%.")
    add_bullet("Về mặt tính năng người dùng: Tích hợp đầy đủ các tính năng hiện đại tương đương các ứng dụng nhắn tin thương mại: gửi và xem ảnh tức thì, phát video tích hợp, ghi âm giọng nói chất lượng cao từ microphone, chọn biểu tượng cảm xúc Emoji sinh động, định vị vị trí địa lý thông minh có bảo vệ quyền riêng tư.")
    add_bullet("Về mặt công nghệ đa ngôn ngữ: Hiện thực hóa thành công cơ chế dịch thuật tin nhắn tự động theo thời gian thực bất đồng bộ (Non-blocking) cho hơn 15 ngôn ngữ phổ biến trên thế giới, hỗ trợ bộ nhớ đệm chống nghẽn và cho phép cấu hình dịch riêng cho từng người bạn chat.")
    add_bullet("Về mặt chất lượng phần mềm: Toàn bộ mã nguồn được thiết kế sạch theo mô-đun, áp dụng bảng màu tối Catppuccin Mocha sang trọng và vượt qua toàn bộ 9 bài kiểm thử đơn vị tự động với kết quả tuyệt đối.")

    add_h2("2. Hạn chế còn tồn tại")
    add_p("Bên cạnh những kết quả nổi bật đã đạt được, hệ thống vẫn còn một số điểm hạn chế cần tiếp tục nghiên cứu:")
    add_bullet("Giao tiếp qua tường lửa (NAT Traversal): Hiện tại cơ chế P2P hoạt động tối ưu nhất trong cùng mạng LAN hoặc các máy có IP công khai có thể định tuyến được. Khi hai máy nằm sau hai lớp tường lửa NAT đối xứng (Symmetric NAT), cần bổ sung thêm máy chủ chuyển tiếp TURN/STUN tương tự WebRTC.")
    add_bullet("Mã hóa đầu cuối (End-to-End Encryption): Dữ liệu truyền P2P hiện đang đi qua Socket TCP nguyên bản, cần bổ sung thêm lớp mã hóa TLS/SSL hoặc thuật toán mã hóa khóa công khai RSA/AES để đảm bảo an toàn tuyệt đối trước các cuộc tấn công bắt gói tin (Sniffing) trong mạng nội bộ.")

    add_h2("3. Hướng phát triển trong tương lai")
    add_p("Trong giai đoạn tiếp theo, nhóm định hướng mở rộng đề tài với các tính năng sau:")
    add_bullet("Nâng cấp tính năng Cuộc gọi Video (Video Call): Tích hợp luồng truyền hình ảnh và âm thanh trực tiếp theo thời gian thực qua giao thức UDP Datagram Socket để hỗ trợ gọi điện thoại có hình.")
    add_bullet("Hỗ trợ nhóm trò chuyện (Group Chat P2P): Xây dựng cấu trúc hình sao cục bộ hoặc lưới phân tán (Mesh Topology) cho phép nhiều người cùng tham gia một phòng chat.")
    add_bullet("Đóng gói ứng dụng di động: Nghiên cứu chuyển đổi giao diện sang nền tảng di động hoặc Web Client (sử dụng WebSocket) để mở rộng hệ sinh thái người dùng trên nhiều thiết bị khác nhau.")

    doc.add_page_break()

    # =========================================================================
    # TÀI LIỆU THAM KHẢO
    # =========================================================================
    add_h1("TÀI LIỆU THAM KHẢO")
    add_p("[1] Khoa Khoa học Máy tính, Trường Đại học Công nghệ Thông tin và Truyền thông Việt - Hàn. Giáo trình học phần Lập trình mạng. Đại học Đà Nẵng, 2024.")
    add_p("[2] Kenneth L. Calvert và Michael J. Donahoo. TCP/IP Sockets in Java: Practical Guide for Programmers. Nhà xuất bản Morgan Kaufmann, 2008.")
    add_p("[3] IETF (Internet Engineering Task Force). RFC 9293: Transmission Control Protocol (TCP) Specification. https://www.rfc-editor.org/info/rfc9293/, 2022.")
    add_p("[4] J. Postel. RFC 768: User Datagram Protocol (UDP). https://www.rfc-editor.org/info/rfc768/, 1980.")
    add_p("[5] T. Bray. RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format. https://www.rfc-editor.org/info/rfc8259/, 2017.")
    add_p("[6] Oracle Corporation. Java Platform, Standard Edition Documentation - Networking and JavaFX. https://docs.oracle.com/en/java/, 2024.")
    add_p("[7] MongoDB Inc. MongoDB Driver Sync for Java - Official Documentation & Developer Guides. https://www.mongodb.com/docs/drivers/java/sync/current/, 2024.")
    add_p("[8] Sarxos et al. Webcam Capture API and Sarxos Open Source Library for Java. GitHub Repository, 2023.")
    add_p("[9] Nhóm thực hiện. Mã nguồn dự án VKU_NP_LAB04: Hệ thống Chat đa phương tiện, đa ngôn ngữ P2P kết hợp MongoDB. Đà Nẵng, 11/2026.")

    doc.add_page_break()

    # =========================================================================
    # PHỤ LỤC: CẤU HÌNH VÀ MÃ NGUỒN TIÊU BIỂU
    # =========================================================================
    add_h1("PHỤ LỤC: CẤU HÌNH VÀ MÃ NGUỒN TIÊU BIỂU")
    
    add_h2("Phụ lục A: Cấu hình tệp pom.xml chính của dự án")
    add_p("Dự án sử dụng Maven để tự động tải và quản lý các thư viện phụ thuộc:")
    add_p("```xml\n<dependencies>\n    <!-- JavaFX Controls, FXML và Media -->\n    <dependency>\n        <groupId>org.openjfx</groupId>\n        <artifactId>javafx-controls</artifactId>\n        <version>22.0.1</version>\n    </dependency>\n    <dependency>\n        <groupId>org.openjfx</groupId>\n        <artifactId>javafx-media</artifactId>\n        <version>22.0.1</version>\n    </dependency>\n\n    <!-- MongoDB Cloud Atlas Driver -->\n    <dependency>\n        <groupId>org.mongodb</groupId>\n        <artifactId>mongodb-driver-sync</artifactId>\n        <version>5.1.0</version>\n    </dependency>\n\n    <!-- Google Gson -->\n    <dependency>\n        <groupId>com.google.code.gson</groupId>\n        <artifactId>gson</artifactId>\n        <version>2.11.0</version>\n    </dependency>\n\n    <!-- Khung kiểm thử JUnit 5 -->\n    <dependency>\n        <groupId>org.junit.jupiter</groupId>\n        <artifactId>junit-jupiter-api</artifactId>\n        <version>5.10.2</version>\n        <scope>test</scope>\n    </dependency>\n</dependencies>\n```")

    add_h2("Phụ lục B: Cấu hình tệp config.properties")
    add_p("Tệp thiết lập kết nối đám mây MongoDB Cloud Atlas:")
    add_p("```properties\n# CẤU HÌNH HỆ THỐNG CHAT ĐA PHƯƠNG TIỆN & MONGODB CLOUD ATLAS\nMONGO_URL=mongodb+srv://tranvangiabao96206_db_user:MAT_KHAU@giabao.ewq3tu9.mongodb.net/\n```")

    add_h2("Phụ lục C: Lệnh khởi động nhanh ứng dụng")
    add_bullet("Khởi động Central Server: `mvn javafx:run@server`")
    add_bullet("Khởi động máy khách Client: `mvn javafx:run`")
    add_bullet("Chạy toàn bộ 9 bài kiểm thử đơn vị: `mvn test`")

    # Save document
    output_filename = "BaoCao_DoAn_LapTrinhMang_Nhom_P2P_Chat.docx"
    doc.save(output_filename)
    print(f"Report successfully generated and saved to: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    create_report()
