-- 05_categorias_negativas.sql
-- Subpregunta 3 (parte 1): dentro de cada idioma, ¿qué categorías concentran más
-- reseñas de 1-2 estrellas? Solo categorías con n >= 1000 en ese idioma.
-- OJO: el dataset se muestreó equilibrando notas por idioma, no por categoría.
-- pct_negativas describe ESTA muestra, no la tasa real de Amazon (CLAUDE.md, regla 2).
SELECT
    language,
    product_category,
    count(*)                                              AS n,
    count(*) FILTER (WHERE is_negative)                   AS n_negativas,
    round(100.0 * avg(is_negative::INTEGER), 1)           AS pct_negativas,
    rank() OVER (PARTITION BY language ORDER BY avg(is_negative::INTEGER) DESC) AS puesto_en_idioma
FROM reviews
GROUP BY language, product_category
HAVING count(*) >= 1000
ORDER BY language, puesto_en_idioma, product_category;
