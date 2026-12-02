"""
pipeline.py
===========
Monta o data lake em 3 camadas (arquitetura medalhão) com DuckDB + SQL:

    BRONZE -> dados brutos da internet (Yahoo Finance e Banco Central)
    PRATA  -> dados limpos, sem duplicidade          (sql/prata.sql)
    OURO   -> retornos diários dos ativos e da carteira (sql/ouro.sql)

Uso, na raiz do projeto:
    python -m src.pipeline            # baixa os dados reais
    python -m src.pipeline --exemplo  # dados falsos, para testar sem internet
"""

import sys
import time
from datetime import datetime, timezone

import pandas as pd

from src import config, coleta

try:
    import duckdb
except ImportError:  # pragma: no cover
    duckdb = None


def conectar():
    if duckdb is None:
        raise ImportError("Instale o DuckDB: pip install duckdb")
    config.PASTA_LAKE.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(str(config.ARQUIVO_BANCO))


def executar_arquivo_sql(con, nome):
    texto = (config.PASTA_SQL / nome).read_text(encoding="utf-8")
    linhas = [l for l in texto.splitlines() if not l.strip().startswith("--")]
    for comando in "\n".join(linhas).split(";"):
        if comando.strip():
            con.execute(comando)


def num(n):
    return f"{n:,}".replace(",", ".")


# =============================================================================
# Checagens de qualidade
# =============================================================================
def checar_qualidade(con):
    """Cada checagem conta problemas. 'critica' = para o pipeline."""
    tickers_esperados = len(config.CARTEIRA) + 1  # + Ibovespa
    checagens = [
        ("Ativos faltando na base",
         f"SELECT {tickers_esperados} - COUNT(DISTINCT ticker) FROM prata_precos", True),
        ("(data, ticker) repetidos",
         "SELECT COUNT(*) - COUNT(DISTINCT CAST(data AS VARCHAR) || ticker) FROM prata_precos", True),
        ("CDI sem dados",
         "SELECT CASE WHEN COUNT(*) = 0 THEN 1 ELSE 0 END FROM prata_cdi", True),
        ("Variações diárias acima de 40% (informativo)",
         "SELECT COUNT(*) FROM ouro_retornos WHERE ABS(retorno) > 0.40", False),
    ]
    resultados = []
    for nome, sql, critica in checagens:
        problemas = con.execute(sql).fetchone()[0]
        status = "OK" if problemas == 0 else ("FALHOU" if critica else "ATENÇÃO")
        resultados.append((nome, problemas, status))
        print(f"    [{status:^7}] {nome}: {num(problemas)}")

    config.PASTA_RELATORIOS.mkdir(exist_ok=True)
    linhas = ["# Relatório de qualidade dos dados", "",
              "| Checagem | Problemas | Status |", "|---|---|---|"]
    linhas += [f"| {n} | {num(p)} | {s} |" for n, p, s in resultados]
    (config.PASTA_RELATORIOS / "qualidade.md").write_text("\n".join(linhas), encoding="utf-8")

    falhas = [r[0] for r in resultados if r[2] == "FALHOU"]
    if falhas:
        raise ValueError(f"Checagens críticas falharam: {falhas}. Veja reports/qualidade.md")


# =============================================================================
# Camadas
# =============================================================================
def camada_bronze(con, exemplo=False):
    if exemplo:
        precos, cdi = coleta.dados_exemplo()
    else:
        print("    baixando cotações (Yahoo Finance)...")
        precos = coleta.baixar_precos()
        print("    baixando CDI (Banco Central)...")
        cdi = coleta.baixar_cdi()
    agora = datetime.now(timezone.utc).replace(tzinfo=None)
    precos["carregado_em"] = agora
    cdi["carregado_em"] = agora

    con.register("df_precos", precos)
    con.register("df_cdi", cdi)
    con.execute("CREATE OR REPLACE TABLE bronze_precos AS SELECT * FROM df_precos")
    con.execute("CREATE OR REPLACE TABLE bronze_cdi AS SELECT * FROM df_cdi")

    # Tabela de pesos da carteira (vem do config.py)
    pesos = pd.DataFrame([(t, s, p) for t, (s, p) in config.CARTEIRA.items()],
                         columns=["ticker", "setor", "peso"])
    con.register("df_pesos", pesos)
    con.execute("CREATE OR REPLACE TABLE pesos AS SELECT * FROM df_pesos")


def main():
    exemplo = "--exemplo" in sys.argv
    con = conectar()
    etapas = [
        ("BRONZE", lambda: camada_bronze(con, exemplo), "bronze_precos"),
        ("PRATA", lambda: executar_arquivo_sql(con, "prata.sql"), "prata_precos"),
        ("OURO", lambda: executar_arquivo_sql(con, "ouro.sql"), "ouro_retornos"),
    ]
    for nome, etapa, tabela in etapas:
        inicio = time.time()
        print(f"Camada {nome}{' (dados de EXEMPLO)' if exemplo and nome == 'BRONZE' else ''}...")
        etapa()
        n = con.execute(f"SELECT COUNT(*) FROM {tabela}").fetchone()[0]
        print(f"    {num(n)} linhas em {time.time() - inicio:.1f}s")
    print("Checagens de qualidade...")
    checar_qualidade(con)
    ultima = con.execute("SELECT MAX(data) FROM ouro_carteira").fetchone()[0]
    con.close()
    print(f"Pipeline concluído! Dados até {ultima}.")


if __name__ == "__main__":
    main()
