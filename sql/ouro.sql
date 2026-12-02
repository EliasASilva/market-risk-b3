-- =============================================================================
-- CAMADA OURO: retornos prontos para a análise de risco
-- =============================================================================
-- Retorno diário = preço de hoje / preço do pregão anterior - 1
-- A função LAG pega o valor da linha anterior dentro de cada ticker.

DROP TABLE IF EXISTS ouro_retornos;

CREATE TABLE ouro_retornos AS
SELECT data, ticker, fechamento, retorno
FROM (
    SELECT
        data,
        ticker,
        fechamento,
        fechamento / LAG(fechamento) OVER (PARTITION BY ticker ORDER BY data) - 1 AS retorno
    FROM prata_precos
)
WHERE retorno IS NOT NULL;

-- Retorno da carteira: soma ponderada dos retornos dos ativos no dia.
-- (pesos fixos rebalanceados diariamente, a convenção usual em risco de mercado)
-- Só entram os dias em que TODOS os ativos negociaram.

DROP TABLE IF EXISTS ouro_carteira;

CREATE TABLE ouro_carteira AS
SELECT
    r.data,
    SUM(r.retorno * p.peso) AS retorno_carteira
FROM ouro_retornos r
JOIN pesos p ON p.ticker = r.ticker
GROUP BY r.data
HAVING COUNT(*) = (SELECT COUNT(*) FROM pesos);
