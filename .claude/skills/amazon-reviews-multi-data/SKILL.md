---
name: amazon-reviews-multi-data
description: Conocimiento del dataset de reseñas de Amazon en 6 idiomas (srvmishra832/multilingual-amazon-reviews-6-languages, tabla reviews): columnas, diseño equilibrado de notas, textos repetidos, spam chino, puntuación de ancho completo y limitaciones. Úsala siempre que la pregunta trate de notas, idiomas, categorías, longitud o texto de las reseñas.
---

# Dataset: reseñas de Amazon en 6 idiomas

Una fila = una reseña. Tabla `reviews` en `data/reviews.duckdb`, clave `review_id`.
Origen: Hugging Face `srvmishra832/multilingual-amazon-reviews-6-languages`, commit `190acc6`.
Por su estructura (ids, columnas, 200.000 por idioma) es una copia del *Multilingual Amazon Reviews
Corpus* (Keung et al., 2020), cuya distribución oficial se retiró. La ficha no explica cómo se hizo la
copia ni si se modificó algo: trátalo como fuente secundaria.

## Cifras de referencia (comprobadas sobre los datos reales, split train)
| Dato | Valor | Fichero |
|---|---|---|
| Reseñas | 1.200.000 | `results/10_resumen_totales.csv` |
| Por idioma | 200.000 (de, en, es, fr, ja, zh) | `results/07_duplicados.csv` |
| Por idioma y nota | **40.000 exactas en las 30 celdas** | `results/01_perfil_general.csv` |
| Categorías | 31 (de y en: 31; es, fr, ja, zh: 30) | `results/10_resumen_totales.csv` |
| Filas con texto repetido en su idioma | 13.101 (4.261 textos) | `results/10_resumen_totales.csv` |
| Filas de textos repetidos con notas distintas | 5.890 (1.329 textos) | `results/10_resumen_totales.csv` |
| Plantilla china «积分…换钱» | 874 filas | `results/09_plantilla_zh.csv` |
| NULL o textos vacíos | 0 | `results/comprobaciones.csv` |

Si un cálculo tuyo contradice esta tabla, revisa el cálculo antes de seguir.

## Columnas
- `stars`: 1-5, entero. Siempre presente.
- `review_body`: texto. Longitud mínima 11-16 caracteres según idioma (el corpus original filtró los
  textos muy cortos), máxima 3.908.
- `review_title`: título, también siempre presente.
- `language`: `de`, `en`, `es`, `fr`, `ja`, `zh`. **La ficha de Hugging Face dice `ch` para chino;
  en los datos es `zh`.** Filtra siempre por `zh`.
- `product_category`: 31 categorías en inglés (`home`, `wireless`, `book`...). El reparto cambia mucho
  entre idiomas: `book` es el 31,5 % del chino (63.058) y menos del 5 % del japonés (5.591).
- `reviewer_id`, `product_id`: anonimizados con prefijo de idioma (`reviewer_de_…`): **no se pueden
  cruzar entre idiomas**.
- No hay fechas, ni precios, ni votos de utilidad, ni país de envío.

## Trampas conocidas
1. **Diseño equilibrado.** 40.000 reseñas por idioma y nota: la nota media es 3,0 en todos los idiomas
   por construcción. No digas «en Japón se puntúa peor». Los % de negativas por categoría describen la
   muestra, no Amazon.
2. **Caracteres no comparables entre alfabetos.** Mediana: de 157, fr 126, en 125, es 120, ja 73,
   zh 37. Compara longitudes solo dentro de cada idioma.
3. **Puntuación de ancho completo.** En ja y zh la exclamación es casi siempre `！` (U+FF01), no `!`.
   `LIKE '%!%'` deja al japonés con un 0,5 % de exclamaciones cuando tiene un 11,4 %.
4. **Textos repetidos.** Frases genéricas («Conforme à la description» ×137, «Bon rapport qualité
   prix» ×134, «Buena relación calidad precio» ×106) aparecen con notas de 2 a 5. El chino tiene
   la mayor proporción: 2,83 % de sus filas.
5. **Spam chino.** Una plantilla que dice, traducida, «antes no reseñaba; ahora sé que los puntos se
   cambian por dinero, así que copio este texto en todas partes». 874 filas, con las cinco notas
   (437 con 5★ y 8 con 1★). Detéctala con `regexp_matches(review_body, '积分.{0,6}换钱')`. A veces va
   precedida de una opinión real corta («还好，有点偏软！»).
6. **Español con pocas exclamaciones.** 3,9 % frente a 11-18 % en el resto. No se ha encontrado la
   causa (no parece que se quitaran los `!`: aparecen `¡…!` normales). Trátalo como limitación.
7. **`length()` de DuckDB cuenta code points**, igual que `len()` en Python. Un emoji con tono de piel
   cuenta 2. Para estas medianas el efecto es despreciable, pero no uses `strlen()` (bytes): un
   carácter chino ocupa 3 bytes.

## Limitaciones que deben aparecer en cualquier conclusión
- Muestra equilibrada por nota: no representa la distribución real de notas en Amazon.
- Solo seis mercados y sin fechas en los datos (según el artículo original, reseñas de 2015-2019; no comprobable aquí).
- Sin información de autor más allá de un id: no se puede controlar por persona entre idiomas.
