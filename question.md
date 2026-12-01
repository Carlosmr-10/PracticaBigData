# Pregunta de investigación

**¿Se escribe igual una reseña negativa que una positiva en los seis idiomas del dataset? Es decir, ¿cambian con la nota la longitud del texto, el uso de exclamaciones y los productos de los que se queja la gente, y ese patrón es el mismo en alemán, inglés, español, francés, japonés y chino?**

Dataset: `srvmishra832/multilingual-amazon-reviews-6-languages` (split `train`, 1.200.000 reseñas, 200.000 por idioma).

## Por qué esta pregunta y no otra

La pregunta más obvia, «¿en qué país se puntúa mejor?», **no se puede responder con estos datos**: cada idioma tiene exactamente 40.000 reseñas de cada nota (`results/01_perfil_general.csv`), así que la nota media es 3,0 en todos por construcción. Por eso la pregunta compara cómo se escribe **dentro** de cada nota, que es lo que el diseño equilibrado sí permite.

## Subpreguntas

1. **Longitud.** Dentro de cada idioma, ¿qué nota produce las reseñas más largas y cuáles las más cortas? ¿Coincide el patrón entre idiomas?
   → `queries/02_longitud_por_estrellas.sql`
2. **Exclamaciones.** ¿Qué porcentaje de reseñas usa exclamaciones (`!` o `！`) en cada nota? ¿Se concentran en las notas extremas (1 y 5) en todos los idiomas?
   → `queries/03_exclamacion_por_estrellas.sql`
3. **Categorías.** Dentro de cada idioma, ¿qué categorías de producto concentran más reseñas de 1-2 estrellas? ¿Ordenan los idiomas las categorías de forma parecida?
   → `queries/05_categorias_negativas.sql`, `queries/06_consistencia_categorias.sql`
4. **Fiabilidad.** ¿Cuántas reseñas son textos repetidos o plantillas, cuántas veces un mismo texto aparece con notas distintas, y cambian las respuestas 1 y 2 al quitarlas?
   → `queries/07_duplicados.sql`, `queries/08_textos_mas_repetidos.sql`, `queries/09_plantilla_zh.sql`, `queries/04_robustez_sin_duplicados.sql`, `queries/11_comparacion_robustez.sql`

## Qué NO pretende responder

- Si un país es más exigente o más generoso con las notas (el muestreo lo impide).
- Tasas reales de reseñas negativas en Amazon por categoría: el dataset es una muestra equilibrada por nota, no una foto del catálogo.
- Por qué ocurre cada diferencia (cultura, plataforma, traducción…): los datos solo permiten describir.
