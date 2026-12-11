# Resultados (gerado automaticamente por src/analisar.py)

Carteira de 10 ações com pesos iguais, R$ 1.000.000 investidos.
Período: 05/01/2015 a 10/12/2026 (2.971 pregões).

## 1. VaR e CVaR para o próximo dia (janela de 252 pregões)

| metodo      | confianca   | var   | cvar   | var_reais   | cvar_reais   |
|:------------|:------------|:------|:-------|:------------|:-------------|
| Histórico   | 95%         | 1,77% | 3,20%  | R$ 17.697   | R$ 32.030    |
| Paramétrico | 95%         | 2,54% | 3,19%  | R$ 25.431   | R$ 31.880    |
| Monte Carlo | 95%         | 2,43% | 3,50%  | R$ 24.319   | R$ 35.022    |
| Histórico   | 99%         | 2,98% | 6,36%  | R$ 29.833   | R$ 63.589    |
| Paramétrico | 99%         | 3,59% | 4,12%  | R$ 35.949   | R$ 41.179    |
| Monte Carlo | 99%         | 4,11% | 5,42%  | R$ 41.053   | R$ 54.154    |

## 2. Backtest (cada dia previsto só com o ano anterior)

| metodo      | confianca   | dias   | excecoes   | esperado   | taxa_excecoes   | kupiec_p   | resultado   | excecoes_250d   | zona_basileia   |
|:------------|:------------|:-------|:-----------|:-----------|:----------------|:-----------|:------------|:----------------|:----------------|
| Histórico   | 95%         | 2719   | 139        | 136,0      | 5,11%           | 0,789      | Aprovado    | 20              | -               |
| Paramétrico | 95%         | 2719   | 127        | 136,0      | 4,67%           | 0,426      | Aprovado    | 14              | -               |
| Monte Carlo | 95%         | 2719   | 150        | 136,0      | 5,52%           | 0,224      | Aprovado    | 16              | -               |
| Histórico   | 99%         | 2719   | 36         | 27,2       | 1,32%           | 0,106      | Aprovado    | 4               | Verde           |
| Paramétrico | 99%         | 2719   | 37         | 27,2       | 1,36%           | 0,073      | Aprovado    | 5               | Amarela         |
| Monte Carlo | 99%         | 2719   | 27         | 27,2       | 0,99%           | 0,971      | Aprovado    | 5               | Amarela         |

## 3. Estresse com crises reais

| cenario                                | dias   | retorno_carteira   | perda_reais   | retorno_ibov   | pior_ativo   | retorno_pior_ativo   |
|:---------------------------------------|:-------|:-------------------|:--------------|:---------------|:-------------|:---------------------|
| Joesley Day (18/05/2017)               | 1      | -7,47%             | R$ 74.708     | -8,80%         | BBAS3        | -19,91%              |
| Greve dos caminhoneiros (mai-jun/2018) | 20     | -15,11%            | R$ 151.067    | -15,97%        | PETR4        | -43,36%              |
| Crash da COVID (fev-mar/2020)          | 20     | -39,59%            | R$ 395.888    | -44,52%        | PETR4        | -61,56%              |

## 4. Contribuição de cada ação para o risco

| ticker   | peso   | vol_anual   | contribuicao_risco   | setor               |
|:---------|:-------|:------------|:---------------------|:--------------------|
| RENT3    | 10%    | 63,2%       | 22,9%                | Locação de veículos |
| LREN3    | 10%    | 56,3%       | 19,2%                | Varejo              |
| BBAS3    | 10%    | 47,4%       | 16,2%                | Bancos              |
| ITUB4    | 10%    | 31,8%       | 11,3%                | Bancos              |
| EGIE3    | 10%    | 29,7%       | 9,3%                 | Energia elétrica    |
| ABEV3    | 10%    | 27,6%       | 6,8%                 | Bebidas             |
| VALE3    | 10%    | 29,5%       | 4,8%                 | Mineração           |
| WEGE3    | 10%    | 31,2%       | 4,7%                 | Bens industriais    |
| PETR4    | 10%    | 31,8%       | 4,2%                 | Petróleo e gás      |
| SUZB3    | 10%    | 31,5%       | 0,7%                 | Papel e celulose    |

Diversificação: somando o VaR 99% de cada ação isolada, o risco seria 5,27%;
a carteira junta tem VaR de 2,98% (**43% menor**).

## 5. Desempenho

|          | retorno total   | retorno ao ano   | volatilidade ao ano   | Sharpe (vs CDI)   | maior queda   |
|:---------|:----------------|:-----------------|:----------------------|:------------------|:--------------|
| Carteira | 531,2%          | 16,9%            | 22,7%                 | 0,38              | -41,6%        |
| Ibovespa | 241,3%          | 11,0%            | 23,5%                 | 0,15              | -46,8%        |
