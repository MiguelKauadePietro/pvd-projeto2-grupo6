# Roteiro da apresentação — Projeto 2 de PVD, Grupo 6

**Tema:** Análise interativa de pagamentos contestados  
**Ferramenta:** Dash + Plotly  
**Tempo total:** 15 minutos, aproximadamente 5 minutos por integrante  
**Dataset:** `fraude_pagamentos.csv`, 50.000 transações, 18 colunas (2024–2025)

> **Dica:** as falas são guias curtos. A navegação pelos filtros e gráficos ocupa parte dos 5 minutos de cada pessoa. Não é necessário decorar cada frase.

## 1. Eduardo Eudoro Lemos de Oliveira — RA 824757 — 0:00 a 5:00

### 0:00–1:30 | Introdução e dados

“Boa tarde. Nosso grupo analisou pagamentos de cartão utilizando o Dash com gráficos do Plotly. A base contém 50 mil transações aprovadas entre janeiro de 2024 e dezembro de 2025, com 18 variáveis. A coluna `contestada` informa se o pagamento sofreu chargeback em até 90 dias. Isso é importante: contestação não é necessariamente fraude comprovada.”

**Na tela:** mostrar título, filtros, 4 indicadores. “No total, são 1.008 pagamentos contestados, taxa de 2,02%. O valor associado às contestações é de R$ 894.754,41, o que não representa necessariamente prejuízo final.”

### 1:30–3:00 | Primeira pergunta de pesquisa

“Nossa primeira pergunta é: como a taxa de contestação varia ao longo do tempo? Este gráfico mostra a taxa mensal. Se compararmos os anos completos, ela caiu de 2,13% em 2024 para 1,91% em 2025. Existe oscilação entre meses, então usamos o percentual para não confundir crescimento de volume com crescimento de contestações.”

**Na tela:** apontar a linha mensal e destacar meses de maior oscilação.

### 3:00–5:00 | Canal web e 3DS

“O enunciado do dataset informa que em primeiro de abril de 2025 a autenticação 3DS passou a ser obrigatória no canal web. Entre janeiro e março de 2025 a taxa web foi 3,58%; entre abril e dezembro, 1,72%. Os períodos não são iguais, e outros fatores podem ter mudado. Por isso o gráfico mostra uma associação temporal, não prova que o 3DS causou toda a redução. Agora vamos comparar canais e categorias.”

**Na tela:** apontar linha vertical de abril de 2025 e gráfico de barras mensal do web.

## 2. Eduardo Marcondes Nunes de Matos — RA 823020 — 5:00 a 10:00

### 5:00–7:00 | Segunda pergunta de pesquisa

“Nossa segunda pergunta é: quais canais e categorias têm maior proporção de contestações? Ao observar a taxa percentual, o telefone lidera com 4,84%, seguido pelo web com 2,63%, aplicativo com 1,86% e maquininha com 0,92%. A comparação é feita pela taxa porque cada canal possui um número diferente de pagamentos.”

**Na tela:** mostrar as barras por canal. Passar o cursor sobre duas barras para visualizar as contagens.

### 7:00–8:30 | Comparar categorias

“Entre as categorias, eletrônicos tem taxa de 6,75% e viagens, 5,98%. São as maiores taxas neste dataset. O mapa de calor ajuda a cruzar canal e categoria para observar combinações que se destacam.”

**Na tela:** mostrar barras por categoria e mapa de calor.

### 8:30–10:00 | Demonstração dos filtros

“O dashboard permite filtrar pelo canal, pela categoria de estabelecimento, pelas datas e pelo intervalo de valor. Vamos selecionar o canal telefone: os indicadores e gráficos mudam ao mesmo tempo, assim como a tabela agregada. Ao voltar a selecionar todos os canais, retornamos à visão geral. Isso permite responder perguntas mais específicas sem criar novos gráficos manualmente.”

**Na tela:** filtrar canal telefone, mostrar big numbers e tabela, depois restaurar os filtros.

## 3. Miguel Kauã de Pietro — RA 831397 — 10:00 a 15:00

### 10:00–12:00 | Terceira pergunta de pesquisa

“Nossa terceira pergunta é: como o valor da transação se relaciona com a contestação? No gráfico de distribuição, a mediana dos pagamentos contestados é R$ 565,99, enquanto nos não contestados é R$ 140. Isso indica que, nesta amostra, pagamentos contestados tendem a ter valores mais altos.”

**Na tela:** apontar o boxplot e lembrar que o eixo vertical está em escala logarítmica.

### 12:00–13:30 | Faixas de valor e outros atributos

“O gráfico por faixas complementa o resultado: pagamentos de até R$ 100 tiveram taxa de 0,59%. Entre R$ 2.500 e R$ 5.000, a taxa chega a 8,31%. O gráfico de dispersão relaciona valor e score do dispositivo, enquanto a tabela permite examinar as 18 colunas originais. Nas faixas com poucos registros, a interpretação precisa ser cautelosa.”

**Na tela:** mostrar barras por valor, dispersão e rapidamente a tabela dos dados.

### 13:30–15:00 | Pré-processamento e conclusão

“No pré-processamento, conferimos datas, valores, tipos e duplicidade. Não havia valores ausentes nem IDs repetidos. Criamos apenas colunas derivadas para agrupar as análises, como mês e faixa de preço. Como conclusão, vimos diferenças nas taxas entre canais e categorias, associação com o valor da compra e mudança temporal no web. Todos esses achados são descritivos; não estamos construindo um modelo que prevê fraude. Obrigado.”

**Na tela:** retornar aos indicadores gerais e mostrar a tabela agregada. Encerrar.

## Verificação antes de apresentar

- Abrir o dashboard público e conferir se todos os 8 gráficos carregam.
- Garantir que os filtros estão restaurados à visão completa.
- Conferir se os percentuais continuam iguais aos do relatório.
- Fazer uma captura de tela real do dashboard e inseri-la no PDF.
- Deixar o link público aberto antes de a apresentação começar, pois hospedagens gratuitas podem hibernar.
