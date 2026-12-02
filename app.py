"""Dashboard Grupo 6, PVD: pagamentos contestados (chargeback). Execução: python app.py"""
import os
import numpy as np
import pandas as pd
from dash import Dash, Input, Output, dash_table, dcc, html
import plotly.express as px
import plotly.graph_objects as go
from analytics import load_data, filter_data, resumir, aggregate_monthly, indicadores, EVENTO_3DS, LABELS

DF = load_data()
BG, PANEL, TEXT, MUTED = '#0b1426','#142139','#eef5ff','#9fb0cc'
RED, TEAL, BLUE, PURPLE, LINE = '#ff7284','#38d6c0','#83b5ff','#ad9cff','#273b59'
COLORS={'Contestada':RED,'Não contestada':TEAL}
app = Dash(__name__, title='PVD Grupo 6 | Pagamentos Contestados')
server = app.server
min_date, max_date=DF['data_hora'].min().date(), DF['data_hora'].max().date()
min_val=float(DF.valor_transacao.min()); max_val=float(DF.valor_transacao.max())


def br_number(x,decimals=0):
    return f'{x:,.{decimals}f}'.replace(',','X').replace('.',',').replace('X','.')


def money(x): return 'R$ '+br_number(x,2)


def base_fig(fig, height=410, y_suffix=None, margin=None):
    """Padroniza gráficos sem cortar eixos, rótulos ou legendas."""
    margins = dict(l=85, r=32, t=58, b=82)
    if margin:
        margins.update(margin)
    fig.update_layout(template='plotly_dark', paper_bgcolor=PANEL, plot_bgcolor=PANEL,
                      font=dict(family='Inter, Arial, sans-serif', color=TEXT, size=12),
                      margin=margins, height=height, autosize=True,
                      hovermode='closest', legend=dict(orientation='h', y=1.12, x=0),
                      colorway=[RED, TEAL, BLUE, PURPLE],
                      xaxis=dict(gridcolor=LINE, zerolinecolor=LINE, automargin=True),
                      yaxis=dict(gridcolor=LINE, zerolinecolor=LINE, automargin=True))
    if y_suffix:
        fig.update_yaxes(ticksuffix=y_suffix)
    return fig


def empty_fig(message='Nenhuma transação encontrada. Ajuste os filtros.'):
    fig=go.Figure()
    fig.add_annotation(text=message,x=.5,y=.5,xref='paper',yref='paper',showarrow=False,font=dict(color=MUTED,size=16))
    fig.update_xaxes(visible=False);fig.update_yaxes(visible=False)
    return base_fig(fig)


def figure_month(df):
    a=aggregate_monthly(df)
    if a.empty:return empty_fig()
    f=px.line(a,x='mes',y='taxa_pct',markers=True,custom_data=['transacoes','contestadas'],
              color_discrete_sequence=[TEAL])
    f.update_traces(hovertemplate='%{x|%m/%Y}<br>Taxa: %{y:.2f}%<br>Transações: %{customdata[0]:,}<br>Contestadas: %{customdata[1]:,}<extra></extra>',line=dict(width=3))
    f.add_vline(x=EVENTO_3DS.timestamp()*1000,line_dash='dash',line_color=PURPLE,annotation_text='3DS obrigatório no web',annotation_position='top left')
    f.update_xaxes(title='Mês da transação',tickformat='%b/%y');f.update_yaxes(title='Taxa de contestação (%)',rangemode='tozero')
    return base_fig(f, margin={'l': 80, 'b': 75, 't': 58})


def figure_web(df):
    sub=df[df.canal=='web']
    if sub.empty:return empty_fig('Sem transações no canal web com estes filtros.')
    a=aggregate_monthly(sub)
    f=go.Figure(go.Bar(x=a['mes'],y=a['taxa_pct'],marker_color=BLUE,customdata=np.column_stack([a['transacoes'],a['contestadas']]),
                      hovertemplate='%{x|%m/%Y}<br>Taxa web: %{y:.2f}%<br>N: %{customdata[0]}<br>Contestadas: %{customdata[1]}<extra></extra>',name='Web'))
    f.add_vline(x=EVENTO_3DS.timestamp()*1000,line_color=RED,line_dash='dash',annotation_text='3DS a partir de 01/04/2025',annotation_position='top left')
    f.update_xaxes(title='Mês da transação',tickformat='%b/%y');f.update_yaxes(title='Taxa de contestação no web (%)',rangemode='tozero')
    return base_fig(f, margin={'l': 80, 'b': 75, 't': 58})


def figure_channel(df):
    a=resumir(df,'canal').sort_values('taxa_pct')
    if a.empty:return empty_fig()
    f=go.Figure(go.Bar(y=a['canal'],x=a['taxa_pct'],orientation='h',marker_color=RED,
        text=[f'{v:.2f}%' for v in a['taxa_pct']],textposition='outside',
        customdata=np.column_stack([a['transacoes'],a['contestadas']]),
        hovertemplate='%{y}<br>Taxa: %{x:.2f}%<br>N: %{customdata[0]}<br>Contestadas: %{customdata[1]}<extra></extra>'))
    f.update_xaxes(title='Taxa de contestação (%)', rangemode='tozero')
    f.update_yaxes(title='Canal de pagamento')
    return base_fig(f, margin={'l': 120, 'r': 85, 't': 45, 'b': 70})


def figure_category(df):
    a=resumir(df,'categoria_estabelecimento').sort_values('taxa_pct')
    if a.empty:return empty_fig()
    f=go.Figure(go.Bar(y=a['categoria_estabelecimento'],x=a['taxa_pct'],orientation='h',marker_color=BLUE,
        text=[f'{v:.2f}%' for v in a['taxa_pct']],textposition='outside',
        hovertemplate='%{y}<br>Taxa: %{x:.2f}%<extra></extra>'))
    f.update_xaxes(title='Taxa de contestação (%)', rangemode='tozero')
    f.update_yaxes(title='Ramo do estabelecimento')
    return base_fig(f, margin={'l': 135, 'r': 85, 't': 45, 'b': 70})


def figure_heatmap(df):
    if df.empty:return empty_fig()
    pv=df.pivot_table(index='canal',columns='categoria_estabelecimento',values='contestada',aggfunc='mean')
    pv=pv.reindex(index=['aplicativo','web','maquininha','telefone'],fill_value=np.nan)
    f=go.Figure(go.Heatmap(x=pv.columns.to_list(),y=pv.index.to_list(),z=100*pv.values,
                           colorscale=[[0,'#18354e'],[.4,BLUE],[1,RED]],
                           colorbar=dict(title='Taxa (%)'),zmin=0,
                           hovertemplate='Canal: %{y}<br>Categoria: %{x}<br>Taxa: %{z:.2f}%<extra></extra>'))
    f.update_xaxes(title='Categoria do estabelecimento',tickangle=-30);f.update_yaxes(title='Canal')
    return base_fig(f, height=470, margin={'l': 90, 'r': 50, 't': 48, 'b': 128})


def figure_box(df):
    if df.empty:return empty_fig()
    # Amostras determinísticas apenas para o desenho dos pontos/box; quantis estatísticos sempre integrais
    sampled=pd.concat([x.sample(n=min(4000,len(x)),random_state=42) for _,x in df.groupby('situacao')]) if len(df)>9000 else df
    f=px.box(sampled,x='situacao',y='valor_transacao',color='situacao',color_discrete_map=COLORS,
             labels={'situacao':'Situação','valor_transacao':'Valor da transação (R$)'},points=False,
             category_orders={'situacao':['Não contestada','Contestada']})
    f.update_yaxes(type='log',title='Valor da transação (R$, escala log.)')
    f.update_xaxes(title='Resultado em até 90 dias'); f.update_layout(showlegend=False)
    return base_fig(f, margin={'l': 85, 'b': 80})


def figure_value(df):
    a=resumir(df,'faixa_valor')
    if a.empty:return empty_fig()
    a['faixa_valor']=pd.Categorical(a['faixa_valor'],categories=LABELS,ordered=True)
    a=a.sort_values('faixa_valor')
    f=go.Figure(go.Bar(x=a['faixa_valor'].astype(str),y=a['taxa_pct'],marker_color=PURPLE,
                       text=[f'{v:.1f}%' for v in a['taxa_pct']],textposition='outside',
                       customdata=a['transacoes'],hovertemplate='%{x}<br>Taxa: %{y:.2f}%<br>N: %{customdata}<extra></extra>'))
    f.update_xaxes(title='Faixa de valor (R$)',tickangle=-30)
    f.update_yaxes(title='Taxa de contestação (%)',rangemode='tozero')
    return base_fig(f, margin={'l': 86, 'b': 126, 'r': 38})


def figure_scatter(df):
    if df.empty:return empty_fig()
    # Somente a visualização da dispersão usa amostra por estrato, para desempenho.
    pts=pd.concat([g.sample(n=min(len(g),2500),random_state=42) for _,g in df.groupby('situacao')])
    f=px.scatter(pts,x='score_dispositivo',y='valor_transacao',color='situacao',
                 color_discrete_map=COLORS,opacity=.4,
                 labels={'score_dispositivo':'Score de confiança do dispositivo (0 a 1000)',
                         'valor_transacao':'Valor da transação (R$)','situacao':'Situação'},
                 category_orders={'situacao':['Não contestada','Contestada']})
    f.update_traces(marker=dict(size=6));f.update_yaxes(type='log',title='Valor da transação (R$, escala log.)')
    f.update_xaxes(title='Score de confiança do dispositivo (0 a 1000)')
    return base_fig(f, height=470, margin={'l': 85, 'b': 85, 't': 70})


# O dcc.Graph precisa de altura DEFINIDA no próprio componente. Sem isso, o modo
# responsive pode comprimir o gráfico até poucas dezenas de pixels (como ocorreu no Render).
GRAPH_HEIGHT = {'g-heatmap': 470, 'g-scatter': 470}

def panel(title, graph_id, subtitle=None):
    height = GRAPH_HEIGHT.get(graph_id, 410)
    return html.Section([
        html.H3(title),
        html.P(subtitle, className='graph-subtitle') if subtitle else None,
        dcc.Graph(
            id=graph_id,
            className='graph',
            style={'height': f'{height}px', 'minHeight': f'{height}px', 'width': '100%'},
            responsive=True,
            config={'displaylogo': False, 'responsive': True}
        )
    ], className='panel')


def metric(name,value,foot=None):
    return html.Div([html.Span(name,className='metric-label'),html.Strong(value,className='metric-value'),
                     html.Small(foot) if foot else None],className='metric')

app.layout=html.Div(className='shell',children=[
    html.Header([html.Div('PVD • PROJETO 2 • GRUPO 6',className='eyebrow'),
                 html.H1('Pagamentos sob análise'),
                 html.P('50 mil pagamentos aprovados • contestações em até 90 dias • 2024–2025',className='subtitle'),
                 html.Div('BASE REAL  ·  FRAUDE_PAGAMENTOS.CSV',className='tag')],className='masthead'),
    html.Section([html.Div([html.Label('Canal de pagamento'),dcc.Dropdown(id='canal',
                   options=[{'label':x.capitalize(),'value':x} for x in sorted(DF.canal.unique())],
                   value=sorted(DF.canal.unique()),multi=True,clearable=False)],className='filter-field'),
                  html.Div([html.Label('Categoria do estabelecimento'),dcc.Dropdown(id='categoria',
                   options=[{'label':x.capitalize(),'value':x} for x in sorted(DF.categoria_estabelecimento.unique())],
                   value=sorted(DF.categoria_estabelecimento.unique()),multi=True,clearable=False)],className='filter-field'),
                  html.Div([html.Label('Intervalo de datas'),dcc.DatePickerRange(id='datas',
                   min_date_allowed=min_date,max_date_allowed=max_date,start_date=min_date,end_date=max_date,
                   display_format='DD/MM/YYYY')],className='filter-field'),
                  html.Div([html.Label('Intervalo de valor (R$)'),
                   dcc.RangeSlider(id='valores',min=0,max=16000,step=50,value=[0,16000],
                      marks={0:'R$ 0',5000:'5 mil',10000:'10 mil',15000:'15 mil'},
                      tooltip={'placement':'bottom','always_visible':False})],className='filter-field')],className='filter-panel'),
    html.Div(id='stats',className='metrics'),
    html.Section([html.Div('01  /  EVOLUÇÃO',className='section-index'),
                  html.H2('Como a taxa de contestação evoluiu no tempo?'),
                  html.P('A linha tracejada marca a obrigatoriedade de 3DS no canal web, iniciada em 01/04/2025.',className='section-desc'),
                  html.Div([panel('Taxa mensal de contestação','g-mensal','Todas as transações filtradas • percentual por mês'),
                            panel('Canal web e mudança do 3DS','g-web','Percentual mensal apenas do canal web')],className='grid-two')],className='section'),
    html.Section([html.Div('02  /  COMPARAÇÃO',className='section-index'),
                  html.H2('Quais canais e estabelecimentos têm taxas mais altas?'),
                  html.Div([panel('Taxa por canal','g-canal','Compare percentuais, não apenas quantidades absolutas'),
                            panel('Taxa por categoria','g-categoria','Ramo de atividade do estabelecimento')],className='grid-two'),
                  panel('Matriz de taxas: canal × categoria','g-heatmap','Células sem observações podem ficar sem cor')],className='section'),
    html.Section([html.Div('03  /  VALORES',className='section-index'),
                  html.H2('Qual a relação entre valor e contestação?'),
                  html.Div([panel('Distribuição dos valores','g-box','Medianas e dispersão; eixo vertical em escala logarítmica'),
                            panel('Contestação por faixa de valor','g-faixas','Percentual de transações contestadas em cada faixa')],className='grid-two'),
                  panel('Dispersão: confiança do dispositivo × valor','g-scatter','Amostra determinística para fluidez visual; indicadores usam todos os registros')],className='section'),
    html.Section([html.Div('04  /  TABELA AGREGADA',className='section-index'),
                  html.H2('Estatísticas por grupo'),
                  html.Div([html.Label('Agrupar por'),dcc.Dropdown(id='agrupamento',value='canal',clearable=False,
                      options=[{'label':'Canal de pagamento','value':'canal'},
                               {'label':'Categoria do estabelecimento','value':'categoria_estabelecimento'},
                               {'label':'Bandeira','value':'bandeira'},
                               {'label':'Nível da conta','value':'nivel_conta'},
                               {'label':'UF do titular','value':'uf'}],style={'maxWidth':'360px'})],className='table-controls'),
                  html.Div(id='table-aggregate',className='table-wrap')],className='section'),
    html.Section([html.Div('05  /  DADOS ORIGINAIS',className='section-index'),
                  html.H2('Amostra das 18 colunas do dataset'),
                  html.P('A visualização abaixo preserva as variáveis originais, inclusive o identificador da transação.',className='section-desc'),
                  html.Div(id='table-raw',className='table-wrap')],className='section'),
    html.Footer('Fonte: dataset fraude_pagamentos.csv, fornecido na disciplina PVD. “Contestada” não significa necessariamente fraude comprovada. • Eduardo Eudoro Lemos de Oliveira • Eduardo Marcondes Nunes de Matos • Miguel Kauã de Pietro')
])


@app.callback(Output('stats','children'),Output('g-mensal','figure'),Output('g-web','figure'),
              Output('g-canal','figure'),Output('g-categoria','figure'),Output('g-heatmap','figure'),
              Output('g-box','figure'),Output('g-faixas','figure'),Output('g-scatter','figure'),
              Output('table-aggregate','children'),Output('table-raw','children'),
              Input('canal','value'),Input('categoria','value'),Input('datas','start_date'),
              Input('datas','end_date'),Input('valores','value'),Input('agrupamento','value'))
def refresh(channels,categories,start,end,amount,group_by):
    subset=filter_data(DF,channels,start,end,amount[0],amount[1],categories)
    a=indicadores(subset)
    cards=[metric('TRANSAÇÕES',br_number(a['transacoes'])),
           metric('CONTESTADAS',br_number(a['contestadas'])),
           metric('TAXA DE CONTESTAÇÃO',br_number(a['taxa_pct'],2)+'%'),
           metric('VALOR CONTESTADO',money(a['valor_contestado']),'Valor associado a chargebacks; não é prejuízo confirmado')]
    ag=resumir(subset,group_by)
    rows=[{group_by: str(row[group_by]),'Transações':br_number(row['transacoes']),
           'Contestadas':br_number(row['contestadas']), 'Taxa (%)':br_number(row['taxa_pct'],2)+'%',
           'Valor total (R$)':money(row['valor_total']),
           'Valor contestado (R$)':money(row['valor_contestado'])} for _,row in ag.iterrows()]
    cols=[{'name':group_by.replace('_',' ').capitalize(),'id':group_by}]+[{'name':k,'id':k} for k in ('Transações','Contestadas','Taxa (%)','Valor total (R$)','Valor contestado (R$)')]
    common={'style_header':{'backgroundColor':'#1b2b46','fontWeight':'bold','color':'#eef5ff'},
        'style_cell':{'backgroundColor':'#142139','color':'#eef5ff','fontFamily':'Arial','border':'1px solid #273b59','padding':'11px','textAlign':'left','whiteSpace':'normal','minWidth':'110px'},
        'style_table':{'overflowX':'auto'},'page_size':12}
    t_agg=dash_table.DataTable(columns=cols,data=rows,sort_action='native',**common)
    original_cols=['id_transacao','data_hora','valor_transacao','categoria_estabelecimento','canal','bandeira',
                   'nivel_conta','uf','idade_titular','dias_desde_cadastro','num_transacoes_24h',
                   'num_dispositivos_30d','distancia_km_ultima','tempo_desde_ultima_min',
                   'num_tentativas_senha_24h','limite_cartao','score_dispositivo','contestada']
    raw=subset[original_cols].head(60).copy()
    raw['data_hora']=raw['data_hora'].dt.strftime('%d/%m/%Y %H:%M')
    t_raw=dash_table.DataTable(data=raw.to_dict('records'),columns=[{'name':c,'id':c} for c in original_cols],page_size=8,sort_action='native',**{k:v for k,v in common.items() if k!='page_size'})
    return (cards,figure_month(subset),figure_web(subset),figure_channel(subset),figure_category(subset),
            figure_heatmap(subset),figure_box(subset),figure_value(subset),figure_scatter(subset),t_agg,t_raw)


if __name__=='__main__':
    app.run(host='0.0.0.0',port=int(os.getenv('PORT','8050')),debug=False)