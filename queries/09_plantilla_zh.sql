-- 09_plantilla_zh.sql
-- Subpregunta 4 (parte 3): la plantilla china «积分…换钱» (puntos canjeables por
-- dinero), ¿con qué notas aparece? Si fuera opinión genuina no debería repartirse
-- entre 1 y 5 estrellas.
SELECT
    stars,
    count(*)                                         AS n_plantilla,
    count(DISTINCT review_body)                      AS textos_distintos,
    count(DISTINCT reviewer_id)                      AS autores_distintos
FROM reviews
WHERE is_template_zh
GROUP BY stars
ORDER BY stars;
