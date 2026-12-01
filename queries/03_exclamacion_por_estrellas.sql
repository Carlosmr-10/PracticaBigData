-- 03_exclamacion_por_estrellas.sql
-- Subpregunta 2: ¿qué parte de las reseñas usa exclamaciones según la nota y el idioma?
-- has_excl cuenta '!' y '！'; has_excl_ascii solo '!' y se guarda para mostrar
-- cuánto se infravaloraría japonés y chino con la detección ingenua.
SELECT
    language,
    stars,
    count(*)                                              AS n,
    count(*) FILTER (WHERE has_excl)                      AS n_excl,
    round(100.0 * avg(has_excl::INTEGER), 2)              AS pct_excl,
    count(*) FILTER (WHERE has_excl_ascii)                AS n_excl_solo_ascii,
    round(100.0 * avg(has_excl_ascii::INTEGER), 2)        AS pct_excl_solo_ascii
FROM reviews
GROUP BY language, stars
ORDER BY language, stars;
