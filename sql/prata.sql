-- =============================================================================
-- CAMADA PRATA: dados limpos
-- =============================================================================
-- * remove preços vazios, zerados ou negativos
-- * se a mesma (data, ticker) veio repetida, fica a carga mais recente
-- * CDI convertido de "% ao dia" para taxa decimal (0,04% -> 0,0004)

DROP TABLE IF EXISTS prata_precos;

CREATE TABLE prata_precos AS
SELECT data, ticker, fechamento, volume
FROM (
    SELECT
        CAST(data AS DATE)          AS data,
        ticker,
        CAST(fechamento AS DOUBLE)  AS fechamento,
        CAST(volume AS DOUBLE)      AS volume,
        ROW_NUMBER() OVER (PARTITION BY CAST(data AS DATE), ticker
                           ORDER BY carregado_em DESC) AS ordem
    FROM bronze_precos
    WHERE fechamento IS NOT NULL
      AND fechamento > 0
)
WHERE ordem = 1;

DROP TABLE IF EXISTS prata_cdi;

CREATE TABLE prata_cdi AS
SELECT DISTINCT
    CAST(data AS DATE)              AS data,
    CAST(cdi_pct_dia AS DOUBLE) / 100 AS cdi_dia
FROM bronze_cdi
WHERE cdi_pct_dia IS NOT NULL;
