"""
graficos.py
===========
Gráficos para o README (mesmo visual dos outros projetos).
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from src import config

AZUL = "#3B5BDB"
LARANJA = "#E8590C"
CINZA = "#868E96"
VERDE = "#2B8A3E"
VERMELHO = "#C92A2A"

plt.rcParams.update({
    "figure.dpi": 120, "savefig.bbox": "tight", "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.25, "font.size": 10,
})


def _salvar(fig, nome):
    config.PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)
    caminho = config.PASTA_FIGURAS / nome
    fig.savefig(caminho)
    plt.close(fig)
    return caminho


def grafico_acumulado(r_cart, r_ibov, cdi):
    fig, ax = plt.subplots(figsize=(8, 4))
    for serie, nome, cor in [(r_cart, "Carteira", AZUL), (r_ibov, "Ibovespa", CINZA), (cdi, "CDI", VERDE)]:
        ax.plot(serie.index, ((1 + serie).cumprod() - 1) * 100, color=cor, lw=1.8, label=nome)
    ax.set_ylabel("Retorno acumulado (%)")
    ax.set_title("Carteira x Ibovespa x CDI")
    ax.legend()
    return _salvar(fig, "retorno_acumulado.png")


def grafico_backtest(prev, metodo="Histórico", confianca=0.99):
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(prev.index, prev["retorno"] * 100, color=CINZA, width=1.5, label="Retorno diário")
    ax.plot(prev.index, -prev[metodo] * 100, color=AZUL, lw=1.3, label=f"VaR {int(confianca*100)}% ({metodo})")
    exc = prev["retorno"] < -prev[metodo]
    ax.scatter(prev.index[exc], prev["retorno"][exc] * 100, color=VERMELHO, s=14, zorder=3,
               label=f"Exceções ({exc.sum()})")
    ax.set_ylabel("%")
    ax.set_title("Backtest: perdas que passaram do VaR previsto")
    ax.legend(loc="upper left", framealpha=0.9)
    return _salvar(fig, "backtest_var.png")


def grafico_distribuicao(r, var_h, cvar_h, confianca=0.99):
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(r * 100, bins=80, color=AZUL, alpha=0.75, density=True)
    ax.axvline(-var_h * 100, color=LARANJA, lw=2, label=f"VaR {int(confianca*100)}%: {var_h*100:.2f}%".replace(".", ","))
    ax.axvline(-cvar_h * 100, color=VERMELHO, lw=2, ls="--", label=f"CVaR {int(confianca*100)}%: {cvar_h*100:.2f}%".replace(".", ","))
    ax.set_xlabel("Retorno diário da carteira (%) - último ano")
    ax.set_title("Distribuição dos retornos e a cauda de perdas")
    ax.legend()
    return _salvar(fig, "distribuicao_var.png")


def grafico_estresse(est):
    fig, ax = plt.subplots(figsize=(8, 3.6))
    y = np.arange(len(est))
    ax.barh(y - 0.18, est["retorno_carteira"] * 100, height=0.35, color=AZUL, label="Carteira")
    ax.barh(y + 0.18, est["retorno_ibov"] * 100, height=0.35, color=CINZA, label="Ibovespa")
    ax.set_yticks(y)
    ax.set_yticklabels(est["cenario"])
    ax.set_xlabel("Retorno no período (%)")
    ax.set_title("Estresse: crises brasileiras reais aplicadas à carteira")
    ax.legend()
    return _salvar(fig, "estresse.png")


def grafico_contribuicao(contrib):
    t = contrib.sort_values("contribuicao_risco")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(t.index, t["contribuicao_risco"] * 100, color=AZUL, label="Contribuição para o risco")
    ax.scatter(t["peso"] * 100, t.index, color=LARANJA, zorder=3, label="Peso na carteira")
    ax.set_xlabel("%")
    ax.set_title("De onde vem o risco da carteira")
    ax.legend()
    return _salvar(fig, "contribuicao_risco.png")
