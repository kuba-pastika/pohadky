import json, re
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
S = json.load(open('pohadky.json', encoding='utf-8'))
html = open('template.html', encoding='utf-8').read()
html = html.replace('<!--MAP-->', open('mapa.svg', encoding='utf-8').read())
html = html.replace('/*MATCH*/', open('match.js', encoding='utf-8').read()).replace('/*STORY*/', json.dumps(S, ensure_ascii=False))
open('index.html', 'w', encoding='utf-8').write(html)
d = '/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('R', d+'DejaVuSerif.ttf')); pdfmetrics.registerFont(TTFont('B', d+'DejaVuSerif-Bold.ttf'))
h = ParagraphStyle('h', fontName='B', fontSize=26, leading=32, alignment=1, spaceAfter=20)
p = ParagraphStyle('p', fontName='R', fontSize=14.5, leading=22, spaceAfter=9)
for s in S:
    story = [Paragraph(s['title'], h)]
    for t in s['paragraphs']:
        story.append(Paragraph(re.sub(r'\{([^|}]+)\|[^}]+\}', r'<font name="B" color="#CD061E">\1</font>', t), p))
    SimpleDocTemplate(s['id']+'.pdf', pagesize=A4, leftMargin=60, rightMargin=60, topMargin=50, bottomMargin=50, title=s['title']).build(story)
