from pathlib import Path
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,KeepTogether
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
import re,html
P=Path(__file__).resolve().parents[1]
source=(P/'entrega'/'roteiro_apresentacao_15min.md').read_text(encoding='utf-8')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='XXTitle',fontName='Helvetica-Bold',fontSize=21,leading=25,spaceAfter=13,textColor=colors.HexColor('#0b1426')))
styles.add(ParagraphStyle(name='XXHead',fontName='Helvetica-Bold',fontSize=12,leading=17,spaceBefore=13,spaceAfter=7,textColor=colors.HexColor('#132e54')))
styles.add(ParagraphStyle(name='XXBody',fontName='Helvetica',fontSize=9.5,leading=15,spaceAfter=9,textColor=colors.HexColor('#1b2d44')))
styles.add(ParagraphStyle(name='XXSub',fontName='Helvetica-Bold',fontSize=10,leading=14,spaceBefore=9,spaceAfter=4,textColor=colors.HexColor('#087e79')))
styles.add(ParagraphStyle(name='XXSmall',fontName='Helvetica',fontSize=8.5,leading=12,spaceAfter=4,textColor=colors.HexColor('#50627a')))
def markup(s):
 s=html.escape(s)
 s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
 s=re.sub(r'`(.+?)`',r'<font face="Courier">\1</font>',s)
 return s
pages=[]
parts=re.split(r'(?m)^## ',source)
intro=parts[0].replace('# Roteiro da apresentação — Projeto 2 de PVD, Grupo 6','').strip()
for ix,part in enumerate(parts):
 if ix==0:continue
 name,_,content=part.partition('\n')
 if name.startswith('Verificação antes de apresentar'):
  for item in content.splitlines():
   if item.lstrip().startswith('- '): pages[-1].append(Paragraph('•  '+markup(item.lstrip('- ')),styles['XXSmall']))
  continue
 page=[Paragraph('PROJETO 2 PVD  ·  GRUPO 6',styles['XXSmall']),Paragraph(markup(name),styles['XXTitle'])]
 for paragraph in content.split('\n\n'):
  paragraph=paragraph.strip()
  if not paragraph:continue
  if paragraph.startswith('### '):page.append(Paragraph(markup(paragraph[4:]),styles['XXHead']))
  elif paragraph.startswith('- '):
   for item in paragraph.splitlines():page.append(Paragraph('•  '+markup(item.lstrip('- ')),styles['XXSmall']))
  else: page.append(Paragraph(markup(paragraph.replace('**Na tela:**','Na tela:')),styles['XXBody']))
 pages.append(page)

doc=SimpleDocTemplate(str(P/'entrega'/'roteiro_apresentacao_15min.pdf'),pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=19*mm,bottomMargin=18*mm)
def foot(canvas,doc):
 canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#64758a'));canvas.drawString(20*mm,12*mm,'Grupo 6 | Dashboard Dash/Plotly - dados reais');canvas.drawRightString(A4[0]-20*mm,12*mm,f'Pág. {doc.page}')
flow=[]
for i,p in enumerate(pages):
 if i:flow.append(PageBreak())
 flow+=p
# O bloco "Verificação" fica na última página do roteiro.
doc.build(flow,onFirstPage=foot,onLaterPages=foot)
print(P/'entrega'/'roteiro_apresentacao_15min.pdf')
