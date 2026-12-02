# Resultados (gerado automaticamente por src/analisar.py)

Carteira de 10 ações com pesos iguais, R$ 1.000.000 investidos.
Período: 05/01/2015 a 01/12/2026 (2.964 pregões).

## 1. VaR e CVaR para o próximo dia (janela de 252 pregões)

| metodo      | confianca   | var   | cvar   | var_reais   | cvar_reais   |
|:------------|:------------|:------|:-------|:------------|:-------------|
| Histórico   | 95%         | 1,70% | 3,16%  | R$ 16.988   | R$ 31.559    |
| Paramétrico | 95%         | 2,50% | 3,14%  | R$ 24.953   | R$ 31.376    |
| Monte Carlo | 95%         | 2,36% | 3,45%  | R$ 23.641   | R$ 34.514    |
| Histórico   | 99%         | 2,98% | 6,36%  | R$ 29.833   | R$ 63.589    |
| Paramétrico | 99%         | 3,54% | 4,06%  | R$ 35.428   | R$ 40.636    |
| Monte Carlo | 99%         | 4,01% | 5,38%  | R$ 40.138   | R$ 53.804    |

## 2. Backtest (cada dia previsto só com o ano anterior)

| metodo      | confianca   | dias   | excecoes   | esperado   | taxa_excecoes   | kupiec_p   | resultado   | excecoes_250d   | zona_basileia   |
|:------------|:------------|:-------|:-----------|:-----------|:----------------|:-----------|:------------|:----------------|:----------------|
| Histórico   | 95%         | 2712   | 138        | 135,6      | 5,09%           | 0,833      | Aprovado    | 20              | -               |
| Paramétrico | 95%         | 2712   | 127        | 135,6      | 4,68%           | 0,444      | Aprovado    | 15              | -               |
| Monte Carlo | 95%         | 2712   | 150        | 135,6      | 5,53%           | 0,212      | Aprovado    | 17              | -               |
| Histórico   | 99%         | 2712   | 36         | 27,1       | 1,33%           | 0,103      | Aprovado    | 5               | Amarela         |
| Paramétrico | 99%         | 2712   | 37         | 27,1       | 1,36%           | 0,071      | Aprovado    | 6               | Amarela         |
| Monte Carlo | 99%         | 2712   | 27         | 27,1       | 1,00%           | 0,982      | Aprovado    | 6               | Amarela         |

## 3. Estresse com crises reais

| cenario                                | dias   | retorno_carteira   | perda_reais   | retorno_ibov   | pior_ativo   | retorno_pior_ativo   |
|:---------------------------------------|:-------|:-------------------|:--------------|:---------------|:-------------|:---------------------|
| Joesley Day (18/05/2017)               | 1      | -7,47%             | R$ 74.708     | -8,80%         | BBAS3        | -19,91%              |
| Greve dos caminhoneiros (mai-jun/2018) | 20     | -15,11%            | R$ 151.067    | -15,97%        | PETR4        | -43,36%              |
| Crash da COVID (fev-mar/2020)          | 20     | -39,59%            | R$ 395.888    | -44,52%        | PETR4        | -61,56%              |

## 4. Contribuição de cada ação para o risco

| ticker   | peso   | vol_anual   | contribuicao_risco   | setor               |
|:---------|:-------|:------------|:---------------------|:--------------------|
| RENT3    | 10%    | 63,0%       | 22,9%                | Locação de veículos |
| LREN3    | 10%    | 56,0%       | 19,1%                | Varejo              |
| BBAS3    | 10%    | 46,3%       | 16,1%                | Bancos              |
| ITUB4    | 10%    | 31,7%       | 11,3%                | Bancos              |
| EGIE3    | 10%    | 29,9%       | 9,3%                 | Energia elétrica    |
| ABEV3    | 10%    | 27,5%       | 6,8%                 | Bebidas             |
| VALE3    | 10%    | 29,7%       | 4,9%                 | Mineração           |
| WEGE3    | 10%    | 31,3%       | 4,6%                 | Bens industriais    |
| PETR4    | 10%    | 31,8%       | 4,2%                 | Petróleo e gás      |
| SUZB3    | 10%    | 31,4%       | 0,7%                 | Papel e celulose    |

Diversificação: somando o VaR 99% de cada ação isolada, o risco seria 5,27%;
a carteira junta tem VaR de 2,98% (**43% menor**).

## 5. Desempenho

|          | retorno total   | retorno ao ano   | volatilidade ao ano   | Sharpe (vs CDI)   | maior queda   |
|:---------|:----------------|:-----------------|:----------------------|:------------------|:--------------|
| Carteira | 568,2%          | 17,5%            | 22,7%                 | 0,40              | -41,6%        |
| Ibovespa | 260,0%          | 11,5%            | 23,5%                 | 0,17              | -46,8%        |
