-- 02_longitud_por_estrellas.sql
-- Subpregunta 1: ¿cómo cambia la longitud de la reseña con la nota en cada idioma?
-- La longitud se compara DENTRO de cada idioma con un índice:
--   indice = mediana(nota) / mediana(todo el idioma) * 100
-- porque los caracteres no son comparables entre alfabetos (CLAUDE.md, regla 3).
WITH por_idioma AS (
    SELECT language, median(n_chars) AS mediana_idioma, count(*) AS n_idioma
    FROM reviews
    GROUP BY language
)
SELECT
    r.language,
    r.stars,
    count(*)                                            AS n,
    quantile_cont(r.n_chars, 0.25)                      AS p25_chars,
    median(r.n_chars)                                   AS mediana_chars,
    quantile_cont(r.n_chars, 0.75)                      AS p75_chars,
    round(avg(r.n_chars), 1)                            AS media_chars,
    p.mediana_idioma,
    p.n_idioma,
    round(100.0 * median(r.n_chars) / p.mediana_idioma, 1) AS indice_longitud
FROM reviews r
JOIN por_idioma p USING (language)
GROUP BY r.language, r.stars, p.mediana_idioma, p.n_idioma
ORDER BY r.language, r.stars;
