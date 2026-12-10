# Resultados (gerado automaticamente por src/analisar.py)

Carteira de 10 ações com pesos iguais, R$ 1.000.000 investidos.
Período: 05/01/2015 a 09/12/2026 (2.970 pregões).

## 1. VaR e CVaR para o próximo dia (janela de 252 pregões)

| metodo      | confianca   | var   | cvar   | var_reais   | cvar_reais   |
|:------------|:------------|:------|:-------|:------------|:-------------|
| Histórico   | 95%         | 1,77% | 3,20%  | R$ 17.697   | R$ 32.030    |
| Paramétrico | 95%         | 2,53% | 3,17%  | R$ 25.308   | R$ 31.743    |
| Monte Carlo | 95%         | 2,39% | 3,49%  | R$ 23.899   | R$ 34.922    |
| Histórico   | 99%         | 2,98% | 6,36%  | R$ 29.833   | R$ 63.589    |
| Paramétrico | 99%         | 3,58% | 4,10%  | R$ 35.803   | R$ 41.022    |
| Monte Carlo | 99%         | 4,13% | 5,42%  | R$ 41.329   | R$ 54.153    |

## 2. Backtest (cada dia previsto só com o ano anterior)

| metodo      | confianca   | dias   | excecoes   | esperado   | taxa_excecoes   | kupiec_p   | resultado   | excecoes_250d   | zona_basileia   |
|:------------|:------------|:-------|:-----------|:-----------|:----------------|:-----------|:------------|:----------------|:----------------|
| Histórico   | 95%         | 2718   | 139        | 135,9      | 5,11%           | 0,786      | Aprovado    | 21              | -               |
| Paramétrico | 95%         | 2718   | 127        | 135,9      | 4,67%           | 0,429      | Aprovado    | 15              | -               |
| Monte Carlo | 95%         | 2718   | 150        | 135,9      | 5,52%           | 0,222      | Aprovado    | 17              | -               |
| Histórico   | 99%         | 2718   | 36         | 27,2       | 1,32%           | 0,105      | Aprovado    | 5               | Amarela         |
| Paramétrico | 99%         | 2718   | 37         | 27,2       | 1,36%           | 0,073      | Aprovado    | 6               | Amarela         |
| Monte Carlo | 99%         | 2718   | 27         | 27,2       | 0,99%           | 0,972      | Aprovado    | 6               | Amarela         |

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
| LREN3    | 10%    | 56,2%       | 19,2%                | Varejo              |
| BBAS3    | 10%    | 47,4%       | 16,2%                | Bancos              |
| ITUB4    | 10%    | 31,8%       | 11,3%                | Bancos              |
| EGIE3    | 10%    | 29,6%       | 9,2%                 | Energia elétrica    |
| ABEV3    | 10%    | 27,6%       | 6,8%                 | Bebidas             |
| VALE3    | 10%    | 29,6%       | 4,8%                 | Mineração           |
| WEGE3    | 10%    | 31,2%       | 4,6%                 | Bens industriais    |
| PETR4    | 10%    | 31,8%       | 4,2%                 | Petróleo e gás      |
| SUZB3    | 10%    | 31,6%       | 0,7%                 | Papel e celulose    |

Diversificação: somando o VaR 99% de cada ação isolada, o risco seria 5,27%;
a carteira junta tem VaR de 2,98% (**43% menor**).

## 5. Desempenho

|          | retorno total   | retorno ao ano   | volatilidade ao ano   | Sharpe (vs CDI)   | maior queda   |
|:---------|:----------------|:-----------------|:----------------------|:------------------|:--------------|
| Carteira | 541,5%          | 17,1%            | 22,6%                 | 0,39              | -41,6%        |
| Ibovespa | 246,5%          | 11,1%            | 23,5%                 | 0,16              | -46,8%        |
