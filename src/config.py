"""
config.py
=========
Tudo o que você pode querer mudar fica aqui: a carteira, os pesos, o valor
investido, o nível de confiança do VaR e os cenários de estresse.
"""

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Pastas
# ---------------------------------------------------------------------------
PASTA_DADOS = RAIZ / "data"
PASTA_LAKE = PASTA_DADOS / "lake"
ARQUIVO_BANCO = PASTA_LAKE / "risco.duckdb"
PASTA_POWERBI = PASTA_DADOS / "powerbi"     # CSVs que o Power BI lê
PASTA_SQL = RAIZ / "sql"
PASTA_RELATORIOS = RAIZ / "reports"
PASTA_FIGURAS = PASTA_RELATORIOS / "figuras"

# ---------------------------------------------------------------------------
# A carteira: 10 ações grandes do Ibovespa, de setores diferentes, pesos iguais
# ---------------------------------------------------------------------------
CARTEIRA = {
    # ticker: (setor, peso)
    "ITUB4": ("Bancos", 0.10),
    "BBAS3": ("Bancos", 0.10),
    "PETR4": ("Petróleo e gás", 0.10),
    "VALE3": ("Mineração", 0.10),
    "ABEV3": ("Bebidas", 0.10),
    "WEGE3": ("Bens industriais", 0.10),
    "RENT3": ("Locação de veículos", 0.10),
    "LREN3": ("Varejo", 0.10),
    "EGIE3": ("Energia elétrica", 0.10),
    "SUZB3": ("Papel e celulose", 0.10),
}
INDICE = "^BVSP"                 # Ibovespa, para comparação
VALOR_CARTEIRA = 1_000_000       # R$ investidos (para mostrar o risco em reais)

DATA_INICIO = "2015-01-01"       # inclui o Joesley Day (2017) e a COVID (2020)

# Séries do Banco Central (SGS): 12 = CDI diário (% ao dia)
SERIE_CDI = 12

# ---------------------------------------------------------------------------
# Parâmetros de risco
# ---------------------------------------------------------------------------
CONFIANCAS = [0.95, 0.99]   # VaR de 95% e de 99%
JANELA = 252                # 1 ano de pregões para estimar o risco
SIMULACOES = 10_000         # cenários do Monte Carlo
GRAUS_LIBERDADE_T = 5       # caudas "gordas" no Monte Carlo (t de Student)
SEMENTE = 42

# Cenários de estresse: crises brasileiras reais (data inicial, data final)
CENARIOS = {
    "Joesley Day (18/05/2017)": ("2017-05-18", "2017-05-18"),
    "Greve dos caminhoneiros (mai-jun/2018)": ("2018-05-21", "2018-06-18"),
    "Crash da COVID (fev-mar/2020)": ("2020-02-21", "2020-03-23"),
}
