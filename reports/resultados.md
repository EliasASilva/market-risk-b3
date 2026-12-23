# Resultados (gerado automaticamente por src/analisar.py)

Carteira de 10 ações com pesos iguais, R$ 1.000.000 investidos.
Período: 05/01/2015 a 22/12/2026 (2.979 pregões).

## 1. VaR e CVaR para o próximo dia (janela de 252 pregões)

| metodo      | confianca   | var   | cvar   | var_reais   | cvar_reais   |
|:------------|:------------|:------|:-------|:------------|:-------------|
| Histórico   | 95%         | 1,70% | 3,06%  | R$ 16.988   | R$ 30.633    |
| Paramétrico | 95%         | 2,52% | 3,15%  | R$ 25.174   | R$ 31.544    |
| Monte Carlo | 95%         | 2,42% | 3,50%  | R$ 24.215   | R$ 35.003    |
| Histórico   | 99%         | 2,85% | 6,14%  | R$ 28.486   | R$ 61.433    |
| Paramétrico | 99%         | 3,56% | 4,07%  | R$ 35.563   | R$ 40.729    |
| Monte Carlo | 99%         | 4,03% | 5,39%  | R$ 40.257   | R$ 53.933    |

## 2. Backtest (cada dia previsto só com o ano anterior)

| metodo      | confianca   | dias   | excecoes   | esperado   | taxa_excecoes   | kupiec_p   | resultado   | excecoes_250d   | zona_basileia   |
|:------------|:------------|:-------|:-----------|:-----------|:----------------|:-----------|:------------|:----------------|:----------------|
| Histórico   | 95%         | 2727   | 139        | 136,4      | 5,10%           | 0,816      | Aprovado    | 19              | -               |
| Paramétrico | 95%         | 2727   | 127        | 136,4      | 4,66%           | 0,406      | Aprovado    | 13              | -               |
| Monte Carlo | 95%         | 2727   | 150        | 136,4      | 5,50%           | 0,238      | Aprovado    | 15              | -               |
| Histórico   | 99%         | 2727   | 36         | 27,3       | 1,32%           | 0,109      | Aprovado    | 4               | Verde           |
| Paramétrico | 99%         | 2727   | 37         | 27,3       | 1,36%           | 0,076      | Aprovado    | 5               | Amarela         |
| Monte Carlo | 99%         | 2727   | 27         | 27,3       | 0,99%           | 0,958      | Aprovado    | 5               | Amarela         |

## 3. Estresse com crises reais

| cenario                                | dias   | retorno_carteira   | perda_reais   | retorno_ibov   | pior_ativo   | retorno_pior_ativo   |
|:---------------------------------------|:-------|:-------------------|:--------------|:---------------|:-------------|:---------------------|
| Joesley Day (18/05/2017)               | 1      | -7,47%             | R$ 74.707     | -8,80%         | BBAS3        | -19,91%              |
| Greve dos caminhoneiros (mai-jun/2018) | 20     | -15,11%            | R$ 151.067    | -15,97%        | PETR4        | -43,36%              |
| Crash da COVID (fev-mar/2020)          | 20     | -39,59%            | R$ 395.888    | -44,52%        | PETR4        | -61,56%              |

## 4. Contribuição de cada ação para o risco

| ticker   | peso   | vol_anual   | contribuicao_risco   | setor               |
|:---------|:-------|:------------|:---------------------|:--------------------|
| RENT3    | 10%    | 62,6%       | 22,8%                | Locação de veículos |
| LREN3    | 10%    | 55,7%       | 19,2%                | Varejo              |
| BBAS3    | 10%    | 47,0%       | 16,1%                | Bancos              |
| ITUB4    | 10%    | 31,5%       | 11,3%                | Bancos              |
| EGIE3    | 10%    | 29,2%       | 9,1%                 | Energia elétrica    |
| ABEV3    | 10%    | 27,4%       | 6,8%                 | Bebidas             |
| WEGE3    | 10%    | 31,0%       | 4,9%                 | Bens industriais    |
| VALE3    | 10%    | 29,7%       | 4,8%                 | Mineração           |
| PETR4    | 10%    | 32,1%       | 4,1%                 | Petróleo e gás      |
| SUZB3    | 10%    | 31,4%       | 0,9%                 | Papel e celulose    |

Diversificação: somando o VaR 99% de cada ação isolada, o risco seria 4,98%;
a carteira junta tem VaR de 2,85% (**43% menor**).

## 5. Desempenho

|          | retorno total   | retorno ao ano   | volatilidade ao ano   | Sharpe (vs CDI)   | maior queda   |
|:---------|:----------------|:-----------------|:----------------------|:------------------|:--------------|
| Carteira | 528,7%          | 16,8%            | 22,6%                 | 0,38              | -41,6%        |
| Ibovespa | 242,1%          | 11,0%            | 23,4%                 | 0,15              | -46,8%        |
