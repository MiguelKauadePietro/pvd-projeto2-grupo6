# Fraude em pagamentos com cartão

Transações de cartão processadas por um adquirente. Cada linha é uma transação aprovada,
com a indicação de que ela foi contestada pelo titular (chargeback) nos 90 dias seguintes.

- **Linhas:** 50.000
- **Colunas:** 18
- **Período:** 01/01/2024 a 31/12/2025
- **Granularidade:** uma transação (amostra das transações do período)
- **Arquivo:** `fraude_pagamentos.csv`, separado por vírgula, codificação UTF-8

Em 1/4/2025 a autenticação 3DS passou a ser obrigatória nas compras pelo canal web.

## Colunas

| coluna | descrição | unidade |
|---|---|---|
| `id_transacao` | identificador da transação | |
| `data_hora` | data e hora da transação | AAAA-MM-DD HH:MM |
| `valor_transacao` | valor da transação | R$ |
| `categoria_estabelecimento` | ramo do estabelecimento | |
| `canal` | canal da compra: aplicativo, web, maquininha ou telefone | |
| `bandeira` | bandeira do cartão | |
| `nivel_conta` | nível da conta: bronze, prata, ouro ou diamante | |
| `uf` | UF do titular | |
| `idade_titular` | idade do titular | anos |
| `dias_desde_cadastro` | tempo desde o cadastro do titular | dias |
| `num_transacoes_24h` | transações do mesmo cartão nas 24 h anteriores | |
| `num_dispositivos_30d` | dispositivos distintos usados pelo titular em 30 dias | |
| `distancia_km_ultima` | distância até o local da transação anterior | km |
| `tempo_desde_ultima_min` | tempo desde a transação anterior | min |
| `num_tentativas_senha_24h` | tentativas de senha erradas nas 24 h anteriores | |
| `limite_cartao` | limite do cartão | R$ |
| `score_dispositivo` | score de confiança do dispositivo, de 0 a 1000 | |
| `contestada` | 1 se a transação foi contestada, 0 caso contrário | |
