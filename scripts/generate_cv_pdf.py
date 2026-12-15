import json
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.units import mm
from reportlab.platypus import (
    Flowable,
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
PROFILE = json.loads((ROOT / 'src/data/profile.json').read_text(encoding='utf-8'))
OUT = ROOT / 'public/janith-ganepola-cv.pdf'

BLUE = colors.HexColor('#145da9')
NAVY = colors.HexColor('#172d45')
BODY = colors.HexColor('#34495e')
MUTED = colors.HexColor('#52667a')
RULE = colors.HexColor('#d7e2ef')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='Eyebrow', fontName='Courier', fontSize=7, leading=8.5, textColor=BLUE, spaceAfter=3))
styles.add(ParagraphStyle(name='Name', fontName='Helvetica-Bold', fontSize=24, leading=26, textColor=NAVY, spaceAfter=4))
styles.add(ParagraphStyle(name='Role', fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=BODY))
styles.add(ParagraphStyle(name='Contact', fontName='Helvetica', fontSize=7.3, leading=9.4, textColor=MUTED, alignment=2))
styles.add(ParagraphStyle(name='Section', fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=BLUE, leftIndent=-6, spaceBefore=9, spaceAfter=4))
styles.add(ParagraphStyle(name='Summary', fontName='Helvetica', fontSize=8.5, leading=12.2, textColor=BODY))
styles.add(ParagraphStyle(name='Entry', fontName='Helvetica-Bold', fontSize=9.5, leading=11, textColor=NAVY))
styles.add(ParagraphStyle(name='Date', fontName='Courier', fontSize=7.5, leading=9, textColor=BLUE, alignment=2))
styles.add(ParagraphStyle(name='Meta', fontName='Helvetica', fontSize=8, leading=10, textColor=BLUE, spaceAfter=2.2))
styles.add(ParagraphStyle(name='BodyCompact', fontName='Helvetica', fontSize=7.2, leading=9.8, textColor=BODY))
styles.add(ParagraphStyle(name='BodyBullet', parent=styles['BodyCompact'], leftIndent=9, firstLineIndent=-7, spaceAfter=0.6))
styles.add(ParagraphStyle(name='Small', fontName='Helvetica', fontSize=7.5, leading=9, textColor=MUTED))
styles.add(ParagraphStyle(name='SkillLabel', fontName='Helvetica-Bold', fontSize=7, leading=9, textColor=NAVY))
styles.add(ParagraphStyle(name='SkillValue', fontName='Helvetica', fontSize=7, leading=9, textColor=BODY))


def plain(value):
    return (str(value).replace('—', '-').replace('–', '-').replace('−', '-')
            .replace('’', "'").replace('‘', "'").replace('·', ' | '))


def para(value, style='BodyCompact'):
    return Paragraph(escape(plain(value)), styles[style])


class ContactIcon(Flowable):
    """Small blue vector icons for the PDF contact details."""

    def __init__(self, kind):
        super().__init__()
        self.kind = kind
        self.width = 6*mm
        self.height = 4*mm

    def draw(self):
        canvas = self.canv
        canvas.saveState()
        canvas.setStrokeColor(BLUE)
        canvas.setFillColor(BLUE)
        canvas.setLineWidth(.8)
        canvas.setLineCap(1)
        canvas.setLineJoin(1)
        x, y = 2, 2
        if self.kind == 'mail':
            canvas.roundRect(x, y, 8, 5.8, 1, stroke=1, fill=0)
            path = canvas.beginPath()
            path.moveTo(x + .5, y + 5)
            path.lineTo(x + 4, y + 2.4)
            path.lineTo(x + 7.5, y + 5)
            canvas.drawPath(path, stroke=1, fill=0)
        elif self.kind == 'phone':
            path = canvas.beginPath()
            path.moveTo(x + 1, y + 6.8)
            path.curveTo(x + .5, y + 5.2, x + 1.4, y + 3.2, x + 3, y + 1.8)
            path.curveTo(x + 4.2, y + .8, x + 6, y + .4, x + 7.2, y + 1.2)
            path.lineTo(x + 6.3, y + 3)
            path.curveTo(x + 5.5, y + 2.6, x + 4.7, y + 2.8, x + 4.2, y + 3.4)
            path.curveTo(x + 3.6, y + 4, x + 3.4, y + 4.8, x + 3.8, y + 5.5)
            path.lineTo(x + 2, y + 6.5)
            canvas.drawPath(path, stroke=1, fill=0)
        elif self.kind == 'location':
            canvas.circle(x + 4, y + 5, 3.1, stroke=1, fill=0)
            path = canvas.beginPath()
            path.moveTo(x + 1.9, y + 3)
            path.lineTo(x + 4, y)
            path.lineTo(x + 6.1, y + 3)
            canvas.drawPath(path, stroke=1, fill=0)
            canvas.circle(x + 4, y + 5, .9, stroke=0, fill=1)
        elif self.kind == 'linkedin':
            canvas.roundRect(x, y, 8, 8, 1, stroke=0, fill=1)
            canvas.setFillColor(colors.white)
            canvas.setFont('Helvetica-Bold', 5.5)
            canvas.drawCentredString(x + 4, y + 1.5, 'in')
        elif self.kind == 'github':
            # Compact cat-head mark with ears and face cutouts.
            path = canvas.beginPath()
            path.moveTo(x + 1.2, y + 4)
            path.lineTo(x + .5, y + 8)
            path.lineTo(x + 3.1, y + 6.9)
            path.curveTo(x + 3.7, y + 7.3, x + 4.4, y + 7.3, x + 5, y + 6.9)
            path.lineTo(x + 7.5, y + 8)
            path.lineTo(x + 6.8, y + 4)
            path.curveTo(x + 7.5, y + 1, x + .5, y + 1, x + 1.2, y + 4)
            path.close()
            canvas.drawPath(path, stroke=0, fill=1)
            canvas.setFillColor(colors.white)
            canvas.circle(x + 3, y + 4.3, .45, stroke=0, fill=1)
            canvas.circle(x + 5, y + 4.3, .45, stroke=0, fill=1)
        canvas.restoreState()


def section(title):
    rule = Table([[HRFlowable(width=width, thickness=.55, color=RULE, spaceBefore=0, spaceAfter=0)]],
                 colWidths=[width], hAlign='LEFT')
    rule.setStyle(TableStyle([
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    return [Paragraph(escape(title.upper()), styles['Section']), rule, Spacer(1, 2.5)]


def title_row(title, date=''):
    table = Table([[para(title, 'Entry'), para(date, 'Date')]], colWidths=[140*mm, 48*mm])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    return table


def draw_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(BLUE)
    canvas.rect(0, A4[1] - 2.2*mm, A4[0], 2.2*mm, stroke=0, fill=1)
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(.45)
    canvas.line(14*mm, 7*mm, A4[0] - 14*mm, 7*mm)
    canvas.setFont('Courier', 6.2)
    canvas.setFillColor(MUTED)
    canvas.drawString(14*mm, 4.2*mm, 'JANITH GANEPOLA  |  COLOMBO, SRI LANKA')
    canvas.drawRightString(A4[0] - 14*mm, 4.2*mm, f'PAGE {doc.page}')
    canvas.restoreState()


doc = SimpleDocTemplate(
    str(OUT), pagesize=A4, rightMargin=11*mm, leftMargin=11*mm,
    topMargin=9*mm, bottomMargin=11*mm,
    title='Janith Ganepola - Curriculum Vitae', author=PROFILE['name'],
    pageCompression=1,
)
width = A4[0] - 22*mm
contact_items = [
    ('mail', plain(PROFILE['email'])),
    ('phone', plain(PROFILE['phone'])),
    ('location', plain(PROFILE['location'])),
    ('linkedin', 'linkedin.com/in/janithganepola'),
    ('github', 'github.com/JanithGan'),
]
contact_rows = []
for kind, text in contact_items:
    text_width = stringWidth(text, 'Helvetica', 7.3)
    row = Table([[ContactIcon(kind), Paragraph(escape(text), styles['Contact'])]],
                colWidths=[6*mm, text_width], hAlign='RIGHT')
    row.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    contact_rows.append([row])
contact = Table(contact_rows, colWidths=[width - 118*mm], hAlign='RIGHT')
contact.setStyle(TableStyle([
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('LEFTPADDING', (0, 0), (-1, -1), 0),
    ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ('TOPPADDING', (0, 0), (-1, -1), 0),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
]))
header = Table([[
    [para('SOFTWARE ENGINEERING  |  TECHNICAL LEADERSHIP', 'Eyebrow'),
     para(PROFILE['name'], 'Name'),
     para(f"{PROFILE['role']}  |  {PROFILE['company']}", 'Role')],
    contact,
]], colWidths=[118*mm, width - 118*mm])
header.setStyle(TableStyle([
    ('VALIGN', (0, 0), (-1, -1), 'BOTTOM'),
    ('LEFTPADDING', (0, 0), (-1, -1), 0),
    ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ('TOPPADDING', (0, 0), (-1, -1), 0),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ('LINEBELOW', (0, 0), (-1, -1), 1.4, BLUE),
]))

story = [header, Spacer(1, 1.5*mm)]
story += section('Profile')
story.append(para(PROFILE['statement'], 'Summary'))

story += section('Experience')
for job in PROFILE['experience']:
    block = [title_row(job['role'], job['period']),
             Spacer(1, 1*mm),
             para(f"{job['organization']}  |  {job['context']}", 'Meta')]
    bullet_cells = []
    bullets = job['bullets']
    for index in range(0, len(bullets), 2):
        row = [Paragraph('&bull;&nbsp; ' + escape(plain(bullet)), styles['BodyBullet']) for bullet in bullets[index:index + 2]]
        if len(row) == 1:
            row.append('')
        bullet_cells.append(row)
    if bullet_cells:
        bullet_table = Table(bullet_cells, colWidths=[94*mm, 94*mm], hAlign='LEFT')
        bullet_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 3*mm),
            ('TOPPADDING', (0, 0), (-1, -1), 1),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
        ]))
        block.append(bullet_table)
    block.append(Spacer(1, 2*mm))
    story.append(KeepTogether(block))

story += section('Education')
for item in PROFILE['education']:
    note = f"{escape(plain(item['school']))}  |  <b>{escape(plain(item['note']))}</b>" if item['note'] == 'Reading for M.Sc.' else f"{escape(plain(item['school']))}  |  {escape(plain(item['note']))}"
    if item.get('transcriptUrl'):
        note += f"  |  <link href={quoteattr(item['transcriptUrl'])} color=\"#145da9\"><u>View transcript</u></link>"
    block = [title_row(item['degree'], item['period']),
             Paragraph(note, styles['Small']),
             Spacer(1, 1.8*mm)]
    story.append(KeepTogether(block))

story += section('Selected project work')
for project in PROFILE['projects']:
    block = [title_row(project['name'], project['period']),
             para(project['subtitle'], 'Meta'),
             para(project['description'], 'BodyCompact'),
             para('Technologies: ' + ', '.join(project['technologies']), 'Small'),
             Spacer(1, 2.2*mm)]
    story.append(KeepTogether(block))

story += section('Technical skills')
skill_rows = []
for group in PROFILE['skillGroups']:
    names = ', '.join(skill['name'] for skill in group['skills'])
    skill_rows.append([para(group['label'], 'SkillLabel'), para(names, 'SkillValue')])
skill_rows.append([para('Practices', 'SkillLabel'), para(', '.join(PROFILE['practices']), 'SkillValue')])
skills = Table(skill_rows, colWidths=[37*mm, width - 37*mm], hAlign='LEFT')
skills.setStyle(TableStyle([
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('LEFTPADDING', (0, 0), (-1, -1), 0),
    ('RIGHTPADDING', (0, 0), (-1, -1), 2*mm),
    ('TOPPADDING', (0, 0), (-1, -1), 1.4),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 1.4),
    ('LINEBELOW', (0, 0), (-1, -1), .25, RULE),
]))
story.append(skills)

story += section('Soft skills')
story.append(para('  |  '.join(PROFILE['softSkills']), 'BodyCompact'))

story += section('Credentials')
for credential in PROFILE['certifications']:
    parts = [credential['title'], credential['issuer'], credential['period']]
    story.append(para('  |  '.join(part for part in parts if part), 'Small'))

doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
print(f'Created {OUT} ({OUT.stat().st_size} bytes)')
