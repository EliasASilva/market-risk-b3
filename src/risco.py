"""
risco.py
========
As medidas de risco de mercado.

VaR (Value at Risk, "valor em risco")
    "Com 99% de confiança, a carteira não perde mais que X num dia."
    Ou seja: só em 1 a cada 100 dias a perda deve passar de X.

CVaR (Expected Shortfall, "perda esperada na cauda")
    "Nos dias em que a perda passa do VaR, quanto se perde em média?"
    O VaR diz onde começa o dia ruim; o CVaR diz o tamanho do estrago.
    O acordo de Basileia (regulação bancária) passou a usar o CVaR justamente
    porque o VaR não enxerga o tamanho das perdas extremas.

Três jeitos de calcular:
    1. HISTÓRICO     -> olha as perdas que já aconteceram no último ano.
                        Simples e sem suposições, mas só "conhece" o passado recente.
    2. PARAMÉTRICO   -> supõe que os retornos seguem uma curva normal (sino).
                        Rápido, mas subestima quedas extremas (o mercado tem
                        "caudas gordas": crises acontecem mais do que a normal prevê).
    3. MONTE CARLO   -> simula 10 mil dias possíveis usando a correlação entre
                        as ações e uma distribuição t de Student (caudas gordas).

Retornos são decimais: -0,02 = queda de 2%. O VaR é mostrado como perda positiva.
"""

import numpy as np
import pandas as pd
from scipy import stats

from src import config


# =============================================================================
# VaR e CVaR de um dia
# =============================================================================
def var_historico(r, confianca):
    r = np.asarray(r)
    var = -np.quantile(r, 1 - confianca)
    cauda = r[r <= -var]
    return var, -cauda.mean() if len(cauda) else var


def var_parametrico(r, confianca):
    r = np.asarray(r)
    mu, sigma = r.mean(), r.std(ddof=1)
    z = stats.norm.ppf(1 - confianca)
    var = -(mu + z * sigma)
    cvar = -(mu - sigma * stats.norm.pdf(z) / (1 - confianca))
    return var, cvar


def simular_carteira(R, pesos, n_sim, gl=config.GRAUS_LIBERDADE_T, rng=None):
    """
    Monte Carlo com t de Student multivariada:
        1. mede a média e a covariância (como as ações se movem juntas) da janela;
        2. sorteia n_sim dias com essa estrutura, mas com caudas gordas;
        3. aplica os pesos da carteira em cada dia simulado.
    """
    rng = rng or np.random.default_rng(config.SEMENTE)
    R = np.asarray(R)
    mu = R.mean(axis=0)
    cov = np.cov(R, rowvar=False) * (gl - 2) / gl  # ajuste para a t ter a mesma variância
    normal = rng.multivariate_normal(np.zeros(len(mu)), cov, size=n_sim)
    escala = np.sqrt(gl / rng.chisquare(gl, size=n_sim))[:, None]
    return (mu + normal * escala) @ np.asarray(pesos)


def var_monte_carlo(R, pesos, confianca, n_sim=config.SIMULACOES, rng=None):
    simulado = simular_carteira(R, pesos, n_sim, rng=rng)
    return var_historico(simulado, confianca)


# =============================================================================
# Backtest: o VaR funciona de verdade?
# =============================================================================
def previsoes_var(R: pd.DataFrame, pesos, confianca, janela=config.JANELA, n_sim_mc=2000):
    """
    Para cada dia, calcula o VaR usando SÓ o ano anterior e compara com o que
    aconteceu no dia seguinte. É como o banco usaria o modelo na vida real.
    """
    rng = np.random.default_rng(config.SEMENTE)
    w = np.asarray(pesos)
    rc = R.to_numpy() @ w
    linhas = []
    for t in range(janela, len(R)):
        jan_ativos = R.to_numpy()[t - janela:t]
        jan_cart = rc[t - janela:t]
        linhas.append({
            "data": R.index[t],
            "retorno": rc[t],
            "Histórico": var_historico(jan_cart, confianca)[0],
            "Paramétrico": var_parametrico(jan_cart, confianca)[0],
            "Monte Carlo": var_monte_carlo(jan_ativos, w, confianca, n_sim_mc, rng)[0],
        })
    return pd.DataFrame(linhas).set_index("data")


def teste_kupiec(excecoes, total, confianca):
    """
    Teste de Kupiec (proporção de falhas):
    Com VaR de 99%, espera-se que a perda passe do VaR em ~1% dos dias.
    Se acontecer muito mais (ou muito menos), o modelo está errado.
    p-valor < 0,05 -> o modelo é REJEITADO.
    """
    p = 1 - confianca
    x, T = excecoes, total
    taxa = x / T
    def logv(prob, k, n):
        a = (n - k) * np.log(1 - prob) if prob < 1 else 0.0
        b = k * np.log(prob) if prob > 0 else 0.0
        return a + b
    lr = -2 * (logv(p, x, T) - logv(taxa, x, T))
    return float(lr), float(1 - stats.chi2.cdf(lr, 1))


def zona_basileia(excecoes_250):
    """Semáforo do Comitê de Basileia para VaR 99% nos últimos 250 dias."""
    if excecoes_250 <= 4:
        return "Verde"
    if excecoes_250 <= 9:
        return "Amarela"
    return "Vermelha"


def resumo_backtest(previsoes, confianca) -> pd.DataFrame:
    linhas = []
    for metodo in ["Histórico", "Paramétrico", "Monte Carlo"]:
        exc = previsoes["retorno"] < -previsoes[metodo]
        x, T = int(exc.sum()), int(len(exc))
        lr, pval = teste_kupiec(x, T, confianca)
        linhas.append({
            "metodo": metodo, "confianca": confianca, "dias": T,
            "excecoes": x, "esperado": round(T * (1 - confianca), 1),
            "taxa_excecoes": x / T, "kupiec_p": pval,
            "resultado": "Aprovado" if pval >= 0.05 else "Rejeitado",
            "excecoes_250d": int(exc.tail(250).sum()),
            "zona_basileia": zona_basileia(int(exc.tail(250).sum())) if confianca == 0.99 else "-",
        })
    return pd.DataFrame(linhas)


# =============================================================================
# Estresse com crises reais
# =============================================================================
def estresse(retornos_largos: pd.DataFrame, pesos: pd.Series) -> pd.DataFrame:
    """
    Pergunta: "se a crise X acontecesse hoje com esta carteira, quanto perderíamos?"
    Usamos o que cada ação realmente fez naquele período.
    """
    linhas = []
    for nome, (ini, fim) in config.CENARIOS.items():
        periodo = retornos_largos.loc[ini:fim]
        if periodo.empty:
            continue
        acumulado = (1 + periodo).prod() - 1
        carteira = float((acumulado[pesos.index] * pesos).sum())
        linhas.append({
            "cenario": nome, "dias": len(periodo),
            "retorno_carteira": carteira,
            "perda_reais": -carteira * config.VALOR_CARTEIRA,
            "retorno_ibov": float(acumulado.get("IBOV", np.nan)),
            "pior_ativo": acumulado[pesos.index].idxmin(),
            "retorno_pior_ativo": float(acumulado[pesos.index].min()),
        })
    return pd.DataFrame(linhas)


# =============================================================================
# De onde vem o risco?
# =============================================================================
def contribuicao_risco(R: pd.DataFrame, pesos: pd.Series) -> pd.DataFrame:
    """
    Quanto cada ação contribui para o risco TOTAL da carteira.
    Uma ação muito volátil, mas pouco correlacionada com as outras, contribui
    pouco: é o efeito da diversificação.
    """
    w = pesos[R.columns].to_numpy()
    cov = np.cov(R.to_numpy(), rowvar=False)
    sigma_p = np.sqrt(w @ cov @ w)
    componente = w * (cov @ w) / sigma_p
    vol_individual = np.sqrt(np.diag(cov))
    return pd.DataFrame({
        "peso": w,
        "vol_anual": vol_individual * np.sqrt(252),
        "contribuicao_risco": componente / sigma_p,
    }, index=R.columns).sort_values("contribuicao_risco", ascending=False)


def beneficio_diversificacao(R: pd.DataFrame, pesos: pd.Series, confianca=0.99):
    """VaR se cada ação fosse analisada sozinha (somando) x VaR da carteira junta."""
    soma = sum(pesos[t] * var_historico(R[t], confianca)[0] for t in R.columns)
    carteira = var_historico(R.to_numpy() @ pesos[R.columns].to_numpy(), confianca)[0]
    return soma, carteira


def indicadores(r: pd.Series, cdi: pd.Series) -> dict:
    """Retorno, volatilidade, índice de Sharpe (vs CDI) e maior queda acumulada."""
    acumulado = (1 + r).cumprod()
    anos = len(r) / 252
    excesso = r - cdi.reindex(r.index).fillna(0)
    return {
        "retorno_total": float(acumulado.iloc[-1] - 1),
        "retorno_anual": float(acumulado.iloc[-1] ** (1 / anos) - 1),
        "vol_anual": float(r.std() * np.sqrt(252)),
        "sharpe": float(excesso.mean() / r.std() * np.sqrt(252)),
        "max_drawdown": float((acumulado / acumulado.cummax() - 1).min()),
    }
