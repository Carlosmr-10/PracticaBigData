-- 06_consistencia_categorias.sql
-- Subpregunta 3 (parte 2): ¿ordenan los idiomas las categorías de forma parecida?
-- Correlación de Spearman entre cada par de idiomas: correlación de Pearson de los
-- rangos de pct_negativas, calculados SOLO sobre las categorías que ambos idiomas
-- tienen con n >= 1000. Los empates se resuelven con rango medio.
WITH tasas AS (
    SELECT language, product_category, count(*) AS n, avg(is_negative::INTEGER) AS tasa
    FROM reviews
    GROUP BY language, product_category
    HAVING count(*) >= 1000
),
pares AS (
    SELECT a.language AS idioma_a, b.language AS idioma_b, a.product_category,
           a.tasa AS tasa_a, b.tasa AS tasa_b
    FROM tasas a
    JOIN tasas b ON a.product_category = b.product_category AND a.language < b.language
),
rangos AS (
    -- Rango medio con empates: (primer puesto + último puesto) / 2, y el último
    -- puesto es N + 1 - (puesto contando desde el final).
    SELECT *,
        (rank() OVER w_a_asc + count(*) OVER w + 1 - rank() OVER w_a_desc) / 2.0 AS rango_a,
        (rank() OVER w_b_asc + count(*) OVER w + 1 - rank() OVER w_b_desc) / 2.0 AS rango_b
    FROM pares
    WINDOW
        w        AS (PARTITION BY idioma_a, idioma_b),
        w_a_asc  AS (PARTITION BY idioma_a, idioma_b ORDER BY tasa_a),
        w_a_desc AS (PARTITION BY idioma_a, idioma_b ORDER BY tasa_a DESC),
        w_b_asc  AS (PARTITION BY idioma_a, idioma_b ORDER BY tasa_b),
        w_b_desc AS (PARTITION BY idioma_a, idioma_b ORDER BY tasa_b DESC)
)
SELECT
    idioma_a,
    idioma_b,
    count(*)                                   AS n_categorias_comunes,
    round(corr(rango_a, rango_b), 3)   AS spearman
FROM rangos
GROUP BY idioma_a, idioma_b
ORDER BY idioma_a, idioma_b;
