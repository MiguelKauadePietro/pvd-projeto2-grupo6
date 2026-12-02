"""Prévia estática para inspeção; NÃO é captura de tela do dashboard Dash."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from analytics import load_data, aggregate_monthly, resumir, LABELS
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import gridspec
import matplotlib.dates as mdates
import pandas as pd

D=load_data()
BG='#0b1426';PANEL='#142139';TEXT='#eef5ff';MUTED='#9fb0cc';RED='#ff7284';TEAL='#38d6c0';BLUE='#83b5ff';PURPLE='#ad9cff';GRID='#273b59'
fig=plt.figure(figsize=(14.6,11),facecolor=BG)
gs=gridspec.GridSpec(4,2,figure=fig,height_ratios=[.92,.78,2.2,2.2],left=.055,right=.965,top=.97,bottom=.07,wspace=.16,hspace=.44)
axhead=fig.add_subplot(gs[0,:]);axhead.set_axis_off();axhead.text(0,.78,'PVD  /  PROJETO 2  /  GRUPO 6',color=TEAL,fontweight='bold',fontsize=11,transform=axhead.transAxes)
axhead.text(0,.27,'Pagamentos sob análise',color=TEXT,fontsize=28,fontweight='bold',transform=axhead.transAxes)
axhead.text(0,-.02,'Transações aprovadas de 2024–2025; contestações em até 90 dias.',color=MUTED,fontsize=12,transform=axhead.transAxes)
axstats=fig.add_subplot(gs[1,:]);axstats.set_axis_off()
metrics=[('TRANSAÇÕES','50.000'),('CONTESTADAS','1.008'),('TAXA DE CONTESTAÇÃO','2,02%'),('VALOR CONTESTADO','R$ 894.754,41')]
for i,(label,value) in enumerate(metrics):
    x=i*.253
    r=plt.Rectangle((x,.08),.232,.9,transform=axstats.transAxes,facecolor=PANEL,edgecolor=GRID,linewidth=1.5)
    axstats.add_patch(r)
    axstats.text(x+.016,.70,label,color=MUTED,fontsize=9,fontweight='bold',transform=axstats.transAxes)
    axstats.text(x+.016,.26,value,color=TEXT,fontsize=19,fontweight='bold',transform=axstats.transAxes)

def setup(ax,title,subtitle):
    ax.set_facecolor(PANEL)
    ax.set_title(title,loc='left',color=TEXT,fontweight='bold',fontsize=15,pad=20)
    ax.text(0,1.01,subtitle,transform=ax.transAxes,ha='left',color=MUTED,fontsize=9)
    ax.tick_params(axis='both',colors=TEXT,labelsize=9)
    for spine in ax.spines.values():spine.set_color(GRID)
    ax.grid(axis='x',color=GRID,alpha=.6);ax.set_axisbelow(True)

ax1=fig.add_subplot(gs[2,0]); setup(ax1,'01 · Evolução mensal','Taxa de contestação de todas as transações')
m=aggregate_monthly(D)
ax1.plot(m.mes,m.taxa_pct,color=TEAL,marker='o',linewidth=2.3,markersize=3.8)
ax1.axvline(pd.Timestamp('2025-04-01'),color=RED,ls='--',linewidth=1.5)
ax1.text(pd.Timestamp('2025-04-01'),ax1.get_ylim()[1]*.94,'  3DS web',color=RED,fontsize=9)
ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=3));ax1.xaxis.set_major_formatter(mdates.DateFormatter('%m/%y'))
ax1.set_ylabel('Taxa (%)',color=MUTED)
ax1.grid(axis='y',color=GRID,alpha=.5)

ax2=fig.add_subplot(gs[2,1]);setup(ax2,'02 · Comparação de canais','Percentual de contestações por canal')
a=resumir(D,'canal').sort_values('taxa_pct')
ax2.barh(a.canal,a.taxa_pct,color=RED,height=.65);ax2.set_xlim(0,6.4)
ax2.set_xlabel('Taxa (%)',color=MUTED)
for i,v in enumerate(a.taxa_pct):ax2.text(v+.08,i,f'{v:.2f}%',va='center',color=TEXT,fontsize=9)

ax3=fig.add_subplot(gs[3,0]);setup(ax3,'03 · Categorias de estabelecimento','Taxa de contestação por atividade')
a=resumir(D,'categoria_estabelecimento').sort_values('taxa_pct')
ax3.barh(a.categoria_estabelecimento,a.taxa_pct,color=BLUE,height=.66)
ax3.set_xlim(0,8);ax3.set_xlabel('Taxa (%)',color=MUTED)

ax4=fig.add_subplot(gs[3,1]);setup(ax4,'04 · Faixas de valor','Taxa de contestação por intervalo de valor (R$)')
a=resumir(D,'faixa_valor').set_index('faixa_valor').reindex(LABELS)
ax4.bar(range(len(a)),a.taxa_pct,color=PURPLE,width=.7)
ax4.set_xticks(range(len(a)));ax4.set_xticklabels(['≤100','100–250','250–500','500–1k','1k–2,5k','2,5k–5k','>5k'],rotation=35,ha='right')
ax4.set_ylabel('Taxa (%)',color=MUTED);ax4.grid(axis='y',color=GRID,alpha=.5)
fig.text(.055,.025,'PRÉVIA ESTÁTICA (DADOS REAIS) — substituir pela captura do Dash executado antes da entrega.',color='#e9bf85',fontsize=10)
path=Path(__file__).resolve().parents[1]/'entrega'/'previa_estatica_dados_reais.png'
fig.savefig(path,dpi=145,facecolor=BG)
plt.close(fig);print(path)
