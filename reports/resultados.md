# Resultados (gerado automaticamente por src/analisar.py)

Carteira de 10 ações com pesos iguais, R$ 1.000.000 investidos.
Período: 05/01/2015 a 03/12/2026 (2.966 pregões).

## 1. VaR e CVaR para o próximo dia (janela de 252 pregões)

| metodo      | confianca   | var   | cvar   | var_reais   | cvar_reais   |
|:------------|:------------|:------|:-------|:------------|:-------------|
| Histórico   | 95%         | 1,77% | 3,20%  | R$ 17.697   | R$ 32.030    |
| Paramétrico | 95%         | 2,52% | 3,17%  | R$ 25.221   | R$ 31.666    |
| Monte Carlo | 95%         | 2,38% | 3,49%  | R$ 23.819   | R$ 34.932    |
| Histórico   | 99%         | 2,98% | 6,36%  | R$ 29.833   | R$ 63.589    |
| Paramétrico | 99%         | 3,57% | 4,10%  | R$ 35.731   | R$ 40.957    |
| Monte Carlo | 99%         | 4,12% | 5,45%  | R$ 41.206   | R$ 54.480    |

## 2. Backtest (cada dia previsto só com o ano anterior)

| metodo      | confianca   | dias   | excecoes   | esperado   | taxa_excecoes   | kupiec_p   | resultado   | excecoes_250d   | zona_basileia   |
|:------------|:------------|:-------|:-----------|:-----------|:----------------|:-----------|:------------|:----------------|:----------------|
| Histórico   | 95%         | 2714   | 139        | 135,7      | 5,12%           | 0,772      | Aprovado    | 21              | -               |
| Paramétrico | 95%         | 2714   | 127        | 135,7      | 4,68%           | 0,439      | Aprovado    | 15              | -               |
| Monte Carlo | 95%         | 2714   | 150        | 135,7      | 5,53%           | 0,215      | Aprovado    | 17              | -               |
| Histórico   | 99%         | 2714   | 36         | 27,1       | 1,33%           | 0,104      | Aprovado    | 5               | Amarela         |
| Paramétrico | 99%         | 2714   | 37         | 27,1       | 1,36%           | 0,071      | Aprovado    | 6               | Amarela         |
| Monte Carlo | 99%         | 2714   | 27         | 27,1       | 0,99%           | 0,978      | Aprovado    | 6               | Amarela         |

## 3. Estresse com crises reais

| cenario                                | dias   | retorno_carteira   | perda_reais   | retorno_ibov   | pior_ativo   | retorno_pior_ativo   |
|:---------------------------------------|:-------|:-------------------|:--------------|:---------------|:-------------|:---------------------|
| Joesley Day (18/05/2017)               | 1      | -7,47%             | R$ 74.708     | -8,80%         | BBAS3        | -19,91%              |
| Greve dos caminhoneiros (mai-jun/2018) | 20     | -15,11%            | R$ 151.067    | -15,97%        | PETR4        | -43,36%              |
| Crash da COVID (fev-mar/2020)          | 20     | -39,59%            | R$ 395.888    | -44,52%        | PETR4        | -61,56%              |

## 4. Contribuição de cada ação para o risco

| ticker   | peso   | vol_anual   | contribuicao_risco   | setor               |
|:---------|:-------|:------------|:---------------------|:--------------------|
| RENT3    | 10%    | 63,2%       | 23,0%                | Locação de veículos |
| LREN3    | 10%    | 56,2%       | 19,2%                | Varejo              |
| BBAS3    | 10%    | 46,7%       | 16,2%                | Bancos              |
| ITUB4    | 10%    | 31,8%       | 11,3%                | Bancos              |
| EGIE3    | 10%    | 29,8%       | 9,3%                 | Energia elétrica    |
| ABEV3    | 10%    | 27,5%       | 6,8%                 | Bebidas             |
| VALE3    | 10%    | 29,7%       | 4,8%                 | Mineração           |
| WEGE3    | 10%    | 31,2%       | 4,6%                 | Bens industriais    |
| PETR4    | 10%    | 31,8%       | 4,2%                 | Petróleo e gás      |
| SUZB3    | 10%    | 31,5%       | 0,7%                 | Papel e celulose    |

Diversificação: somando o VaR 99% de cada ação isolada, o risco seria 5,27%;
a carteira junta tem VaR de 2,98% (**43% menor**).

## 5. Desempenho

|          | retorno total   | retorno ao ano   | volatilidade ao ano   | Sharpe (vs CDI)   | maior queda   |
|:---------|:----------------|:-----------------|:----------------------|:------------------|:--------------|
| Carteira | 548,4%          | 17,2%            | 22,7%                 | 0,39              | -41,6%        |
| Ibovespa | 251,9%          | 11,3%            | 23,5%                 | 0,16              | -46,8%        |
