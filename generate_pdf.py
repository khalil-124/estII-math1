from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display

def draw_arabic(c, text, x, y, font="Amiri", size=14, align="right"):
    c.setFont(font, size)
    reshaped_text = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped_text)
    if align == "right":
        text_width = c.stringWidth(bidi_text, font, size)
        c.drawString(x - text_width, y, bidi_text)
    elif align == "center":
        text_width = c.stringWidth(bidi_text, font, size)
        c.drawString(x - text_width/2, y, bidi_text)
    else:
        c.drawString(x, y, bidi_text)

pdfmetrics.registerFont(TTFont('Amiri', 'Amiri-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Amiri-Bold', 'Amiri-Regular.ttf'))

c = canvas.Canvas("Chevrolet_Optra_Licensing_2026.pdf", pagesize=A4)
width, height = A4

y_pos = height - 50
draw_arabic(c, "تقرير تفصيلي: تكلفة ترخيص وإعادة تسجيل مركبة", width/2, y_pos, font="Amiri-Bold", size=18, align="center")
y_pos -= 30
draw_arabic(c, "(وفقاً للقوانين والأنظمة المعمول بها في الأردن لعام 2026)", width/2, y_pos, font="Amiri-Bold", size=14, align="center")

y_pos -= 50
draw_arabic(c, "أولاً: معلومات المركبة وحالتها", width - 50, y_pos, font="Amiri-Bold", size=16, align="right")
y_pos -= 30
draw_arabic(c, "• نوع المركبة: شيفروليه أوبترا (ركوب صغيرة خصوصي)", width - 70, y_pos, size=14, align="right")
y_pos -= 25
draw_arabic(c, "• الموديل: 2007 (مسجلة بعد 16/6/2005)", width - 70, y_pos, size=14, align="right")
y_pos -= 25
draw_arabic(c, "• سعة المحرك: 1600 سي سي (أكبر من 1.5 لتر وأقل من 2.0 لتر)", width - 70, y_pos, size=14, align="right")
y_pos -= 25
draw_arabic(c, "• حالة الترخيص: منتهي منذ أكثر من سنتين وأقل من 3 سنوات", width - 70, y_pos, size=14, align="right")

y_pos -= 40
draw_arabic(c, "ثانياً: التحليل القانوني للحالة", width - 50, y_pos, font="Amiri-Bold", size=16, align="right")
y_pos -= 30
text1 = "بما أن الترخيص منتهي لأكثر من سنتين، يتم إيقاف العمل بقيود المركبة وفقاً للنظام،"
text2 = "وتعتبر المركبة بحاجة إلى (إعادة تسجيل). وحيث أن المدة أقل من 3 سنوات، فإنها"
text3 = "تقع في (السنة الأولى من تاريخ وقف العمل بالقيود)."
draw_arabic(c, text1, width - 70, y_pos, size=14, align="right"); y_pos -= 25
draw_arabic(c, text2, width - 70, y_pos, size=14, align="right"); y_pos -= 25
draw_arabic(c, text3, width - 70, y_pos, size=14, align="right")

y_pos -= 40
draw_arabic(c, "ثالثاً: التفصيل المالي للتكاليف", width - 50, y_pos, font="Amiri-Bold", size=16, align="right")
y_pos -= 30

costs = [
    ("1. رسوم الترخيص:", "60 دينار للسنة الواحدة"),
    ("  - المطلوب: سنتين سابقتين + سنة قادمة (3 سنوات)", "180 دينار"),
    ("2. غرامات التأخير:", "5% شهرياً من رسوم الترخيص"),
    ("  - الحد الأقصى للغرامة (24 شهراً):", "72 دينار"),
    ("3. رسوم إعادة التسجيل (إيقاف القيود):", "50% من رسوم التسجيل الأصلية"),
    ("  - الرسوم الأصلية 7.5% من القيمة الجمركية للسيارة", "(تحسب في دائرة الترخيص)"),
    ("  - الرسوم المطلوبة منك:", "3.75% من القيمة الجمركية المقدرة"),
    ("4. رسوم الفحص الفني:", "7 دنانير"),
    ("5. رسوم إصدار رخصة المركبة:", "3 دنانير")
]

for title, value in costs:
    is_main = title.startswith(("1.", "2.", "3.", "4.", "5."))
    x_offset = 70 if is_main else 90
    font_type = "Amiri-Bold" if is_main else "Amiri"

    draw_arabic(c, title, width - x_offset, y_pos, font=font_type, size=14, align="right")
    draw_arabic(c, value, width - 350, y_pos, font=font_type, size=14, align="right")
    y_pos -= 25

y_pos -= 20
draw_arabic(c, "رابعاً: تكاليف التأمين الإلزامي", width - 50, y_pos, font="Amiri-Bold", size=16, align="right")
y_pos -= 30
draw_arabic(c, "• تكلفة التأمين الإلزامي لمركبة سعة محركها 1600 سي سي: حوالي 92 دينار أردني.", width - 70, y_pos, size=14, align="right")

y_pos -= 40
draw_arabic(c, "الخلاصة والمجموع التقديري", width/2, y_pos, font="Amiri-Bold", size=18, align="center")
y_pos -= 30
draw_arabic(c, "المجموع التقديري الثابت: 354 دينار أردني", width - 50, y_pos, font="Amiri-Bold", size=16, align="right")
y_pos -= 25
draw_arabic(c, "(يشمل: ترخيص 3 سنوات + الغرامات القصوى + الفحص + الرخصة + التأمين)", width - 70, y_pos, size=14, align="right")
y_pos -= 25
draw_arabic(c, "يُضاف إليه: رسوم إعادة التسجيل (تعادل 3.75% من القيمة الجمركية المقدرة للسيارة حالياً)", width - 70, y_pos, font="Amiri-Bold", size=14, align="right")

c.save()
