-- 01_perfil_general.sql
-- Responde: ¿cuántas reseñas hay por idioma y nota? Demuestra que el diseño está
-- equilibrado (misma cantidad en cada celda), lo que invalida comparar la nota
-- media entre idiomas o categorías como si fuera un dato del mundo real.
SELECT
    language,
    stars,
    count(*)                                  AS n,
    count(DISTINCT review_id)                 AS n_ids,
    count(DISTINCT product_id)                AS n_productos,
    count(DISTINCT reviewer_id)               AS n_autores
FROM reviews
GROUP BY language, stars
ORDER BY language, stars;
