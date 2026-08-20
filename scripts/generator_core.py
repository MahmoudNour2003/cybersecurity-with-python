# -*- coding: utf-8 -*-
import os, pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

TEMPLATE_PATH = r'C:\Users\mahmoud1\Desktop\summer camp academy\سلايدر السريع.pptx'
OUTPUT_DIR = r'Presentations'
BG_COVER = r'scratch/template_images/slide_1_Picture 4.png'
BG_CONTENT = r'scratch/template_images/slide_2_Content Placeholder 10.png'

os.makedirs(OUTPUT_DIR, exist_ok=True)

COLOR_PRIMARY = RGBColor(15, 23, 42)
COLOR_CYAN = RGBColor(14, 116, 144)
COLOR_SKY = RGBColor(2, 132, 199)
COLOR_WHITE = RGBColor(255, 255, 255)
COLOR_TEXT_DARK = RGBColor(30, 41, 59)
COLOR_TEXT_MUTED = RGBColor(71, 85, 105)
COLOR_CARD_BORDER = RGBColor(226, 232, 240)
COLOR_ACCENT_GREEN = RGBColor(16, 185, 129)
COLOR_ACCENT_AMBER = RGBColor(245, 158, 11)
COLOR_ACCENT_RED = RGBColor(239, 68, 68)
COLOR_CODE_BG = RGBColor(15, 23, 42)
COLOR_CODE_TEXT = RGBColor(56, 189, 248)

def add_header(slide, title_text, category_text='مخيم الأمن السيبراني وبايثون • الصيف الرقمي'):
    header_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.4), Inches(11.73), Inches(1.1)
    )
    header_box.fill.solid()
    header_box.fill.fore_color.rgb = COLOR_PRIMARY
    header_box.line.color.rgb = COLOR_CYAN
    header_box.line.width = Pt(1.5)
    
    tf = header_box.text_frame
    tf.word_wrap = True
    tf.margin_top = Inches(0.12)
    tf.margin_bottom = Inches(0.1)
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    
    p_cat = tf.paragraphs[0]
    p_cat.text = category_text
    p_cat.font.name = 'Arial'
    p_cat.font.size = Pt(12)
    p_cat.font.bold = True
    p_cat.font.color.rgb = COLOR_SKY
    p_cat.alignment = PP_ALIGN.RIGHT
    
    p_title = tf.add_paragraph()
    p_title.text = title_text
    p_title.font.name = 'Arial'
    p_title.font.size = Pt(22)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_WHITE
    p_title.alignment = PP_ALIGN.RIGHT

def create_cover_slide(prs, lesson_num, lesson_title, lesson_subtitle, keywords):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    if os.path.exists(BG_COVER):
        slide.shapes.add_picture(BG_COVER, 0, 0, prs.slide_width, prs.slide_height)
    
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.2), Inches(10.33), Inches(5.1)
    )
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_PRIMARY
    card.line.color.rgb = COLOR_CYAN
    card.line.width = Pt(2.5)
    
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.6)
    tf.margin_right = Inches(0.6)
    tf.margin_top = Inches(0.4)
    
    p0 = tf.paragraphs[0]
    p0.text = '🇸🇦 برنامج الأمن السيبراني والبرمجة للأجيال الواعدة | صيف 2026'
    p0.font.name = 'Arial'
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_ACCENT_GREEN
    p0.alignment = PP_ALIGN.CENTER
    
    p1 = tf.add_paragraph()
    p1.text = f'المهمة رقم #{lesson_num:02d}'
    p1.font.name = 'Arial'
    p1.font.size = Pt(18)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_SKY
    p1.alignment = PP_ALIGN.CENTER
    
    p2 = tf.add_paragraph()
    p2.text = lesson_title
    p2.font.name = 'Arial'
    p2.font.size = Pt(30)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_WHITE
    p2.alignment = PP_ALIGN.CENTER
    
    p3 = tf.add_paragraph()
    p3.text = lesson_subtitle
    p3.font.name = 'Arial'
    p3.font.size = Pt(17)
    p3.font.color.rgb = RGBColor(203, 213, 225)
    p3.alignment = PP_ALIGN.CENTER
    
    p4 = tf.add_paragraph()
    p4.text = '  •  '.join(keywords)
    p4.font.name = 'Arial'
    p4.font.size = Pt(13)
    p4.font.bold = True
    p4.font.color.rgb = COLOR_ACCENT_AMBER
    p4.alignment = PP_ALIGN.CENTER

def create_hook_slide(prs, title, scenario_title, scenario_text, question_title, question_text, tips):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    if os.path.exists(BG_CONTENT):
        slide.shapes.add_picture(BG_CONTENT, 0, 0, prs.slide_width, prs.slide_height)
    
    add_header(slide, title, '🎯 كسر الجليد ولغز البداية')
    
    box_r = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.7), Inches(5.7), Inches(5.0)
    )
    box_r.fill.solid()
    box_r.fill.fore_color.rgb = COLOR_WHITE
    box_r.line.color.rgb = COLOR_CARD_BORDER
    box_r.line.width = Pt(1.5)
    
    tf_r = box_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0.35)
    tf_r.margin_right = Inches(0.35)
    tf_r.margin_top = Inches(0.3)
    
    p = tf_r.paragraphs[0]
    p.text = f'🔥 {scenario_title}'
    p.font.name = 'Arial'
    p.font.size = Pt(19)
    p.font.bold = True
    p.font.color.rgb = COLOR_ACCENT_RED
    p.alignment = PP_ALIGN.RIGHT
    
    p_body = tf_r.add_paragraph()
    p_body.text = scenario_text
    p_body.font.name = 'Arial'
    p_body.font.size = Pt(14)
    p_body.font.color.rgb = COLOR_TEXT_DARK
    p_body.alignment = PP_ALIGN.RIGHT
    
    box_l = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.7), Inches(5.7), Inches(5.0)
    )
    box_l.fill.solid()
    box_l.fill.fore_color.rgb = RGBColor(240, 249, 255)
    box_l.line.color.rgb = COLOR_SKY
    box_l.line.width = Pt(1.5)
    
    tf_l = box_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0.35)
    tf_l.margin_right = Inches(0.35)
    tf_l.margin_top = Inches(0.3)
    
    p_q = tf_l.paragraphs[0]
    p_q.text = f'💡 {question_title}'
    p_q.font.name = 'Arial'
    p_q.font.size = Pt(19)
    p_q.font.bold = True
    p_q.font.color.rgb = COLOR_SKY
    p_q.alignment = PP_ALIGN.RIGHT
    
    p_qbody = tf_l.add_paragraph()
    p_qbody.text = question_text
    p_qbody.font.name = 'Arial'
    p_qbody.font.size = Pt(14)
    p_qbody.font.color.rgb = COLOR_TEXT_DARK
    p_qbody.alignment = PP_ALIGN.RIGHT
    
    p_tip_h = tf_l.add_paragraph()
    p_tip_h.text = 'نقاط للنقاش والتفكير:'
    p_tip_h.font.name = 'Arial'
    p_tip_h.font.size = Pt(14)
    p_tip_h.font.bold = True
    p_tip_h.font.color.rgb = COLOR_CYAN
    p_tip_h.alignment = PP_ALIGN.RIGHT
    
    for tip in tips:
        pt = tf_l.add_paragraph()
        pt.text = f'• {tip}'
        pt.font.name = 'Arial'
        pt.font.size = Pt(12.5)
        pt.font.color.rgb = COLOR_TEXT_MUTED
        pt.alignment = PP_ALIGN.RIGHT

def create_concept_grid_slide(prs, title, subtitle, cards):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    if os.path.exists(BG_CONTENT):
        slide.shapes.add_picture(BG_CONTENT, 0, 0, prs.slide_width, prs.slide_height)
    
    add_header(slide, title, subtitle)
    
    n_cards = len(cards)
    if n_cards == 2:
        width = Inches(5.7)
        spacing = Inches(0.3)
        start_x = Inches(0.8)
    else:
        width = Inches(3.75)
        spacing = Inches(0.24)
        start_x = Inches(0.8)
        
    for i, card_info in enumerate(cards):
        x = start_x + i * (width + spacing)
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.7), width, Inches(5.0)
        )
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_WHITE
        box.line.color.rgb = COLOR_CARD_BORDER
        box.line.width = Pt(1.5)
        
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3)
        tf.margin_right = Inches(0.3)
        tf.margin_top = Inches(0.3)
        
        p_h = tf.paragraphs[0]
        p_h.text = card_info['title']
        p_h.font.name = 'Arial'
        p_h.font.size = Pt(19 if n_cards == 2 else 17)
        p_h.font.bold = True
        p_h.font.color.rgb = card_info.get('color', COLOR_PRIMARY)
        p_h.alignment = PP_ALIGN.RIGHT
        
        for item in card_info['points']:
            pi = tf.add_paragraph()
            pi.text = f'• {item}'
            pi.font.name = 'Arial'
            pi.font.size = Pt(13.5 if n_cards == 2 else 12)
            pi.font.color.rgb = COLOR_TEXT_DARK
            pi.alignment = PP_ALIGN.RIGHT

def create_code_demo_slide(prs, title, code_snippet, explanations, output_text=''):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    if os.path.exists(BG_CONTENT):
        slide.shapes.add_picture(BG_CONTENT, 0, 0, prs.slide_width, prs.slide_height)
    
    add_header(slide, title, '💻 الكود البرمجي خطوة بخطوة')
    
    box_code = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.7), Inches(6.0), Inches(5.0)
    )
    box_code.fill.solid()
    box_code.fill.fore_color.rgb = COLOR_CODE_BG
    box_code.line.color.rgb = COLOR_CYAN
    box_code.line.width = Pt(1.5)
    
    tf_c = box_code.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = Inches(0.3)
    tf_c.margin_right = Inches(0.3)
    tf_c.margin_top = Inches(0.2)
    
    p_dots = tf_c.paragraphs[0]
    p_dots.text = '🔴 🟡 🟢  main.py'
    p_dots.font.name = 'Courier New'
    p_dots.font.size = Pt(11)
    p_dots.font.color.rgb = RGBColor(148, 163, 184)
    p_dots.alignment = PP_ALIGN.LEFT
    
    p_code = tf_c.add_paragraph()
    p_code.text = code_snippet
    p_code.font.name = 'Consolas'
    p_code.font.size = Pt(10.5)
    p_code.font.color.rgb = COLOR_CODE_TEXT
    p_code.alignment = PP_ALIGN.LEFT
    
    if output_text:
        p_out_h = tf_c.add_paragraph()
        p_out_h.text = '--- Terminal Output ---'
        p_out_h.font.name = 'Courier New'
        p_out_h.font.size = Pt(10)
        p_out_h.font.color.rgb = COLOR_ACCENT_AMBER
        p_out_h.alignment = PP_ALIGN.LEFT
        
        p_out = tf_c.add_paragraph()
        p_out.text = output_text
        p_out.font.name = 'Consolas'
        p_out.font.size = Pt(9.5)
        p_out.font.color.rgb = COLOR_ACCENT_GREEN
        p_out.alignment = PP_ALIGN.LEFT
        
    box_exp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.0), Inches(1.7), Inches(5.5), Inches(5.0)
    )
    box_exp.fill.solid()
    box_exp.fill.fore_color.rgb = COLOR_WHITE
    box_exp.line.color.rgb = COLOR_CARD_BORDER
    box_exp.line.width = Pt(1.5)
    
    tf_e = box_exp.text_frame
    tf_e.word_wrap = True
    tf_e.margin_left = Inches(0.35)
    tf_e.margin_right = Inches(0.35)
    tf_e.margin_top = Inches(0.3)
    
    p_h = tf_e.paragraphs[0]
    p_h.text = '🔍 تشريح الكود البرمجي:'
    p_h.font.name = 'Arial'
    p_h.font.size = Pt(18)
    p_h.font.bold = True
    p_h.font.color.rgb = COLOR_PRIMARY
    p_h.alignment = PP_ALIGN.RIGHT
    
    for item in explanations:
        pe = tf_e.add_paragraph()
        pe.text = f'📌 {item}'
        pe.font.name = 'Arial'
        pe.font.size = Pt(13)
        pe.font.color.rgb = COLOR_TEXT_DARK
        pe.alignment = PP_ALIGN.RIGHT

def create_challenge_slide(prs, title, mission_title, mission_desc, hints, bonus):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    if os.path.exists(BG_CONTENT):
        slide.shapes.add_picture(BG_CONTENT, 0, 0, prs.slide_width, prs.slide_height)
    
    add_header(slide, title, '⚔️ تحدي المهمة السيبرانية (In-Class Challenge)')
    
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.7), Inches(11.73), Inches(5.0)
    )
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_WHITE
    card.line.color.rgb = COLOR_ACCENT_AMBER
    card.line.width = Pt(2)
    
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.5)
    tf.margin_right = Inches(0.5)
    tf.margin_top = Inches(0.3)
    
    p0 = tf.paragraphs[0]
    p0.text = f'🏆 {mission_title}'
    p0.font.name = 'Arial'
    p0.font.size = Pt(21)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_ACCENT_AMBER
    p0.alignment = PP_ALIGN.RIGHT
    
    p1 = tf.add_paragraph()
    p1.text = mission_desc
    p1.font.name = 'Arial'
    p1.font.size = Pt(15.5)
    p1.font.color.rgb = COLOR_TEXT_DARK
    p1.alignment = PP_ALIGN.RIGHT
    
    p_hints_h = tf.add_paragraph()
    p_hints_h.text = '💡 إرشادات وتلميحات للحل:'
    p_hints_h.font.name = 'Arial'
    p_hints_h.font.size = Pt(15)
    p_hints_h.font.bold = True
    p_hints_h.font.color.rgb = COLOR_SKY
    p_hints_h.alignment = PP_ALIGN.RIGHT
    
    for hint in hints:
        ph = tf.add_paragraph()
        ph.text = f'  • {hint}'
        ph.font.name = 'Arial'
        ph.font.size = Pt(13)
        ph.font.color.rgb = COLOR_TEXT_MUTED
        ph.alignment = PP_ALIGN.RIGHT
        
    p_bonus = tf.add_paragraph()
    p_bonus.text = f'⭐ مهمة الأبطال الإضافية (Bonus): {bonus}'
    p_bonus.font.name = 'Arial'
    p_bonus.font.size = Pt(14)
    p_bonus.font.bold = True
    p_bonus.font.color.rgb = COLOR_ACCENT_GREEN
    p_bonus.alignment = PP_ALIGN.RIGHT

def create_summary_slide(prs, title, takeaways, safety_rule, homework):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    if os.path.exists(BG_CONTENT):
        slide.shapes.add_picture(BG_CONTENT, 0, 0, prs.slide_width, prs.slide_height)
    
    add_header(slide, title, '🛡️ ملخص المهمة والواجب المنزلي')
    
    box_r = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.7), Inches(5.7), Inches(5.0)
    )
    box_r.fill.solid()
    box_r.fill.fore_color.rgb = COLOR_WHITE
    box_r.line.color.rgb = COLOR_CARD_BORDER
    box_r.line.width = Pt(1.5)
    
    tf_r = box_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0.35)
    tf_r.margin_right = Inches(0.35)
    tf_r.margin_top = Inches(0.3)
    
    p0 = tf_r.paragraphs[0]
    p0.text = '🎯 أهم ما تعلمناه اليوم:'
    p0.font.name = 'Arial'
    p0.font.size = Pt(18)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_PRIMARY
    p0.alignment = PP_ALIGN.RIGHT
    
    for t in takeaways:
        pt = tf_r.add_paragraph()
        pt.text = f'✅ {t}'
        pt.font.name = 'Arial'
        pt.font.size = Pt(13)
        pt.font.color.rgb = COLOR_TEXT_DARK
        pt.alignment = PP_ALIGN.RIGHT
        
    p_safe_h = tf_r.add_paragraph()
    p_safe_h.text = '🔒 القاعدة الذهبية للأمان الرقمي:'
    p_safe_h.font.name = 'Arial'
    p_safe_h.font.size = Pt(15)
    p_safe_h.font.bold = True
    p_safe_h.font.color.rgb = COLOR_ACCENT_GREEN
    p_safe_h.alignment = PP_ALIGN.RIGHT
    
    p_safe = tf_r.add_paragraph()
    p_safe.text = safety_rule
    p_safe.font.name = 'Arial'
    p_safe.font.size = Pt(13)
    p_safe.font.color.rgb = COLOR_TEXT_MUTED
    p_safe.alignment = PP_ALIGN.RIGHT
    
    box_l = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.7), Inches(5.7), Inches(5.0)
    )
    box_l.fill.solid()
    box_l.fill.fore_color.rgb = COLOR_PRIMARY
    box_l.line.color.rgb = COLOR_CYAN
    box_l.line.width = Pt(1.5)
    
    tf_l = box_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0.35)
    tf_l.margin_right = Inches(0.35)
    tf_l.margin_top = Inches(0.3)
    
    pl_0 = tf_l.paragraphs[0]
    pl_0.text = '🏠 مهمة العميل في المنزل (Home Mission):'
    pl_0.font.name = 'Arial'
    pl_0.font.size = Pt(18)
    pl_0.font.bold = True
    pl_0.font.color.rgb = COLOR_ACCENT_AMBER
    pl_0.alignment = PP_ALIGN.RIGHT
    
    pl_body = tf_l.add_paragraph()
    pl_body.text = homework['desc']
    pl_body.font.name = 'Arial'
    pl_body.font.size = Pt(14)
    pl_body.font.color.rgb = COLOR_WHITE
    pl_body.alignment = PP_ALIGN.RIGHT
    
    pl_steps_h = tf_l.add_paragraph()
    pl_steps_h.text = 'خطوات التطبيق والتسليم:'
    pl_steps_h.font.name = 'Arial'
    pl_steps_h.font.size = Pt(14)
    pl_steps_h.font.bold = True
    pl_steps_h.font.color.rgb = COLOR_SKY
    pl_steps_h.alignment = PP_ALIGN.RIGHT
    
    for s in homework['steps']:
        ps = tf_l.add_paragraph()
        ps.text = f'• {s}'
        ps.font.name = 'Arial'
        ps.font.size = Pt(12)
        ps.font.color.rgb = RGBColor(203, 213, 225)
        ps.alignment = PP_ALIGN.RIGHT
