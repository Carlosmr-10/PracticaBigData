-- 04_robustez_sin_duplicados.sql
-- Subpregunta 4 (parte 2): ¿cambian las respuestas 1 y 2 si se quitan los textos
-- repetidos y la plantilla de spam china? Se excluye toda fila cuyo texto aparece
-- más de una vez en su idioma (dup_count > 1) o que es plantilla (is_template_zh).
WITH limpio AS (
    SELECT * FROM reviews WHERE dup_count = 1 AND NOT is_template_zh
),
por_idioma AS (
    SELECT language, median(n_chars) AS mediana_idioma FROM limpio GROUP BY language
)
SELECT
    l.language,
    l.stars,
    count(*)                                                 AS n_limpio,
    median(l.n_chars)                                        AS mediana_chars_limpio,
    round(100.0 * median(l.n_chars) / p.mediana_idioma, 1)   AS indice_longitud_limpio,
    round(100.0 * avg(l.has_excl::INTEGER), 2)               AS pct_excl_limpio
FROM limpio l
JOIN por_idioma p USING (language)
GROUP BY l.language, l.stars, p.mediana_idioma
ORDER BY l.language, l.stars;
