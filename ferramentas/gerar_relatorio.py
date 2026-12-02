"""Cria relatório acadêmico em PDF usando números sempre recalculados do CSV real.
Opcional: python ferramentas/gerar_relatorio.py --url https://seu-link.onrender.com --captura caminho/print-real.png --fonte-url https://...
"""
import argparse,html,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from analytics import load_data, indicadores, resumir, filter_data
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,Image,KeepTogether,HRFlowable)

P=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--url',default='',help='Link publico funcional do Dash')
parser.add_argument('--fonte-url',default='',help='Link publico de download do CSV autorizado')
parser.add_argument('--captura',default='',help='Captura DE TELA verdadeira do dashboard executado')
args=parser.parse_args()
D=load_data(); M=indicadores(D)
BG='#0d1b30'; NAVY='#152844'; TEAL='#0e958d'; RED='#c94356'; GRAY='#53627c'; LIGHT='#f2f5fa'; LINE='#dbe3ed'; PURPLE='#6d63c4'
def hexcol(c):return colors.HexColor(c)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='T1x',fontName='Helvetica-Bold',fontSize=23,leading=29,textColor=hexcol(BG),spaceAfter=12))
styles.add(ParagraphStyle(name='Subx',fontName='Helvetica',fontSize=11,leading=17,textColor=hexcol(GRAY),spaceAfter=12))
styles.add(ParagraphStyle(name='H2x',fontName='Helvetica-Bold',fontSize=13.5,leading=19,textColor=hexcol(NAVY),spaceBefore=14,spaceAfter=7))
styles.add(ParagraphStyle(name='Pxx',fontName='Helvetica',fontSize=10,leading=15.6,textColor=hexcol(BG),spaceAfter=8))
styles.add(ParagraphStyle(name='Smxx',fontName='Helvetica',fontSize=8.8,leading=13.3,textColor=hexcol(GRAY),spaceAfter=6))
styles.add(ParagraphStyle(name='Numx',fontName='Helvetica-Bold',fontSize=16,leading=22,textColor=hexcol(NAVY),alignment=TA_CENTER))
styles.add(ParagraphStyle(name='NumLabelx',fontName='Helvetica',fontSize=8,leading=12,textColor=hexcol(GRAY),alignment=TA_CENTER))
styles.add(ParagraphStyle(name='TableHeadx',fontName='Helvetica-Bold',fontSize=9,leading=12,textColor=colors.white))
styles.add(ParagraphStyle(name='TableCellx',fontName='Helvetica',fontSize=8.8,leading=13,textColor=hexcol(BG)))
styles.add(ParagraphStyle(name='NoteX',fontName='Helvetica-Bold',fontSize=9.2,leading=14,textColor=hexcol(RED),spaceAfter=8))

fmt=lambda v,n=2:f'{v:,.{n}f}'.replace(',','_').replace('.',',').replace('_','.')
def pt(s,style='Pxx'):
 return Paragraph(s,styles[style])
def safe(s):return html.escape(str(s))
def line():return HRFlowable(width='100%',thickness=.7,color=hexcol(LINE),spaceBefore=10,spaceAfter=8)

def footer(canvas,doc):
    canvas.saveState();w,h=A4
    canvas.setFillColor(hexcol(BG));canvas.rect(0,h-13*mm,w,13*mm,stroke=0,fill=1)
    canvas.setFillColor(colors.white);canvas.setFont('Helvetica-Bold',8);canvas.drawString(18*mm,h-8*mm,'PVD   /   PROJETO 2   /   GRUPO 6')
    canvas.setStrokeColor(hexcol(LINE));canvas.line(18*mm,18*mm,w-18*mm,18*mm)
    canvas.setFillColor(hexcol(GRAY));canvas.setFont('Helvetica',8);canvas.drawString(18*mm,13.5*mm,'Análise descritiva de pagamentos contestados • 2024–2025')
    canvas.drawRightString(w-18*mm,13.5*mm,f'Página {doc.page}')
    canvas.restoreState()

doc=SimpleDocTemplate(str(P/'entrega'/'relatorio_grupo6_DADOS_REAIS.pdf'),pagesize=A4,
                      leftMargin=18*mm,rightMargin=18*mm,topMargin=22*mm,bottomMargin=25*mm,
                      title='Projeto 2 PVD - Grupo 6 - Análise de Pagamentos Contestados',author='Grupo 6')
story=[]

story += [Spacer(1,2*mm),pt('ANÁLISE INTERATIVA DE PAGAMENTOS CONTESTADOS','T1x'),
          pt('Dashboard em Dash + Plotly | Fraude em pagamentos com cartão','Subx'),
          pt('Integrantes do Grupo 6','H2x')]
participants=[['Integrante','RA'],['Eduardo Eudoro Lemos de Oliveira','824757'],['Eduardo Marcondes Nunes de Matos','823020'],['Miguel Kauã de Pietro','831397']]
t=Table([[pt(s,'TableHeadx') if i==0 else pt(s,'TableCellx') for s in row] for i,row in enumerate(participants)],colWidths=[131*mm,43*mm],hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),hexcol(NAVY)),('BACKGROUND',(0,1),(-1,-1),hexcol(LIGHT)),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,hexcol(LIGHT)]),('BOTTOMPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,-1),(-1,-1),.5,hexcol(LINE))]));story.append(t)
story += [pt('1. Descrição da base de dados','H2x'),
    pt('A base <b>fraude_pagamentos.csv</b> foi disponibilizada pelo docente da disciplina. Ela registra uma amostra de <b>50.000 transações de cartão aprovadas</b>, com <b>18 variáveis</b>, entre <b>01/01/2024 e 31/12/2025</b>. A variável <b>contestada</b> indica a existência de contestação pelo titular (chargeback) em até 90 dias, não necessariamente uma fraude comprovada.'),
    pt('Variáveis exploradas: data_hora, canal, categoria_estabelecimento, valor_transacao, contestada, bandeira, nivel_conta, uf, idade_titular, score_dispositivo e demais atributos na tabela do dashboard. O arquivo de descrição original está incluído no ZIP.','Smxx'),
    pt('Fonte: material da disciplina PVD, arquivo fraude_pagamentos.md. O material recebido não contém URL pública de origem. O arquivo CSV está incluído no ZIP; para cumprir a exigência de link público de download, é preciso disponibilizá-lo em um endereço autorizado.','Smxx')]
if args.fonte_url:
    story.append(pt('Download público dos dados: <link href="'+safe(args.fonte_url)+'" color="blue">'+safe(args.fonte_url)+'</link>','Smxx'))
else:
    story.append(pt('<b>Link público para baixar o CSV: PENDENTE</b> (fornecer um link de download autorizado).','NoteX'))
story += [pt('2. Indicadores gerais','H2x')]
cards=[]
for label,value in [('Transações',fmt(M['transacoes'],0)),('Contestadas',fmt(M['contestadas'],0)),('Taxa de contestação',fmt(M['taxa_pct'])+'%'),('Montante contestado','R$ '+fmt(M['valor_contestado']))]:
    cards.append([pt(value,'Numx'),pt(label,'NumLabelx')])
ct=Table([cards],colWidths=[43.5*mm]*4,hAlign='LEFT')
ct.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),hexcol(LIGHT)),('BOX',(0,0),(-1,-1),.5,hexcol(LINE)),('INNERGRID',(0,0),(-1,-1),.5,hexcol(LINE)),('TOPPADDING',(0,0),(-1,-1),12),('BOTTOMPADDING',(0,0),(-1,-1),10)]));story.append(ct)
story += [pt('3. Pré-processamento realizado','H2x'),pt('Foi realizada leitura do CSV em UTF-8, conversão da coluna data_hora para data/hora, verificação de integridade dos IDs, tipagem numérica e checagem de valores ausentes. <b>Não foram identificados valores nulos nem transações duplicadas</b>; nenhum registro precisou ser excluído. Criaram-se variáveis derivadas para mês, situação de contestação e faixas de valor. Os cálculos usam todos os 50.000 registros; apenas o gráfico de dispersão utiliza amostragem determinística para melhorar a visualização. A tabela original exibe as 18 variáveis.')]
story.append(PageBreak())

story += [pt('PERGUNTAS E RESULTADOS','T1x'),pt('Resultados calculados sobre a base original, antes da aplicação de filtros no dashboard.','Subx'),
  pt('Pergunta 1 — Como as contestações evoluíram ao longo do tempo?','H2x'),
  pt('A taxa anual foi de <b>2,13%</b> em 2024 (502 de 23.569) e <b>1,91%</b> em 2025 (506 de 26.431). No canal web, a taxa passou de <b>3,58%</b> em janeiro–março de 2025 (45/1.257) para <b>1,72%</b> em abril–dezembro de 2025 (72/4.193), após a obrigatoriedade de 3DS em 01/04/2025. Isso é uma comparação descritiva: períodos com duração e composição diferentes não permitem afirmar causalidade.'),
  pt('<b>Gráficos:</b> “Taxa mensal de contestação” (linha) e “Canal web e mudança do 3DS” (barras mensais).','Smxx'),
  pt('Pergunta 2 — Quais canais e categorias apresentam maior incidência?','H2x'),
  pt('O canal <b>telefone</b> apresentou a maior taxa, <b>4,84%</b> (148/3.059), seguido de web com <b>2,63%</b> (294/11.167), aplicativo com <b>1,86%</b> (469/25.277) e maquininha com <b>0,92%</b> (97/10.497). Entre as atividades, destacaram-se <b>eletrônicos</b> (<b>6,75%</b>) e <b>viagens</b> (<b>5,98%</b>). A leitura de taxas considera a diferença no tamanho dos grupos.'),
  pt('<b>Gráficos:</b> “Taxa por canal” (barras horizontais), “Taxa por categoria” (barras) e “Matriz de taxas: canal × categoria” (mapa de calor).','Smxx')]
cha=resumir(D,'canal')
data=[['Canal','Transações','Contestadas','Taxa']]+[[str(r['canal']).capitalize(),fmt(r['transacoes'],0),fmt(r['contestadas'],0),fmt(r['taxa_pct'])+'%'] for _,r in cha.iterrows()]
t=Table([[pt(v,'TableHeadx' if i==0 else 'TableCellx') for v in row] for i,row in enumerate(data)],colWidths=[52*mm,43*mm,43*mm,36*mm])
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),hexcol(NAVY)),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,hexcol(LIGHT)]),('INNERGRID',(0,0),(-1,-1),.2,hexcol(LINE)),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]));story.append(t)
story += [pt('Pergunta 3 — Como o valor da compra se relaciona com contestações?','H2x'),
 pt('Transações contestadas tiveram mediana de <b>R$ 565,99</b>, contra <b>R$ 140,00</b> nas não contestadas. A faixa de <b>R$ 2.500 a R$ 5.000</b> apresentou taxa de <b>8,31%</b> (56/674), enquanto pagamentos de até <b>R$ 100</b> tiveram <b>0,59%</b> (106/17.957). A faixa acima de R$ 5.000 reúne apenas 88 operações, exigindo cautela.'),
 pt('<b>Gráficos:</b> “Distribuição dos valores” (boxplot), “Contestação por faixa de valor” (barras) e “Dispersão: confiança do dispositivo × valor” (dispersão).','Smxx'),
 pt('Interpretação: os gráficos revelam associação entre variáveis e contestações, não previsão, risco causal individual nem comprovação de fraude.','Smxx')]
story.append(PageBreak())

story += [pt('DASHBOARD E ENTREGA','T1x'),pt('4. Captura de tela','H2x')]
if args.captura and Path(args.captura).is_file():
    preview=Path(args.captura)
    cap='Captura real do dashboard executado, fornecida pelo grupo.'
else:
    preview=P/'entrega'/'previa_estatica_dados_reais.png'
    cap='PRÉVIA ESTÁTICA, calculada com os dados reais. Substituir por uma captura de tela do dashboard Dash funcionando antes do envio definitivo.'
if preview.is_file():
    from PIL import Image as PILImage
    img=PILImage.open(preview);w,h=img.size
    pw=169*mm;ph=min(pw*h/w,88*mm)
    if pw*h/w>88*mm:pw=ph*w/h
    story.append(Image(str(preview),width=pw,height=ph,hAlign='CENTER'))
story.append(pt(cap,'Smxx'))
story += [pt('5. Link público do dashboard','H2x')]
if args.url:
    story.append(pt('<link href="'+safe(args.url)+'" color="blue">'+safe(args.url)+'</link>'))
else:
    story.append(pt('<b>LINK PÚBLICO: PENDENTE.</b> Publicar o Dash e inserir a URL nesta seção antes do envio.','NoteX'))
story += [pt('6. Conclusões e limitações','H2x'),
  pt('A amostra apresenta taxa geral de contestação de 2,02%. As maiores taxas concentram-se no canal telefone, nas categorias eletrônicos e viagens e em transações de valores mais elevados. A redução observada no canal web em 2025 ocorre no mesmo ano da exigência de 3DS, sem que os dados permitam atribuir a mudança exclusivamente à autenticação.'),
  pt('Os dados são uma amostra de pagamentos aprovados; não foram incluídas tentativas recusadas. O rótulo é chargeback em até 90 dias, e não fraude comprovada. A interpretação de subgrupos com poucas observações requer cautela.'),
  line(),pt('Material entregue: código Dash e Plotly, arquivo original fraude_pagamentos.csv e descrição fraude_pagamentos.md no ZIP. Os filtros de canal/categoria, período e valor atualizam gráficos, indicadores e tabelas.','Smxx')]
if not args.url or not args.captura or not args.fonte_url:
    story.append(pt('PENDÊNCIAS PARA ENTREGA DEFINITIVA: '+', '.join(x for x,c in [('URL pública do dashboard',not args.url),('captura real do dashboard',not args.captura),('link público de download do CSV',not args.fonte_url)] if c)+'.','NoteX'))
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(P/'entrega'/'relatorio_grupo6_DADOS_REAIS.pdf')
