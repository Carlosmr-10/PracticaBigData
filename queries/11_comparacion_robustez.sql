-- 11_comparacion_robustez.sql
-- Subpregunta 4 (parte 2, resumen): diferencia entre los resultados con todos los
-- datos (02 y 03) y sin duplicados ni plantillas (04), celda a celda.
WITH todo AS (
    SELECT language, stars, median(n_chars) AS mediana, avg(has_excl::INTEGER) AS excl
    FROM reviews GROUP BY language, stars
),
idioma_todo AS (SELECT language, median(n_chars) AS med FROM reviews GROUP BY language),
idioma_limpio AS (SELECT language, median(n_chars) AS med FROM reviews
                  WHERE dup_count = 1 AND NOT is_template_zh GROUP BY language),
limpio AS (
    SELECT language, stars, median(n_chars) AS mediana, avg(has_excl::INTEGER) AS excl
    FROM reviews WHERE dup_count = 1 AND NOT is_template_zh GROUP BY language, stars
)
SELECT
    t.language,
    t.stars,
    round(100.0 * t.mediana / it.med, 1)                         AS indice_todo,
    round(100.0 * l.mediana / il.med, 1)                         AS indice_limpio,
    round(100.0 * l.mediana / il.med - 100.0 * t.mediana / it.med, 1) AS dif_indice,
    round(100.0 * t.excl, 2)                                     AS pct_excl_todo,
    round(100.0 * l.excl, 2)                                     AS pct_excl_limpio,
    round(100.0 * (l.excl - t.excl), 2)                          AS dif_pct_excl
FROM todo t
JOIN limpio l USING (language, stars)
JOIN idioma_todo it USING (language)
JOIN idioma_limpio il USING (language)
ORDER BY t.language, t.stars;
