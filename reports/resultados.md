# Resultados (gerado automaticamente por src/analisar.py)

Carteira de 10 ações com pesos iguais, R$ 1.000.000 investidos.
Período: 05/01/2015 a 18/12/2026 (2.977 pregões).

## 1. VaR e CVaR para o próximo dia (janela de 252 pregões)

| metodo      | confianca   | var   | cvar   | var_reais   | cvar_reais   |
|:------------|:------------|:------|:-------|:------------|:-------------|
| Histórico   | 95%         | 1,70% | 3,06%  | R$ 16.988   | R$ 30.633    |
| Paramétrico | 95%         | 2,51% | 3,15%  | R$ 25.090   | R$ 31.458    |
| Monte Carlo | 95%         | 2,43% | 3,48%  | R$ 24.319   | R$ 34.834    |
| Histórico   | 99%         | 2,85% | 6,14%  | R$ 28.486   | R$ 61.433    |
| Paramétrico | 99%         | 3,55% | 4,06%  | R$ 35.475   | R$ 40.639    |
| Monte Carlo | 99%         | 3,97% | 5,34%  | R$ 39.750   | R$ 53.441    |

## 2. Backtest (cada dia previsto só com o ano anterior)

| metodo      | confianca   | dias   | excecoes   | esperado   | taxa_excecoes   | kupiec_p   | resultado   | excecoes_250d   | zona_basileia   |
|:------------|:------------|:-------|:-----------|:-----------|:----------------|:-----------|:------------|:----------------|:----------------|
| Histórico   | 95%         | 2725   | 139        | 136,3      | 5,10%           | 0,810      | Aprovado    | 20              | -               |
| Paramétrico | 95%         | 2725   | 127        | 136,3      | 4,66%           | 0,411      | Aprovado    | 14              | -               |
| Monte Carlo | 95%         | 2725   | 150        | 136,3      | 5,50%           | 0,234      | Aprovado    | 16              | -               |
| Histórico   | 99%         | 2725   | 36         | 27,3       | 1,32%           | 0,108      | Aprovado    | 4               | Verde           |
| Paramétrico | 99%         | 2725   | 37         | 27,3       | 1,36%           | 0,075      | Aprovado    | 5               | Amarela         |
| Monte Carlo | 99%         | 2725   | 27         | 27,3       | 0,99%           | 0,962      | Aprovado    | 5               | Amarela         |

## 3. Estresse com crises reais

| cenario                                | dias   | retorno_carteira   | perda_reais   | retorno_ibov   | pior_ativo   | retorno_pior_ativo   |
|:---------------------------------------|:-------|:-------------------|:--------------|:---------------|:-------------|:---------------------|
| Joesley Day (18/05/2017)               | 1      | -7,47%             | R$ 74.708     | -8,80%         | BBAS3        | -19,91%              |
| Greve dos caminhoneiros (mai-jun/2018) | 20     | -15,11%            | R$ 151.067    | -15,97%        | PETR4        | -43,36%              |
| Crash da COVID (fev-mar/2020)          | 20     | -39,59%            | R$ 395.888    | -44,52%        | PETR4        | -61,56%              |

## 4. Contribuição de cada ação para o risco

| ticker   | peso   | vol_anual   | contribuicao_risco   | setor               |
|:---------|:-------|:------------|:---------------------|:--------------------|
| RENT3    | 10%    | 62,6%       | 22,8%                | Locação de veículos |
| LREN3    | 10%    | 55,7%       | 19,2%                | Varejo              |
| BBAS3    | 10%    | 46,9%       | 16,1%                | Bancos              |
| ITUB4    | 10%    | 31,4%       | 11,3%                | Bancos              |
| EGIE3    | 10%    | 29,2%       | 9,1%                 | Energia elétrica    |
| ABEV3    | 10%    | 27,5%       | 6,9%                 | Bebidas             |
| WEGE3    | 10%    | 31,0%       | 4,9%                 | Bens industriais    |
| VALE3    | 10%    | 29,6%       | 4,8%                 | Mineração           |
| PETR4    | 10%    | 32,0%       | 4,1%                 | Petróleo e gás      |
| SUZB3    | 10%    | 31,4%       | 0,8%                 | Papel e celulose    |

Diversificação: somando o VaR 99% de cada ação isolada, o risco seria 4,98%;
a carteira junta tem VaR de 2,85% (**43% menor**).

## 5. Desempenho

|          | retorno total   | retorno ao ano   | volatilidade ao ano   | Sharpe (vs CDI)   | maior queda   |
|:---------|:----------------|:-----------------|:----------------------|:------------------|:--------------|
| Carteira | 528,6%          | 16,8%            | 22,6%                 | 0,38              | -41,6%        |
| Ibovespa | 240,2%          | 10,9%            | 23,4%                 | 0,15              | -46,8%        |
