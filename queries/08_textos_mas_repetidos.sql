-- 08_textos_mas_repetidos.sql
-- Ejemplos para el informe: los 20 textos más repetidos y con qué notas aparecen.
SELECT
    language,
    left(review_body, 70)                         AS texto_inicio,
    count(*)                                      AS veces,
    count(DISTINCT stars)                         AS notas_distintas,
    list(DISTINCT stars ORDER BY stars)::VARCHAR  AS notas
FROM reviews
GROUP BY language, review_body
HAVING count(*) > 1
ORDER BY veces DESC, language, texto_inicio
LIMIT 20;
