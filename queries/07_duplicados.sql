-- 07_duplicados.sql
-- Subpregunta 4 (parte 1): ¿cuántos textos están repetidos exactamente y cuántos
-- de ellos aparecen con notas distintas (ruido en la etiqueta)?
WITH textos AS (
    SELECT language, review_body, count(*) AS veces, count(DISTINCT stars) AS notas_distintas
    FROM reviews
    GROUP BY language, review_body
)
SELECT
    language,
    sum(veces)                                                    AS n_filas,
    count(*) FILTER (WHERE veces > 1)                             AS textos_repetidos,
    sum(veces) FILTER (WHERE veces > 1)                           AS filas_con_texto_repetido,
    round(100.0 * sum(veces) FILTER (WHERE veces > 1) / sum(veces), 2) AS pct_filas_repetidas,
    count(*) FILTER (WHERE veces > 1 AND notas_distintas > 1)     AS textos_con_notas_distintas,
    sum(veces) FILTER (WHERE veces > 1 AND notas_distintas > 1)   AS filas_con_notas_distintas
FROM textos
GROUP BY language
ORDER BY language;
