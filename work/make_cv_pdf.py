import sys
sys.path.insert(0, 'work/vendor')
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import simpleSplit
from pathlib import Path

out = Path('public/janith-ganepola-cv.pdf')
W, H = A4
c = canvas.Canvas(str(out), pagesize=A4, pageCompression=1)
c.setTitle('Janith Ganepola - CV')
c.setAuthor('Janith Ganepola')
ink=HexColor('#18251d'); green=HexColor('#35694d'); accent=HexColor('#b9ed7d'); muted=HexColor('#647269'); soft=HexColor('#edf3e9'); faint=HexColor('#d5e0d2')
# Header band and sidebar
c.setFillColor(white); c.rect(0,0,W,H,stroke=0,fill=1)
c.setFillColor(ink); c.rect(0,H-112,W,112,stroke=0,fill=1)
c.setFillColor(accent); c.rect(0,H-112,8,112,stroke=0,fill=1)
c.setFillColor(soft); c.rect(0,0,190,H-112,stroke=0,fill=1)
def toptext(x,y,s,font='Helvetica',size=9,color=ink):
    c.setFillColor(color); c.setFont(font,size); c.drawString(x,H-y-size,s)
def lines(x,y,s,width,font='Helvetica',size=8.2,leading=11,color=ink):
    c.setFillColor(color); c.setFont(font,size)
    chunks=simpleSplit(s,font,size,width)
    for i,line in enumerate(chunks): c.drawString(x,H-y-size-i*leading,line)
    return y+len(chunks)*leading
def rule(x,y,w,color=accent):
    c.setStrokeColor(color); c.setLineWidth(.8); c.line(x,H-y,x+w,H-y)
def section(x,y,title,w):
    toptext(x,y,title.upper(),'Helvetica-Bold',8,green); rule(x,y+13,w); return y+20

# Header
toptext(34,24,'Janith Ganepola','Helvetica-Bold',27,white)
toptext(36,61,'ASSOCIATE TECHNICAL LEAD','Helvetica-Bold',9,accent)
toptext(36,80,'SyscoLABS Technologies (Pvt.) Ltd.  /  Colombo, Sri Lanka','Helvetica',9,HexColor('#d6dfd6'))
toptext(410,28,'SOFTWARE','Helvetica-Bold',8,accent); toptext(410,42,'ENGINEERING','Helvetica-Bold',8,accent); toptext(410,56,'TECH LEADERSHIP','Helvetica-Bold',8,accent); toptext(410,77,'COLOMBO, LK / UTC+05:30','Courier',6.5,HexColor('#d6dfd6'))

# Left column
x=30; w=135; y=132
y=section(x,y,'Contact',w)
for s in ['janithgan@gmail.com','+94 71 389 3895','Colombo, Sri Lanka']:
    y=lines(x,y,s,w,size=8.15,leading=10.5)+2
toptext(x,y,'LINKEDIN','Helvetica-Bold',6.5,muted); y+=10
y=lines(x,y,'linkedin.com/in/janithganepola',w,'Helvetica',7.0,9,green)+3
toptext(x,y,'GITHUB','Helvetica-Bold',6.5,muted); y+=10
y=lines(x,y,'github.com/JanithGan',w,'Helvetica',7.0,9,green)+11

groups=[('Languages','JavaScript, TypeScript, Java, Python, C/C++, Go'),('Frameworks','Node.js, Express, Spring Boot, Apollo GraphQL, React, Angular, Redux'),('Cloud & data','AWS (EC2, S3, SQS, RDS), GCP, Firebase, SQL/NoSQL, Redis, Kafka, Avro'),('Tools & practices','Docker, Kubernetes, Jenkins, GitHub Actions, Jest, JUnit, Git, Jira, Copilot, Claude, Cursor. Agile, Scrum, Microservices, System Design, CI/CD, Agentic Development')]
for label,content in groups:
    y=section(x,y,label,w); y=lines(x,y,content,w,size=7.7,leading=10)+8

y=section(x,y,'Education',w)
for title,detail,period,note in [
 ('M.Sc. Advanced Software Engineering','University of Westminster, UK','Mar 2024-Present','Reading'),
 ('B.Sc. Engineering Honours','Electrical & Electronic / University of Moratuwa','Aug 2017-Jul 2022','CGPA 3.97/4.20 / Dean’s List'),
 ('G.C.E. Advanced Level (Maths)','Nalanda College, Colombo','Aug 2016','District Rank 7 / Island Rank 23')]:
    y=lines(x,y,title,w,'Helvetica-Bold',8,10)+1
    y=lines(x,y,detail,w,'Helvetica-Oblique',7.3,9.2,green)+1
    y=lines(x,y,period+' / '+note,w,'Helvetica',7.0,9,muted)+7

# Main column
rx=220; rw=W-rx-30; y=132
y=section(rx,y,'Profile',rw)
summary=('Results-oriented engineer experienced in designing, developing, and supporting scalable, high-performance software systems. Combines technical leadership and solution design with a record of delivering business-critical, end-to-end solutions. Promotes engineering excellence through Agile practices, continuous learning, and effective adoption of new technology.')
y=lines(rx,y,summary,rw,size=8.7,leading=12)+9
y=section(rx,y,'Experience',rw)
toptext(rx,y,'Associate Technical Lead','Helvetica-Bold',9.5,ink); toptext(rx+208,y,'MAY 2022 - PRESENT','Courier',6.8,green); y+=12
toptext(rx,y,'SyscoLABS Technologies (Pvt.) Ltd.','Helvetica-Oblique',8.4,green); y+=11
y=lines(rx,y,'Sysco Shop E-commerce / Customer Experience (US)',rw,'Helvetica',7.1,9,muted)+4
bullets=[
 'Built and optimized GraphQL/REST APIs in Node.js and Java microservices for scalability and maintainability.',
 'Developed React.js frontends, enhancing ordering, checkout, and delivery workflows.',
 'Designed event-driven messaging for consistent, efficient data processing.',
 'Delivered product recommendations and order notifications/emails to improve user engagement.',
 'Provided on-call support and helped maintain 99% SLA site reliability.'
]
for item in bullets:
    toptext(rx,y,'-','Helvetica-Bold',8,green); y=lines(rx+10,y,item,rw-10,size=8.1,leading=10.3)+2
y+=5
toptext(rx,y,'Software Engineer Intern','Helvetica-Bold',9,ink); toptext(rx+208,y,'OCT 2020 - MAR 2021','Courier',6.7,green); y+=12
toptext(rx,y,'WSO2 Lanka (Pvt.) Ltd. / Identity and Access Management','Helvetica-Oblique',7.5,green); y+=12
toptext(rx,y,'-','Helvetica-Bold',8,green); y=lines(rx+10,y,'Developed an Angular OAuth/OIDC authentication SDK for WSO2 Asgardeo cloud IDaaS integration.',rw-10,size=8.0,leading=10)+10

y=section(rx,y,'Certifications & membership',rw)
for title,detail,date in [
 ('Associate Member (AMIE)','Institution of Engineers Sri Lanka (IESL)','2018 - PRESENT'),
 ('IELTS English Proficiency / Band 8','', 'JUL 2023'),
 ('Google Cloud Platform Fundamentals','Cloud Infrastructure','JUL 2020')]:
    toptext(rx,y,title,'Helvetica-Bold',8.3,ink); c.setFont('Courier',6.9); c.setFillColor(green); c.drawRightString(W-30,H-y-7,date); y+=10
    if detail: y=lines(rx,y,detail,rw,size=7.5,leading=9.2,color=muted)+5
    else: y+=4

# A restrained bottom rule, page marker and content-fit safety
rule(rx,805,W-rx-30,faint)
toptext(rx,813,'B.Sc. Eng. (Hons)  /  AMIE (SL)','Courier',6.5,muted)
c.drawRightString(W-30,H-813-6.5,'COLOMBO, LK')
c.showPage(); c.save()
print(f'Created {out} ({out.stat().st_size} bytes); last content y={y:.1f}; safe footer at 805')
