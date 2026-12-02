"""Análise reprodutível do CSV real do Projeto 2 de PVD, Grupo 6."""
from pathlib import Path
import pandas as pd
import numpy as np

SOURCE = Path(__file__).resolve().parent / 'data' / 'fraude_pagamentos.csv'
REQUIRED = [
    'id_transacao','data_hora','valor_transacao','categoria_estabelecimento','canal',
    'bandeira','nivel_conta','uf','idade_titular','dias_desde_cadastro',
    'num_transacoes_24h','num_dispositivos_30d','distancia_km_ultima',
    'tempo_desde_ultima_min','num_tentativas_senha_24h','limite_cartao',
    'score_dispositivo','contestada'
]
BINS = [-float('inf'),100,250,500,1000,2500,5000,float('inf')]
LABELS = ['Até R$ 100','R$ 100–250','R$ 250–500','R$ 500–1 mil',
          'R$ 1–2,5 mil','R$ 2,5–5 mil','Acima de R$ 5 mil']
EVENTO_3DS = pd.Timestamp('2025-04-01')


def load_data(path=SOURCE):
    df = pd.read_csv(path, encoding='utf-8')
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError('Colunas ausentes no CSV: ' + ', '.join(missing))
    initial = len(df)
    df = df.drop_duplicates(subset='id_transacao').copy()
    df['data_hora'] = pd.to_datetime(df['data_hora'], errors='coerce', format='%Y-%m-%d %H:%M')
    for col in ['valor_transacao','limite_cartao','score_dispositivo']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df['contestada'] = pd.to_numeric(df['contestada'], errors='coerce')
    valid = df['contestada'].isin([0,1]) & df['data_hora'].notna() & df['valor_transacao'].ge(0)
    df = df.loc[valid].copy()
    df['contestada'] = df['contestada'].astype('int8')
    df['mes'] = df['data_hora'].dt.to_period('M').dt.to_timestamp()
    df['data'] = df['data_hora'].dt.normalize()
    df['situacao'] = np.where(df['contestada'].eq(1),'Contestada','Não contestada')
    df['faixa_valor'] = pd.cut(df['valor_transacao'], BINS, labels=LABELS)
    df.attrs['linhas_iniciais'] = initial
    df.attrs['linhas_removidas'] = initial - len(df)
    return df


def resumir(df, categoria):
    if df.empty:
        return pd.DataFrame(columns=[categoria,'transacoes','contestadas','taxa_pct','valor_total','valor_contestado'])
    # Coluna temporária para medir o montante contestado, não o prejuízo comprovado.
    temp = df.assign(valor_contestado=np.where(df['contestada'].eq(1), df['valor_transacao'], 0.0))
    out = temp.groupby(categoria, observed=True, dropna=False).agg(
        transacoes=('contestada','size'), contestadas=('contestada','sum'),
        valor_total=('valor_transacao','sum'), valor_contestado=('valor_contestado','sum')
    ).reset_index()
    out['taxa_pct'] = out['contestadas'].div(out['transacoes']).mul(100)
    return out.sort_values('taxa_pct', ascending=False)


def aggregate_monthly(df):
    if df.empty: return pd.DataFrame(columns=['mes','transacoes','contestadas','taxa_pct'])
    a = df.groupby('mes').agg(transacoes=('contestada','size'),contestadas=('contestada','sum')).reset_index()
    a['taxa_pct'] = a['contestadas'].astype(float).div(a['transacoes']).mul(100)
    return a


def filter_data(df, channels=None, start_date=None, end_date=None, lower=None, upper=None, categories=None):
    mask = pd.Series(True, index=df.index)
    if channels is not None:
        mask &= df['canal'].isin(channels)
    if categories is not None:
        mask &= df['categoria_estabelecimento'].isin(categories)
    if start_date:
        mask &= df['data_hora'] >= pd.Timestamp(start_date)
    if end_date:
        mask &= df['data_hora'] < pd.Timestamp(end_date) + pd.Timedelta(days=1)
    if lower is not None:
        mask &= df['valor_transacao'] >= lower
    if upper is not None:
        mask &= df['valor_transacao'] <= upper
    return df.loc[mask].copy()


def indicadores(df):
    return {'transacoes': int(len(df)), 'contestadas': int(df['contestada'].sum()),
            'taxa_pct': float(100*df['contestada'].mean()) if len(df) else 0.0,
            'valor_total': float(df['valor_transacao'].sum()),
            'valor_contestado': float(df.loc[df['contestada']==1,'valor_transacao'].sum())}


if __name__ == '__main__':
    d=load_data(); print('Registros:',len(d),'Removidos:',d.attrs.get('linhas_removidas'))
    print(indicadores(d)); print(resumir(d,'canal').to_string(index=False))
