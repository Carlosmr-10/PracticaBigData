# Proyecto: cómo cambia la forma de escribir reseñas de Amazon con la nota, en 6 idiomas

## Contexto
- Pregunta y subpreguntas: `question.md`. Informe: `report.md`.
- Datos: `data/reviews.duckdb`, tabla `reviews` (1.200.000 filas, una por reseña). Se crea con
  `uv run scripts/download.py` y `uv run scripts/prepare.py`. La carpeta `data/` no se sube a Git.
- Columnas originales: `review_id`, `product_id`, `reviewer_id`, `stars` (1-5), `review_body`,
  `review_title`, `language` (`de`, `en`, `es`, `fr`, `ja`, `zh`), `product_category` (31 valores).
- Columnas derivadas (`queries/00_prepare.sql`): `n_chars`, `has_excl`, `has_excl_ascii`,
  `dup_count`, `is_template_zh`, `is_negative`.
- Skills: `amazon-reviews-multi-data` (el dataset) y `comparar-entre-idiomas` (el método).
- Entorno: `uv run ...` desde la raíz. DuckDB **1.5.6**, la misma que el servidor MCP. No instales paquetes sin añadirlos a `pyproject.toml`.

## Reglas de trabajo (síguelas siempre)

1. **Usa solo el split `train`.**
   Motivo: `validation` y `test` (30.000 filas cada uno) son del mismo origen; mezclarlos rompe el
   equilibrio de 40.000 por celda y nadie podría cuadrar los totales con el informe.

2. **Nunca compares la nota media (ni el % de negativas global) entre idiomas.**
   Motivo: cada idioma tiene exactamente 40.000 reseñas de cada nota (`results/01_perfil_general.csv`).
   La media es 3,0 en todos por diseño del muestreo. Los porcentajes por categoría solo valen para
   comparar categorías *dentro* de un idioma, y siempre con el aviso de que no son tasas reales de Amazon.

3. **No compares longitudes en caracteres entre idiomas; compáralas dentro de cada idioma (índice = mediana de la nota / mediana del idioma × 100).**
   Motivo: la mediana es 37 caracteres en chino y 157 en alemán, pero un carácter chino equivale a una
   palabra. Decir «los chinos escriben 4 veces menos» sería un artefacto del alfabeto.

4. **Para buscar signos de puntuación incluye siempre la forma de ancho completo (`！` U+FF01, `？` U+FF1F, `。`).**
   Motivo: buscando solo `!` el japonés pasa de 11,4 % a 0,5 % de reseñas con exclamación y el chino de
   17,3 % a 0,6 % (`has_excl` frente a `has_excl_ascii` en `results/03_exclamacion_por_estrellas.csv`).

5. **Cuenta reseñas, no textos: hay 13.101 filas con texto repetido y 874 plantillas de spam en chino.**
   Motivo: frases como «Bon rapport qualité prix» aparecen hasta 134 veces, y la plantilla china
   «积分可以换钱» (los puntos se cambian por dinero) aparece con las cinco notas. Toda conclusión de las
   subpreguntas 1-2 se repite sin ellos (`queries/04_robustez_sin_duplicados.sql`) y se dice cuánto cambia.

6. **Con cada cifra da su n y el fichero de `results/` del que sale.**
   Motivo: el enunciado exige que cada número del informe se pueda rastrear. Si una cifra no está en
   un CSV de `results/`, primero se crea la consulta en `queries/` y después se cita.

7. **Usa medianas (con p25 y p75) para longitudes, no medias.**
   Motivo: la longitud tiene cola larga (máximo 3.908 caracteres en inglés frente a una mediana de 125);
   la media se desplaza por unos pocos textos enormes.

8. **Categorías con menos de 1.000 reseñas en un idioma no entran en rankings ni correlaciones.**
   Motivo: hay categorías con muy pocas filas en algunos idiomas y no todas existen en los seis
   (de y en tienen 31, el resto 30). Con n = 1.000 y una tasa cercana al 40 %, el error estándar es de
   unos 1,6 puntos: diferencias menores de ~3 puntos entre categorías no se interpretan.

9. **Abre la base en solo lectura; solo `scripts/prepare.py` escribe.**
   Motivo: el análisis tiene que poder repetirse desde el Parquet. Una tabla modificada a mano en
   medio de una sesión haría que `results/` no se pudiera reproducir.

10. **No inventes explicaciones culturales.**
    Motivo: los datos dicen *qué* cambia, no *por qué*. Ejemplo real: el español usa muchas menos
    exclamaciones (3,9 %) que el resto; no sabemos si es la plataforma, el preprocesado del dataset o
    los usuarios. Se dice que no se sabe.

## Flujo
1. Mientras se construye algo nuevo: `uv run scripts/prepare.py --muestra 0.02` (24.000 filas).
2. Consulta final → `queries/NN_nombre.sql` con comentario de qué subpregunta responde y `ORDER BY` completo.
3. Base completa: `uv run scripts/prepare.py`, `uv run scripts/run_queries.py`.
4. `uv run scripts/checks.py` tiene que acabar en «N/N comprobaciones correctas» antes de tocar `report.md`.
5. Si algo falla o la IA se equivoca, se apunta en la sección «Errores de la IA» de `report.md`.

## Formato de respuesta
- Primero la respuesta en 2-3 líneas con n; después la tabla; después las limitaciones.
- Termina con «Qué no sé / qué conviene verificar».
