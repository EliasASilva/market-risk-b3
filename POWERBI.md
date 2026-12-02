# Guia do dashboard no Power BI

O Power BI vai ler os CSVs **direto do GitHub**. Como o GitHub Actions atualiza esses
arquivos todo dia, basta clicar em **Atualizar** no Power BI para ver os dados novos.

> Antes: o repositório precisa estar publicado no GitHub e o GitHub Actions precisa
> ter rodado pelo menos uma vez (veja o GUIA.md).

## 1. Conectar aos dados

Para cada um dos 5 arquivos abaixo:

1. No Power BI Desktop: **Página Inicial > Obter dados > Web**.
2. Cole o endereço e clique em **OK**.
3. Na prévia, confira se o **Delimitador** está como **Ponto e vírgula** e clique em **Transformar dados**.
4. No Power Query, confira os tipos: datas como **Data** e números como **Número decimal**.
   Os arquivos usam vírgula como separador decimal, o padrão brasileiro.
5. **Fechar e Aplicar**.

| Tabela | Endereço |
|---|---|
| carteira_diaria | `https://raw.githubusercontent.com/EliasASilva/market-risk-b3/main/data/powerbi/carteira_diaria.csv` |
| var_atual | `https://raw.githubusercontent.com/EliasASilva/market-risk-b3/main/data/powerbi/var_atual.csv` |
| backtest | `https://raw.githubusercontent.com/EliasASilva/market-risk-b3/main/data/powerbi/backtest.csv` |
| estresse | `https://raw.githubusercontent.com/EliasASilva/market-risk-b3/main/data/powerbi/estresse.csv` |
| ativos | `https://raw.githubusercontent.com/EliasASilva/market-risk-b3/main/data/powerbi/ativos.csv` |

## 2. Medidas (DAX)

Na tabela **var_atual**, clique em **Nova medida** e crie uma de cada vez:

```DAX
VaR 99% (R$) =
CALCULATE ( MAX ( var_atual[var_reais] ),
    var_atual[confianca] = 0.99, var_atual[metodo] = "Histórico" )
```

```DAX
CVaR 99% (R$) =
CALCULATE ( MAX ( var_atual[cvar_reais] ),
    var_atual[confianca] = 0.99, var_atual[metodo] = "Histórico" )
```

Na tabela **carteira_diaria**:

```DAX
Retorno acumulado = LASTNONBLANKVALUE ( carteira_diaria[data], MAX ( carteira_diaria[acumulado_carteira] ) )
```

```DAX
Maior queda = MIN ( carteira_diaria[drawdown] )
```

```DAX
Exceções do VaR = SUM ( carteira_diaria[excecao_var99] )
```

```DAX
Perda (-VaR) = - MAX ( carteira_diaria[var99_historico] )
```

## 3. Montar as páginas

Use o tema escuro (**Exibição > Temas**) para combinar com os outros projetos.

**Página 1: Visão geral**
- 4 **Cartões**: `VaR 99% (R$)`, `CVaR 99% (R$)`, `Retorno acumulado` e `Maior queda`.
- **Gráfico de linhas**: eixo X = `data`; valores = `acumulado_carteira`, `acumulado_ibov` e `acumulado_cdi`.
- **Segmentação de dados** com `data` (estilo "Entre") para escolher o período.

**Página 2: VaR e backtest**
- **Gráfico de linhas**: eixo X = `data`; valores = `retorno_carteira` e a medida `Perda (-VaR)`.
  Os dias em que a linha do retorno fica abaixo da linha do VaR são as exceções.
- **Cartão** com `Exceções do VaR`.
- **Tabela** com a tabela `backtest` (metodo, confianca, excecoes, esperado, resultado, zona_basileia).
  Em `zona_basileia`, use **Formatação condicional > Cor da tela de fundo > Regras**:
  "Verde" em verde, "Amarela" em amarelo e "Vermelha" em vermelho.

**Página 3: Estresse e composição**
- **Gráfico de barras agrupadas**: eixo = `cenario`; valores = `retorno_carteira` e `retorno_ibov`.
- **Gráfico de barras**: eixo = `ticker`; valor = `contribuicao_risco`; legenda = `setor`.
- **Gráfico de rosca**: legenda = `setor`; valores = `peso`.

## 4. Atualizar e publicar

- Para ver os dados mais recentes: **Página Inicial > Atualizar**.
- Salve o arquivo como `dashboard_risco.pbix` na raiz do projeto.
- Tire um print de cada página, salve em `reports/figuras/powerbi_1.png` (e `_2`, `_3`)
  e acrescente no README, na seção "Dashboard no Power BI":

```markdown
![Dashboard - visão geral](reports/figuras/powerbi_1.png)
```
