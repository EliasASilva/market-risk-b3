"""
coleta.py
=========
Busca os dados na internet (camada BRONZE):

    * Cotações diárias das ações e do Ibovespa  -> Yahoo Finance (biblioteca yfinance)
    * CDI diário                                -> API SGS do Banco Central

Usamos o preço AJUSTADO, que desconta dividendos e desdobramentos.
Sem o ajuste, um desdobramento de ações apareceria como uma "queda" de 50%.

Para testar sem internet existe o modo exemplo (dados_exemplo), que gera
cotações falsas no mesmo formato.
"""

from datetime import date, datetime

import numpy as np
import pandas as pd

from src import config


def baixar_precos() -> pd.DataFrame:
    """Uma linha por (data, ticker) com o preço de fechamento ajustado e o volume."""
    import yfinance as yf

    import time

    tickers = [f"{t}.SA" for t in config.CARTEIRA] + [config.INDICE]
    # O Yahoo às vezes recusa pedidos seguidos: tentamos até 3 vezes
    for tentativa in range(1, 4):
        bruto = yf.download(tickers, start=config.DATA_INICIO, auto_adjust=True,
                            progress=False, group_by="column", threads=True)
        if not bruto.empty and bruto["Close"].notna().any().all():
            break
        print(f"    Yahoo não respondeu tudo (tentativa {tentativa}), aguardando...")
        time.sleep(20 * tentativa)
    fechamento = bruto["Close"].stack().rename("fechamento")
    volume = bruto["Volume"].stack().rename("volume")
    df = pd.concat([fechamento, volume], axis=1).reset_index()
    df.columns = ["data", "ticker", "fechamento", "volume"]
    df["ticker"] = df["ticker"].str.replace(".SA", "", regex=False).replace({config.INDICE: "IBOV"})
    return df


def baixar_cdi() -> pd.DataFrame:
    """
    A API do Banco Central limita consultas de séries diárias a 10 anos,
    então buscamos em pedaços de 5 anos e juntamos.
    """
    import requests

    inicio = datetime.strptime(config.DATA_INICIO, "%Y-%m-%d").date()
    pedacos = []
    while inicio <= date.today():
        fim = min(date(inicio.year + 4, 12, 31), date.today())
        url = (f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{config.SERIE_CDI}/dados"
               f"?formato=json&dataInicial={inicio:%d/%m/%Y}&dataFinal={fim:%d/%m/%Y}")
        resposta = requests.get(url, timeout=60)
        resposta.raise_for_status()
        pedacos.append(pd.DataFrame(resposta.json()))
        inicio = date(fim.year + 1, 1, 1)
    df = pd.concat(pedacos, ignore_index=True)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = df["valor"].astype(float)
    return df[["data", "valor"]].rename(columns={"valor": "cdi_pct_dia"})


def dados_exemplo():
    """Cotações e CDI FALSOS, só para testar o código sem internet."""
    rng = np.random.default_rng(config.SEMENTE)
    datas = pd.bdate_range(config.DATA_INICIO, date.today())
    n, k = len(datas), len(config.CARTEIRA)
    mercado = rng.standard_t(4, n) * 0.011
    # choques nas datas de crise, para o estresse ter o que mostrar
    for d, choque in [("2017-05-18", -0.09), ("2020-03-09", -0.12), ("2020-03-12", -0.14),
                      ("2020-03-16", -0.12), ("2020-03-18", -0.10)]:
        if pd.Timestamp(d) in datas:
            mercado[datas.get_loc(pd.Timestamp(d))] = choque
    linhas = []
    for i, t in enumerate(list(config.CARTEIRA) + ["IBOV"]):
        beta = 1.0 if t == "IBOV" else rng.uniform(0.6, 1.4)
        ruido = 0 if t == "IBOV" else rng.standard_t(4, n) * rng.uniform(0.008, 0.016)
        ret = 0.0003 + beta * mercado + ruido
        preco = 20 * np.exp(np.cumsum(np.log1p(np.clip(ret, -0.5, None))))
        linhas.append(pd.DataFrame({"data": datas, "ticker": t, "fechamento": preco,
                                    "volume": rng.integers(1e6, 5e7, n)}))
    precos = pd.concat(linhas, ignore_index=True)
    cdi = pd.DataFrame({"data": datas, "cdi_pct_dia": 0.04})
    return precos, cdi
