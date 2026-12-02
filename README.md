# Projeto 2 — PVD — Grupo 6

**Título:** Análise Interativa de Pagamentos Contestados  
**Tecnologias:** Python, Dash, Plotly e Pandas  
**Dataset original:** `data/fraude_pagamentos.csv` (50.000 transações; 18 colunas; 2024–2025)

## Integrantes

- Eduardo Eudoro Lemos de Oliveira — 824757
- Eduardo Marcondes Nunes de Matos — 823020
- Miguel Kauã de Pietro — 831397

## O que está pronto

O projeto foi adaptado ao CSV **real** enviado pelo grupo, sem dados inventados. A variável `contestada` corresponde a chargeback em até 90 dias, e não necessariamente fraude comprovada. A base foi verificada: nenhum nulo, nenhum ID duplicado, nenhuma linha descartada.

Inclui oito gráficos em cinco tipos (linha, barras, heatmap, boxplot, dispersão), filtros interativos por canal, categoria, período e valor, quatro indicadores, tabela agregada e exibição das 18 colunas da base.

As três perguntas de pesquisa são:

1. Como a taxa de contestação varia no tempo e no canal web antes/depois da mudança 3DS em 01/04/2025?
2. Quais canais e categorias de estabelecimento apresentam maior taxa de contestação?
3. Como os valores das transações se relacionam com a ocorrência de contestações?

## 1. Executar em seu computador (VS Code)

1. Extraia o ZIP, entre na pasta extraída e abra um terminal nela.
2. Tenha Python 3.11 ou posterior instalado.
3. Instale as bibliotecas:

   ```bash
   pip install -r requirements.txt
   ```

4. Inicie:

   ```bash
   python app.py
   ```

5. Abra **http://localhost:8050** no navegador.

Se quiser um ambiente virtual (opcional): `python -m venv .venv`, ative-o e depois use `pip install -r requirements.txt`.

## 2. Publicar gratuitamente com Render + GitHub

Uma opção de hospedagem gratuita para aplicações Python em 2026 é o **Render**. Serviços gratuitos podem adormecer após 15 minutos sem acessos. Evite deixar o primeiro acesso para a hora da apresentação.

1. Entre em **https://github.com/new** e crie um repositório público, por exemplo `pvd-projeto2-grupo6`.
2. Extraia o ZIP e envie os **arquivos e pastas**, não apenas o ZIP, para a raiz desse repositório. Certifique-se de que `app.py`, `analytics.py`, `requirements.txt`, `render.yaml`, `assets/` e `data/fraude_pagamentos.csv` apareçam na raiz correta. O arquivo CSV tem cerca de 5 MB.
3. Entre em **https://dashboard.render.com/** → **New** → **Blueprint**. Conecte sua conta GitHub e selecione o repositório.
4. O Render lerá o `render.yaml`. Se solicitado, selecione plano **Free**. Aguarde o deploy finalizar.
5. Abra a URL `https://...onrender.com` oferecida pelo Render e teste todos os gráficos e filtros. Essa será a **URL real** a inserir no relatório.

Se preferir criar um Web Service manualmente:

- Runtime: **Python**; Plan: **Free**
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:server --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120`

**Observação sobre privacidade:** publicar o repositório com o CSV tornará o arquivo acessível publicamente. Verifique com o professor se a divulgação do dataset está autorizada antes de fazê-lo.

## 3. Finalizar o relatório PDF

Os números e respostas do PDF foram calculados com o dataset original e já estão preenchidos. Ainda faltam **três itens externos**, que este ambiente não consegue inventar ou executar em sua conta:

1. A **URL pública funcional** do dashboard hospedado.
2. Uma **captura de tela real** da versão Dash no navegador (o arquivo `entrega/previa_estatica_dados_reais.png` é uma prévia estática, não uma captura real).
3. Um **link público autorizado para download do CSV** (a fonte recebida é o material do professor, sem URL de download no `.md`). Você pode usar o endereço de download do arquivo no repositório público autorizado, se o professor permitir.

Depois da publicação, abra o dashboard, deixe os filtros selecionados para **todos os registros**, tire uma captura da tela (Windows: `Win + Shift + S`) e salve como `captura_dashboard.png`.

Para atualizar o PDF automaticamente, execute no terminal:

```bash
pip install -r requirements-relatorio.txt
python ferramentas/gerar_relatorio.py --url "https://URL-REAL-DO-DASHBOARD" --captura "captura_dashboard.png" --fonte-url "https://LINK-PUBLICO-PARA-BAIXAR-O-CSV"
```

Isso sobrescreverá `entrega/relatorio_grupo6_DADOS_REAIS.pdf` com o link e a captura. Não use URLs fictícias no envio.

## 4. O que entregar no AVA

- **PDF:** `entrega/relatorio_grupo6_DADOS_REAIS.pdf`, **após** preencher os links e trocar a prévia estática pela captura real.
- **ZIP:** código-fonte (`app.py`, `analytics.py`, `assets/`, `requirements.txt`, `render.yaml`) e dados originais (`data/fraude_pagamentos.csv` e `.md`). O arquivo `Projeto2_PVD_Grupo6_CODIGO_E_DADOS.zip` fornecido já inclui isso.

O roteiro atualizado para a apresentação está em `entrega/roteiro_apresentacao_15min.pdf` e `.md`. O roteiro não precisa ser enviado ao AVA, a menos que o professor solicite.

## Observações de validação

- CSV, cálculos, agregações e sintaxe Python foram validados neste ambiente.
- O servidor Dash **não pôde ser aberto aqui**, pois a biblioteca não estava disponível e sua instalação foi bloqueada pelo ambiente. Portanto, a aplicação precisa ser testada no computador do grupo ou no Render antes de ser entregue.
- Na visualização do boxplot e da dispersão pode ser usada uma amostra determinística de pontos por desempenho; os indicadores e taxas são calculados a partir de **todos** os registros que passam pelos filtros.

## Estrutura

```text
app.py
analytics.py
requirements.txt
requirements-relatorio.txt
render.yaml
Dockerfile
assets/style.css
data/fraude_pagamentos.csv
data/fraude_pagamentos.md
ferramentas/gerar_relatorio.py
ferramentas/gerar_previa.py
ferramentas/gerar_roteiro_pdf.py
entrega/relatorio_grupo6_DADOS_REAIS.pdf
entrega/roteiro_apresentacao_15min.pdf
entrega/roteiro_apresentacao_15min.md
entrega/previa_estatica_dados_reais.png
```
