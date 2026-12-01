-- 00_prepare.sql
-- Crea la tabla `reviews` (una fila por reseña del split train) con columnas
-- derivadas. Es la ÚNICA consulta que escribe; la ejecuta scripts/prepare.py.
-- `{source}` lo sustituye el script por la ruta del Parquet (o de la muestra).

CREATE OR REPLACE TABLE reviews AS
WITH base AS (
    SELECT
        review_id,
        product_id,
        reviewer_id,
        CAST(stars AS INTEGER)            AS stars,
        review_body,
        review_title,
        language,
        product_category
    FROM read_parquet('{source}')
)
SELECT
    *,
    -- length() cuenta caracteres Unicode (code points), igual que len() de Python.
    -- NO es comparable entre idiomas: 1 carácter chino ≈ 1 palabra corta. Ver CLAUDE.md, regla 3.
    length(review_body)                                   AS n_chars,
    -- Exclamación en cualquiera de sus dos formas: ASCII (!) y ancho completo (！, U+FF01),
    -- la que se usa en japonés y chino. Ver CLAUDE.md, regla 4.
    regexp_matches(review_body, '[!！]')                  AS has_excl,
    -- Solo para documentar la trampa: lo que se contaría mirando únicamente el ASCII.
    contains(review_body, '!')                            AS has_excl_ascii,
    -- Cuántas veces aparece exactamente el mismo texto en el mismo idioma.
    count(*) OVER (PARTITION BY language, review_body)    AS dup_count,
    -- Plantilla de spam china («los puntos se pueden cambiar por dinero»). Ver skill del dataset.
    (language = 'zh' AND regexp_matches(review_body, '积分.{0,6}换钱')) AS is_template_zh,
    (stars <= 2)                                          AS is_negative
FROM base;
