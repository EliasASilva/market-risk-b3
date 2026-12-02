"""
analisar.py
===========
Calcula o risco da carteira a partir da camada OURO e gera:
    * reports/resultados.md        relatório completo
    * reports/figuras/*.png        gráficos do README
    * data/powerbi/*.csv           tabelas que o Power BI lê
    * README.md                    seção de resultados atualizada sozinha

Uso (depois do pipeline):
    python -m src.analisar
"""

import numpy as np
import pandas as pd

from src import config, graficos, risco


def num(n, casas=0):
    return f"{n:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(v, casas=2):
    return f"{v * 100:.{casas}f}%".replace(".", ",")


def reais(v):
    return ("-R$ " if v < 0 else "R$ ") + num(abs(v))


def carregar():
    import duckdb
    con = duckdb.connect(str(config.ARQUIVO_BANCO), read_only=True)
    ret = con.execute("SELECT data, ticker, retorno FROM ouro_retornos").df()
    cdi = con.execute("SELECT data, cdi_dia FROM prata_cdi").df()
    con.close()
    return ret, cdi


def main(ret=None, cdi=None):
    config.PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)
    config.PASTA_POWERBI.mkdir(parents=True, exist_ok=True)
    for antigo in config.PASTA_FIGURAS.glob("*.png"):
        antigo.unlink()

    print("1/6 Lendo a camada ouro...")
    if ret is None:
        ret, cdi = carregar()
    ret["data"] = pd.to_datetime(ret["data"])
    cdi["data"] = pd.to_datetime(cdi["data"])
    largos = ret.pivot(index="data", columns="ticker", values="retorno").sort_index()
    ativos = list(config.CARTEIRA)
    R = largos[ativos].dropna()                       # só dias com todos os ativos
    pesos = pd.Series({t: p for t, (_, p) in config.CARTEIRA.items()})
    r_cart = pd.Series(R.to_numpy() @ pesos[ativos].to_numpy(), index=R.index)
    r_ibov = largos["IBOV"].reindex(R.index).fillna(0)
    serie_cdi = cdi.set_index("data")["cdi_dia"].reindex(R.index).ffill().fillna(0)
    print(f"    {num(len(R))} pregões de {R.index.min():%d/%m/%Y} a {R.index.max():%d/%m/%Y}")

    # --- VaR de hoje (último ano) ------------------------------------------
    print("2/6 Calculando o VaR de amanhã pelos 3 métodos...")
    jan_R = R.tail(config.JANELA)
    jan_c = r_cart.tail(config.JANELA)
    linhas_var = []
    for c in config.CONFIANCAS:
        for metodo, (v, cv) in {
            "Histórico": risco.var_historico(jan_c, c),
            "Paramétrico": risco.var_parametrico(jan_c, c),
            "Monte Carlo": risco.var_monte_carlo(jan_R, pesos[ativos], c),
        }.items():
            linhas_var.append({"metodo": metodo, "confianca": c, "var": v, "cvar": cv,
                               "var_reais": v * config.VALOR_CARTEIRA,
                               "cvar_reais": cv * config.VALOR_CARTEIRA})
    var_atual = pd.DataFrame(linhas_var)
    for _, l in var_atual[var_atual["confianca"] == 0.99].iterrows():
        print(f"    VaR 99% {l['metodo']:<12} {pct(l['var'])} ({reais(l['var_reais'])}) | CVaR {pct(l['cvar'])}")

    # --- Backtest --------------------------------------------------------------
    print("3/6 Backtest: testando o VaR em cada dia do histórico (leva um pouco)...")
    backtests, previsoes = [], {}
    for c in config.CONFIANCAS:
        previsoes[c] = risco.previsoes_var(R, pesos[ativos], c)
        backtests.append(risco.resumo_backtest(previsoes[c], c))
    backtest = pd.concat(backtests, ignore_index=True)
    for _, l in backtest[backtest["confianca"] == 0.99].iterrows():
        print(f"    {l['metodo']:<12} {l['excecoes']} exceções (esperado {num(l['esperado'], 1)}) "
              f"-> Kupiec: {l['resultado']} | Basileia: {l['zona_basileia']}")

    # --- Estresse, contribuição, indicadores ------------------------------
    print("4/6 Estresse com crises reais e contribuição de risco...")
    est = risco.estresse(largos, pesos[ativos])
    contrib = risco.contribuicao_risco(jan_R, pesos[ativos])
    contrib["setor"] = [config.CARTEIRA[t][0] for t in contrib.index]
    soma_var, var_cart = risco.beneficio_diversificacao(jan_R, pesos[ativos])
    ind = {"Carteira": risco.indicadores(r_cart, serie_cdi),
           "Ibovespa": risco.indicadores(r_ibov, serie_cdi)}

    # --- Gráficos ---------------------------------------------------------------
    print("5/6 Gráficos...")
    graficos.grafico_acumulado(r_cart, r_ibov, serie_cdi)
    graficos.grafico_backtest(previsoes[0.99])
    v99 = var_atual.query("confianca == 0.99 and metodo == 'Histórico'").iloc[0]
    graficos.grafico_distribuicao(jan_c, v99["var"], v99["cvar"])
    if len(est):
        graficos.grafico_estresse(est)
    graficos.grafico_contribuicao(contrib)

    # --- Saídas --------------------------------------------------------------------
    print("6/6 Salvando tabelas do Power BI, relatório e README...")
    exportar_powerbi(r_cart, r_ibov, serie_cdi, previsoes, var_atual, backtest, est, contrib, R)
    escrever_relatorio(R, var_atual, backtest, est, contrib, ind, soma_var, var_cart)
    print("Pronto! Veja reports/resultados.md, reports/figuras/ e data/powerbi/.")


def exportar_powerbi(r_cart, r_ibov, cdi, previsoes, var_atual, backtest, est, contrib, R):
    """CSVs no padrão brasileiro (; separa colunas e , separa decimais)."""
    salvar = lambda df, nome: df.to_csv(config.PASTA_POWERBI / nome, sep=";", decimal=",",
                                        index=False, encoding="utf-8-sig")
    diaria = pd.DataFrame({
        "data": r_cart.index.date,
        "retorno_carteira": r_cart.values,
        "retorno_ibov": r_ibov.values,
        "cdi_dia": cdi.values,
        "acumulado_carteira": (1 + r_cart).cumprod().values - 1,
        "acumulado_ibov": (1 + r_ibov).cumprod().values - 1,
        "acumulado_cdi": (1 + cdi).cumprod().values - 1,
    })
    acum = (1 + r_cart).cumprod()
    diaria["drawdown"] = (acum / acum.cummax() - 1).values
    p99 = previsoes[0.99]
    diaria = diaria.merge(pd.DataFrame({
        "data": p99.index.date,
        "var99_historico": p99["Histórico"].values,
        "var99_parametrico": p99["Paramétrico"].values,
        "var99_monte_carlo": p99["Monte Carlo"].values,
        "excecao_var99": (p99["retorno"] < -p99["Histórico"]).astype(int).values,
    }), on="data", how="left")
    salvar(diaria, "carteira_diaria.csv")
    salvar(var_atual, "var_atual.csv")
    salvar(backtest, "backtest.csv")
    salvar(est, "estresse.csv")
    ativos = contrib.reset_index().rename(columns={"index": "ticker"})
    ativos["retorno_acumulado"] = [(1 + R[t]).prod() - 1 for t in ativos["ticker"]]
    salvar(ativos, "ativos.csv")


def escrever_relatorio(R, var_atual, backtest, est, contrib, ind, soma_var, var_cart):
    def md(t, **kw):
        try:
            return t.to_markdown(disable_numparse=True, **kw)
        except ImportError:
            return "```\n" + t.to_string(**kw) + "\n```"

    va = var_atual.assign(
        confianca=var_atual["confianca"].map(lambda c: f"{int(c*100)}%"),
        var=var_atual["var"].map(pct), cvar=var_atual["cvar"].map(pct),
        var_reais=var_atual["var_reais"].map(reais), cvar_reais=var_atual["cvar_reais"].map(reais),
    )
    bt = backtest.assign(
        confianca=backtest["confianca"].map(lambda c: f"{int(c*100)}%"),
        taxa_excecoes=backtest["taxa_excecoes"].map(pct),
        kupiec_p=backtest["kupiec_p"].map(lambda v: num(v, 3)),
        esperado=backtest["esperado"].map(lambda v: num(v, 1)),
    )
    es = est.assign(
        retorno_carteira=est["retorno_carteira"].map(pct), perda_reais=est["perda_reais"].map(reais),
        retorno_ibov=est["retorno_ibov"].map(pct), retorno_pior_ativo=est["retorno_pior_ativo"].map(pct),
    ) if len(est) else est
    ct = contrib.assign(peso=contrib["peso"].map(lambda v: pct(v, 0)),
                        vol_anual=contrib["vol_anual"].map(lambda v: pct(v, 1)),
                        contribuicao_risco=contrib["contribuicao_risco"].map(lambda v: pct(v, 1)))
    indic = pd.DataFrame(ind).T
    indic_fmt = pd.DataFrame({
        "retorno total": indic["retorno_total"].map(lambda v: pct(v, 1)),
        "retorno ao ano": indic["retorno_anual"].map(lambda v: pct(v, 1)),
        "volatilidade ao ano": indic["vol_anual"].map(lambda v: pct(v, 1)),
        "Sharpe (vs CDI)": indic["sharpe"].map(lambda v: num(v, 2)),
        "maior queda": indic["max_drawdown"].map(lambda v: pct(v, 1)),
    })
    reducao = 1 - var_cart / soma_var

    texto = f"""# Resultados (gerado automaticamente por src/analisar.py)

Carteira de {len(config.CARTEIRA)} ações com pesos iguais, {reais(config.VALOR_CARTEIRA)} investidos.
Período: {R.index.min():%d/%m/%Y} a {R.index.max():%d/%m/%Y} ({num(len(R))} pregões).

## 1. VaR e CVaR para o próximo dia (janela de {config.JANELA} pregões)

{md(va, index=False)}

## 2. Backtest (cada dia previsto só com o ano anterior)

{md(bt, index=False)}

## 3. Estresse com crises reais

{md(es, index=False) if len(est) else "(período fora dos dados)"}

## 4. Contribuição de cada ação para o risco

{md(ct)}

Diversificação: somando o VaR 99% de cada ação isolada, o risco seria {pct(soma_var)};
a carteira junta tem VaR de {pct(var_cart)} (**{pct(reducao, 0)} menor**).

## 5. Desempenho

{md(indic_fmt)}
"""
    (config.PASTA_RELATORIOS / "resultados.md").write_text(texto, encoding="utf-8")

    # ---- README: bloco entre as marcações -------------------------------
    v = var_atual.set_index(["confianca", "metodo"])
    b = backtest[backtest["confianca"] == 0.99].set_index("metodo")
    linhas_bt = "\n".join(
        f"| {m} | {pct(v.loc[(0.99, m), 'var'])} ({reais(v.loc[(0.99, m), 'var_reais'])}) "
        f"| {pct(v.loc[(0.99, m), 'cvar'])} | {b.loc[m, 'excecoes']} (esperado {num(b.loc[m, 'esperado'], 1)}) "
        f"| {b.loc[m, 'resultado']} | {b.loc[m, 'zona_basileia']} |"
        for m in ["Histórico", "Paramétrico", "Monte Carlo"])
    linhas_est = "\n".join(
        f"| {l['cenario']} | {pct(l['retorno_carteira'], 1)} ({reais(-l['perda_reais'])}) | {pct(l['retorno_ibov'], 1)} |"
        for _, l in est.iterrows())
    c = ind["Carteira"]
    bloco = f"""Dados até **{R.index.max():%d/%m/%Y}**, atualizados automaticamente pelo GitHub Actions.

**Quanto a carteira de {reais(config.VALOR_CARTEIRA)} pode perder amanhã (99% de confiança):**

| Método | VaR 99% | CVaR 99% | Exceções no backtest | Teste de Kupiec | Semáforo de Basileia (250 dias) |
|---|---|---|---|---|---|
{linhas_bt}

**Estresse: se as crises do passado acontecessem com esta carteira:**

| Cenário | Carteira | Ibovespa |
|---|---|---|
{linhas_est}

- **Diversificação:** o VaR da carteira é **{pct(reducao, 0)} menor** do que a soma do VaR de cada ação isolada.
- **Desempenho desde {R.index.min():%m/%Y}:** {pct(c['retorno_anual'], 1)} ao ano, volatilidade de {pct(c['vol_anual'], 1)} e maior queda de {pct(c['max_drawdown'], 1)}."""
    readme = config.RAIZ / "README.md"
    if readme.exists():
        conteudo = readme.read_text(encoding="utf-8")
        ini, fim = "<!-- RESULTADOS:INICIO -->", "<!-- RESULTADOS:FIM -->"
        if ini in conteudo and fim in conteudo:
            antes, resto = conteudo.split(ini, 1)
            _, depois = resto.split(fim, 1)
            readme.write_text(f"{antes}{ini}\n{bloco}\n{fim}{depois}", encoding="utf-8")
            print("    README.md atualizado com os resultados")


if __name__ == "__main__":
    main()
