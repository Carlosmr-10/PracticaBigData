-- 10_resumen_totales.sql
-- Totales globales que cita el informe (para no sumar a mano filas de otros CSV).
WITH textos AS (
    SELECT language, review_body, count(*) AS veces, count(DISTINCT stars) AS notas
    FROM reviews GROUP BY language, review_body
)
SELECT 'filas_totales'               AS medida, (SELECT count(*) FROM reviews)                         AS valor
UNION ALL SELECT 'filas_con_texto_repetido',   (SELECT sum(veces) FROM textos WHERE veces > 1)
UNION ALL SELECT 'textos_repetidos',           (SELECT count(*) FROM textos WHERE veces > 1)
UNION ALL SELECT 'textos_con_notas_distintas', (SELECT count(*) FROM textos WHERE veces > 1 AND notas > 1)
UNION ALL SELECT 'filas_con_notas_distintas',  (SELECT sum(veces) FROM textos WHERE veces > 1 AND notas > 1)
UNION ALL SELECT 'filas_plantilla_zh',         (SELECT count(*) FROM reviews WHERE is_template_zh)
UNION ALL SELECT 'filas_excluidas_robustez',   (SELECT count(*) FROM reviews WHERE dup_count > 1 OR is_template_zh)
UNION ALL SELECT 'filas_limpias',              (SELECT count(*) FROM reviews WHERE dup_count = 1 AND NOT is_template_zh)
UNION ALL SELECT 'filas_con_exclamacion',      (SELECT count(*) FROM reviews WHERE has_excl)
UNION ALL SELECT 'filas_con_exclamacion_solo_ascii', (SELECT count(*) FROM reviews WHERE has_excl_ascii)
UNION ALL SELECT 'categorias_distintas',       (SELECT count(DISTINCT product_category) FROM reviews)
ORDER BY medida;
