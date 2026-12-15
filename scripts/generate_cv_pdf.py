from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether, ListFlowable, ListItem
)
from xml.sax.saxutils import escape

OUT = Path('public/janith-ganepola-cv.pdf')
BLUE = colors.HexColor('#185eaa')
NAVY = colors.HexColor('#142b45')
BODY = colors.HexColor('#2c4054')
MUTED = colors.HexColor('#53697f')
RULE = colors.HexColor('#a8c7e8')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='Name', fontName='Helvetica-Bold', fontSize=25, leading=27, textColor=NAVY, spaceAfter=3))
styles.add(ParagraphStyle(name='Role', fontName='Helvetica-Bold', fontSize=10.5, leading=13, textColor=BLUE, spaceAfter=3))
styles.add(ParagraphStyle(name='ContactLine', fontName='Helvetica', fontSize=8.1, leading=10.2, textColor=MUTED))
styles.add(ParagraphStyle(name='SectionTitle', fontName='Helvetica-Bold', fontSize=9.2, leading=11, textColor=BLUE, spaceBefore=8, spaceAfter=4, uppercase=True))
styles.add(ParagraphStyle(name='Summary', fontName='Helvetica', fontSize=9.1, leading=12, textColor=BODY))
styles.add(ParagraphStyle(name='EntryTitle', fontName='Helvetica-Bold', fontSize=9.4, leading=11.3, textColor=NAVY, spaceAfter=1))
styles.add(ParagraphStyle(name='EntryMeta', fontName='Helvetica-Oblique', fontSize=8.3, leading=10, textColor=BLUE, spaceAfter=1))
styles.add(ParagraphStyle(name='BodyCompact', fontName='Helvetica', fontSize=8.2, leading=10.3, textColor=BODY))
styles.add(ParagraphStyle(name='Skills', fontName='Helvetica', fontSize=8.1, leading=10, textColor=BODY))
styles.add(ParagraphStyle(name='Small', fontName='Helvetica', fontSize=7.9, leading=9.6, textColor=MUTED))

def plain(value):
    return str(value).replace('—','-').replace('–','-').replace('’',"'").replace('·','/').replace('–','-')

def p(value, style='BodyCompact'):
    return Paragraph(escape(plain(value)), styles[style])

def heading(text):
    return [Paragraph(escape(text.upper()), styles['SectionTitle']),
            HRFlowable(width='100%', thickness=.65, color=RULE, spaceBefore=0, spaceAfter=4)]

doc = SimpleDocTemplate(
    str(OUT), pagesize=A4,
    rightMargin=15*mm, leftMargin=15*mm,
    topMargin=11*mm, bottomMargin=10*mm,
    title='Janith Ganepola - CV',
    author='Janith Ganepola',
    pageCompression=1,
)
story = []
story += [Paragraph('Janith Ganepola', styles['Name']),
          Paragraph('ASSOCIATE TECHNICAL LEAD  |  SyscoLABS Technologies (Pvt.) Ltd.', styles['Role']),
          Paragraph('Colombo, Sri Lanka  |  +94 71 389 3895  |  janithgan@gmail.com  |  linkedin.com/in/janithganepola  |  github.com/JanithGan', styles['ContactLine']),
          Spacer(1, 4)]
story += heading('Professional Summary')
summary = ('Software engineering and technical leadership professional with experience designing, developing, and supporting scalable, high-performance software systems. Skilled in solution design, REST and GraphQL API development, Node.js and Java microservices, React.js front-end development, event-driven systems, and production support. Delivers end-to-end product features through Agile engineering practices, maintainable software, and continuous improvement.')
story.append(p(summary, 'Summary'))

story += heading('Professional Experience')
profile_experience = [
    {
        'role':'Associate Technical Lead',
        'organization':'SyscoLABS Technologies (Pvt.) Ltd.',
        'period':'May 2022 - Present',
        'context':'Sysco Shop E-commerce / Customer Experience (US)',
        'bullets':[
            'Built and optimized GraphQL and REST APIs with Node.js and Java microservices for scalability and maintainability.',
            'Developed React.js front ends for ordering, checkout, and delivery workflows.',
            'Designed event-driven messaging systems for consistent, efficient data processing.',
            'Delivered product recommendation and order notification/email features to improve user engagement.',
            'Provided on-call production support, helping maintain 99% SLA site reliability.'
        ]
    },
    {
        'role':'Software Engineer Intern',
        'organization':'WSO2 Lanka (Pvt.) Ltd.',
        'period':'October 2020 - March 2021',
        'context':'Identity and Access Management (IAM)',
        'bullets':['Developed an Angular OAuth 2.0 / OpenID Connect (OIDC) authentication SDK for WSO2 Asgardeo cloud identity-as-a-service (IDaaS) integration.']
    }
]
for job in profile_experience:
    block = [Paragraph(f"<b>{escape(job['role'])}</b>  <font color='#185eaa'>| {escape(job['period'])}</font>", styles['EntryTitle']),
             p(job['organization'] + ' / ' + job['context'], 'EntryMeta')]
    for bullet in job['bullets']:
        block.append(Paragraph('&bull;&nbsp; ' + escape(plain(bullet)), styles['BodyCompact']))
    block.append(Spacer(1, 3))
    story.append(KeepTogether(block))

story += heading('Education')
for degree, school, period, note in [
    ('M.Sc. in Advanced Software Engineering','University of Westminster, UK','March 2024 - Present','Reading'),
    ('B.Sc. Engineering Honours (Electrical & Electronic)','University of Moratuwa, Sri Lanka','August 2017 - July 2022','CGPA 3.97/4.20 / Dean’s List'),
    ('G.C.E. Advanced Level Examination (Mathematics)','Nalanda College, Colombo 10, Sri Lanka','August 2016','District Rank 7 / Island Rank 23 / Z-Score 2.6931')
]:
    story.append(Paragraph(f"<b>{escape(plain(degree))}</b>  <font color='#185eaa'>| {escape(plain(period))}</font>", styles['EntryTitle']))
    story.append(p(school + ' / ' + note, 'Small'))

story += heading('Projects')
projects = [
    ('Sysco Shop E-commerce - Customer Experience (US)', 'Product engineering across GraphQL/REST APIs, React.js ordering and checkout workflows, event-driven messaging, product recommendations, order notifications, and production reliability. Technologies: Node.js, Java, GraphQL, REST, React.js, Kafka, Avro.'),
    ('WSO2 Asgardeo OAuth 2.0 / OIDC Authentication SDK', 'Developed an Angular authentication SDK for WSO2 Asgardeo cloud IDaaS integration. Technologies: Angular, OAuth 2.0, OpenID Connect, Identity and Access Management.')
]
for title, description in projects:
    story.append(Paragraph(escape(plain(title)), styles['EntryTitle']))
    story.append(p(description, 'BodyCompact'))
    story.append(Spacer(1, 2))

story += heading('Technical Skills')
for label, values in [
    ('Programming Languages','JavaScript, TypeScript, Java, Python, C/C++, Go'),
    ('Frameworks & APIs','Node.js, Express, Spring Boot, Apollo GraphQL, React.js, Angular, Redux'),
    ('Cloud & Data','AWS (EC2, S3, SQS, RDS), Google Cloud Platform (GCP), Firebase, SQL, NoSQL, Redis, Kafka, Avro'),
    ('DevOps, Testing & Tools','Docker, Kubernetes, Jenkins, GitHub Actions, Jest, JUnit, Git, Jira, GitHub Copilot, Claude, Cursor'),
    ('Practices','Agile, Scrum, Microservices, System Design, CI/CD, Agentic Development')
]:
    story.append(Paragraph(f'<b>{escape(label)}:</b> {escape(plain(values))}', styles['Skills']))

story += heading('Soft Skills')
story.append(p('Technical leadership, solution design, Agile collaboration, continuous learning, engineering excellence.', 'Skills'))

story += heading('Certifications & Professional Membership')
for title, issuer, period in [
    ('Associate Member (AMIE)','Institution of Engineers Sri Lanka (IESL)','2018 - Present'),
    ('IELTS English Proficiency - Band 8','', 'July 2023'),
    ('Google Cloud Platform Fundamentals','Cloud Infrastructure','July 2020')
]:
    line = title + ((' / ' + issuer) if issuer else '') + ' / ' + period
    story.append(p(line, 'Skills'))

def draw_white_background(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.white)
    canvas.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
    canvas.restoreState()

doc.build(story, onFirstPage=draw_white_background, onLaterPages=draw_white_background)
print(f'Created {OUT} ({OUT.stat().st_size} bytes)')
