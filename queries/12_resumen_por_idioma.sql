-- 12_resumen_por_idioma.sql
-- Una fila por idioma con los totales que cita el informe: longitud mediana del
-- idioma y % de reseñas con exclamación (completa y solo ASCII).
-- Recordatorio: estas cifras NO se comparan entre idiomas como «quién escribe más»
-- (CLAUDE.md, reglas 3 y 10); sirven de referencia y para mostrar la trampa del ASCII.
SELECT
    language,
    count(*)                                         AS n,
    median(n_chars)                                  AS mediana_chars,
    count(*) FILTER (WHERE has_excl)                 AS n_excl,
    round(100.0 * avg(has_excl::INTEGER), 2)         AS pct_excl,
    count(*) FILTER (WHERE has_excl_ascii)           AS n_excl_solo_ascii,
    round(100.0 * avg(has_excl_ascii::INTEGER), 2)   AS pct_excl_solo_ascii,
    count(DISTINCT product_category)                 AS n_categorias
FROM reviews
GROUP BY language
ORDER BY language;
