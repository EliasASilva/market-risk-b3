# Risco de Mercado B3: VaR, backtest e estresse com pipeline automatizado

> Quanto uma carteira de ações brasileiras pode perder amanhã? Pipeline diário automatizado
> (GitHub Actions + DuckDB + SQL) que calcula VaR e CVaR por três métodos, valida o modelo
> com o teste de Kupiec e o semáforo de Basileia e aplica crises brasileiras reais à carteira.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?logo=duckdb&logoColor=black)
![SQL](https://img.shields.io/badge/SQL-336791?logo=postgresql&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?logo=powerbi&logoColor=black)
[![Atualizar dados de risco](https://github.com/EliasASilva/market-risk-b3/actions/workflows/atualizar.yml/badge.svg)](https://github.com/EliasASilva/market-risk-b3/actions/workflows/atualizar.yml)

## Resumo

| | |
|---|---|
| **Problema** | Bancos e gestoras precisam saber, todo dia, quanto podem perder com suas posições, inclusive por exigência regulatória. |
| **Carteira** | 10 ações do Ibovespa de setores diferentes (bancos, petróleo, mineração, bebidas, indústria, locação, varejo, energia e celulose), pesos iguais, R$ 1 milhão. |
| **Dados** | Cotações diárias ajustadas desde 2015 (Yahoo Finance) e CDI (API SGS do Banco Central). |
| **Solução** | Pipeline medalhão em DuckDB + SQL, VaR e CVaR por 3 métodos, backtest com teste de Kupiec e semáforo de Basileia, estresse com crises reais e decomposição do risco por ativo. |
| **Automação** | Roda sozinho todo dia útil às 19h pelo GitHub Actions e atualiza este README, os gráficos e as tabelas do Power BI. |

## Resultados

<!-- RESULTADOS:INICIO -->
Dados até **03/12/2026**, atualizados automaticamente pelo GitHub Actions.

**Quanto a carteira de R$ 1.000.000 pode perder amanhã (99% de confiança):**

| Método | VaR 99% | CVaR 99% | Exceções no backtest | Teste de Kupiec | Semáforo de Basileia (250 dias) |
|---|---|---|---|---|---|
| Histórico | 2,98% (R$ 29.833) | 6,36% | 36 (esperado 27,1) | Aprovado | Amarela |
| Paramétrico | 3,57% (R$ 35.731) | 4,10% | 37 (esperado 27,1) | Aprovado | Amarela |
| Monte Carlo | 4,12% (R$ 41.206) | 5,45% | 27 (esperado 27,1) | Aprovado | Amarela |

**Estresse: se as crises do passado acontecessem com esta carteira:**

| Cenário | Carteira | Ibovespa |
|---|---|---|
| Joesley Day (18/05/2017) | -7,5% (-R$ 74.708) | -8,8% |
| Greve dos caminhoneiros (mai-jun/2018) | -15,1% (-R$ 151.067) | -16,0% |
| Crash da COVID (fev-mar/2020) | -39,6% (-R$ 395.888) | -44,5% |

- **Diversificação:** o VaR da carteira é **43% menor** do que a soma do VaR de cada ação isolada.
- **Desempenho desde 01/2015:** 17,2% ao ano, volatilidade de 22,7% e maior queda de -41,6%.
<!-- RESULTADOS:FIM -->

<p align="center">
  <img src="reports/figuras/backtest_var.png" width="49%">
  <img src="reports/figuras/estresse.png" width="49%">
</p>
<p align="center">
  <img src="reports/figuras/distribuicao_var.png" width="49%">
  <img src="reports/figuras/contribuicao_risco.png" width="49%">
</p>

## Arquitetura

```mermaid
flowchart LR
    Y[Yahoo Finance<br>cotações B3] --> B[(BRONZE<br>dados brutos)]
    C[Banco Central<br>CDI] --> B
    B -->|sql/prata.sql| P[(PRATA<br>limpo, sem duplicidade)]
    P -->|sql/ouro.sql| O[(OURO<br>retornos diários)]
    O --> Q{Checagens de<br>qualidade}
    Q --> R[VaR / CVaR<br>3 métodos]
    R --> K[Backtest<br>Kupiec + Basileia]
    O --> E[Estresse<br>crises reais]
    R --> PB[CSVs para<br>Power BI]
    GA[GitHub Actions<br>todo dia útil 19h] -.-> B
```

## Decisões técnicas

- **Três métodos de VaR, porque cada um erra de um jeito.** O histórico só conhece o último ano; o paramétrico supõe a curva normal e subestima quedas extremas; o Monte Carlo usa a correlação entre as ações e uma distribuição t de Student, com caudas "gordas" que imitam crises.
- **CVaR além do VaR.** O VaR diz onde começa o dia ruim; o CVaR (Expected Shortfall) diz quanto se perde, em média, quando ele acontece. É a medida adotada pelo Comitê de Basileia na revisão das regras de risco de mercado.
- **Backtest sem "espiar o futuro".** Para cada dia do histórico, o VaR é calculado só com o ano anterior e comparado com o que aconteceu no dia seguinte.
- **Teste de Kupiec e semáforo de Basileia.** O Kupiec verifica se as perdas acima do VaR acontecem na frequência prometida (1% dos dias no VaR de 99%). O semáforo (verde até 4 exceções em 250 dias, amarelo até 9, vermelho a partir de 10) é a régua que os reguladores usam para avaliar modelos internos.
- **Estresse com crises brasileiras.** Joesley Day, greve dos caminhoneiros e o crash da COVID, aplicados à carteira atual com o que cada ação realmente fez naqueles dias.
- **Decomposição do risco.** Mostra quanto cada ação contribui para o risco total. Uma ação volátil, mas pouco correlacionada com as outras, pesa menos do que parece: é o efeito da diversificação.
- **Preço ajustado.** Dividendos e desdobramentos são descontados; sem isso, um desdobramento apareceria como uma queda de 50%.
- **Pipeline idempotente.** Cada execução refaz o lake do zero a partir das fontes, e a camada prata elimina duplicidades. Rodar duas vezes dá o mesmo resultado.

## Dashboard no Power BI

Os dados que o Power BI lê ficam em [`data/powerbi/`](data/powerbi) e são atualizados todo dia pelo GitHub Actions. O passo a passo para montar o dashboard está em [`POWERBI.md`](POWERBI.md).

O arquivo do dashboard é o [`dashboard_risco.pbix`](dashboard_risco.pbix).

**Visão geral**: VaR, CVaR, retorno acumulado e maior queda da carteira.

![Visão geral](reports/figuras/powerbi_1.png)

**VaR e backtest**: perdas reais contra o VaR e o teste de Kupiec.

![VaR e backtest](reports/figuras/powerbi_2.png)

**Estresse e composição**: crises brasileiras aplicadas à carteira de hoje.

![Estresse e composição](reports/figuras/powerbi_3.png)

## Limitações

- Pesos fixos e iguais, rebalanceados diariamente; não há otimização (é o tema do projeto 4).
- O VaR é de 1 dia; o horizonte regulatório de 10 dias não foi calculado.
- O Yahoo Finance é uma fonte gratuita, sem garantia de disponibilidade. Em produção, usaria um provedor contratado (B3, Bloomberg, Refinitiv).

## Como rodar

```bash
git clone https://github.com/EliasASilva/market-risk-b3.git
cd market-risk-b3
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python -m src.pipeline      # baixa os dados e monta bronze -> prata -> ouro
python -m src.analisar      # VaR, backtest, estresse, gráficos, CSVs e README
```

Para testar sem internet: `python -m src.pipeline --exemplo` (dados falsos).

## Estrutura

```
market-risk-b3/
├── .github/workflows/atualizar.yml   # automação diária
├── sql/
│   ├── prata.sql                     # limpeza e deduplicação
│   └── ouro.sql                      # retornos dos ativos e da carteira
├── src/
│   ├── config.py                     # carteira, pesos, parâmetros e cenários
│   ├── coleta.py                     # Yahoo Finance e Banco Central
│   ├── pipeline.py                   # camadas do lake + checagens de qualidade
│   ├── risco.py                      # VaR, CVaR, Kupiec, Basileia, estresse
│   ├── graficos.py                   # gráficos
│   └── analisar.py                   # roda a análise e gera as saídas
├── data/powerbi/                     # tabelas para o Power BI (versionadas)
├── reports/                          # resultados.md, qualidade.md e figuras
└── POWERBI.md                        # guia do dashboard
```

## Autor

**Elias Silva**: [LinkedIn](https://www.linkedin.com/in/elias-silva-b45428116/) · [GitHub](https://github.com/EliasASilva)
