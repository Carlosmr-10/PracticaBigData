# Informe: ¿se escribe igual una reseña negativa que una positiva en seis idiomas?

**Autor:** Carlos Michelena Rueda · **Dataset:** `srvmishra832/multilingual-amazon-reviews-6-languages`
(split `train`, commit `190acc6`) · **n total = 1.200.000 reseñas**, 200.000 por idioma, 40.000 por
idioma y nota (`results/01_perfil_general.csv`).

Cada cifra lleva su n y el fichero de `results/` del que sale. Todas se regeneran con
`uv run scripts/run_all.py` (ver README).

## Resumen

- **Longitud:** en 5 de 6 idiomas las reseñas más largas son las de **2★** y en 5 de 6 las más cortas son
  las de **5★**. El chino invierte el máximo (cuanto peor la nota, más largo el texto: 1★ la más larga) y el
  japonés el mínimo (1★ la más corta).
- **Exclamaciones:** en 5 de 6 idiomas se concentran en las **notas extremas** (1★ y 5★) y son mínimas en
  el centro. El japonés es la excepción: aumentan con la nota a partir de 2★.
- **Categorías:** `wireless` (accesorios de móvil) está entre las 4 categorías con más reseñas negativas
  en los seis idiomas; libros y libros electrónicos están entre las menos negativas en los cuatro idiomas
  europeos. Los idiomas europeos ordenan las categorías de forma parecida (Spearman 0,60-0,88); el chino
  se parece poco al resto (0,26-0,66).
- **Fiabilidad:** el 1,09 % de las filas son textos repetidos y hay 874 plantillas de spam en chino que
  aparecen con las cinco notas. Quitarlos cambia el índice de longitud como mucho 0,9 puntos y el % de
  exclamaciones como mucho 0,81 puntos: **ninguna conclusión cambia**.

## Antes de nada: lo que estos datos no permiten

Cada idioma tiene exactamente 40.000 reseñas de cada nota (30 de 30 celdas,
`results/01_perfil_general.csv`). La nota media es 3,0 en todos los idiomas por diseño del muestreo,
así que **no se puede decir qué país puntúa mejor o peor**. Esa fue, de hecho, la primera idea de
pregunta y hubo que descartarla (ver «Errores de la IA»). Todo el análisis compara cómo se escribe
*dentro* de cada nota y de cada idioma.

## Subpregunta 1: longitud según la nota

Índice = mediana de caracteres de la nota / mediana del idioma × 100. Cada celda tiene n = 40.000.
Fuente: `results/02_longitud_por_estrellas.csv`.

| Idioma | Mediana del idioma (n = 200.000) | 1★ | 2★ | 3★ | 4★ | 5★ |
|---|---|---|---|---|---|---|
| de | 157 | 97,5 | **115,9** | 106,4 | 97,5 | *87,3* |
| en | 125 | 98,4 | **112,0** | 105,6 | 103,2 | *84,0* |
| es | 120 | 100,8 | **109,2** | 102,5 | 96,7 | *91,7* |
| fr | 126 | 99,2 | **110,3** | 105,6 | 96,0 | *92,1* |
| ja | 73 | *93,2* | **105,5** | 97,3 | 100,0 | 101,4 |
| zh | 37 | **113,5** | 105,4 | 100,0 | 94,6 | *89,2* |

(**negrita** = máximo del idioma, *cursiva* = mínimo)

- En de, en, es y fr el patrón es igual: 2★ la más larga, 5★ la más corta. En alemán, por ejemplo, la
  mediana pasa de 182 caracteres (2★) a 137 (5★), con n = 40.000 cada una.
- El japonés coincide en que 2★ es la más larga, pero la más corta es 1★ (índice 93,2) y la de 5★
  está por encima de la media del idioma (101,4).
- El chino es monótono: de 113,5 (1★) a 89,2 (5★).
- **Matiz importante:** los rangos intercuartílicos se solapan mucho (alemán 2★: p25-p75 = 117-301;
  5★: 67-223). Es un desplazamiento de la distribución, no dos grupos separados: hay reseñas de 5★ muy
  largas y de 2★ muy cortas.

## Subpregunta 2: exclamaciones según la nota

% de reseñas con al menos una `!` o `！`. n = 40.000 por celda. Fuente:
`results/03_exclamacion_por_estrellas.csv`; totales por idioma en `results/12_resumen_por_idioma.csv`.

| Idioma | Total (n = 200.000) | 1★ | 2★ | 3★ | 4★ | 5★ |
|---|---|---|---|---|---|---|
| de | 17,94 | **26,10** | 15,28 | *11,65* | 13,94 | 22,75 |
| en | 16,09 | 16,81 | 9,27 | *8,30* | 15,20 | **30,89** |
| es | 3,88 | 5,10 | 2,35 | *2,09* | 3,04 | **6,81** |
| fr | 16,85 | **23,60** | 16,09 | *12,74* | 12,93 | 18,93 |
| ja | 11,36 | 9,34 | *6,98* | 7,82 | 12,01 | **20,65** |
| zh | 17,32 | **27,42** | 16,74 | 12,10 | *11,50* | 18,82 |

- **Forma de U en 5 de 6 idiomas:** en de, en, es, fr y zh las dos notas extremas superan a las tres
  centrales. El extremo que pesa más cambia: el enfado (1★) en de, fr y zh; el entusiasmo (5★) en en y es.
- **Japonés:** no hay U. La exclamación casi se triplica de 2★ (6,98 %) a 5★ (20,65 %), y 4★ (12,01 %)
  supera a 1★ (9,34 %).
- **La trampa del ancho completo:** contando solo `!`, el japonés tendría un 0,52 % de reseñas con
  exclamación (1.049 de 200.000) en vez del 11,36 % (22.723), y el chino un 0,64 % (1.271) en vez del
  17,32 % (34.631) (`results/12_resumen_por_idioma.csv`). La conclusión sería que en Asia casi nadie usa
  exclamaciones, y sería falsa.
- **Español:** usa muchas menos exclamaciones en todas las notas (3,88 % en total). No hemos encontrado la
  causa (ver Limitaciones), pero la forma en U se mantiene.

## Subpregunta 3: categorías con más reseñas negativas

% de reseñas de 1-2★ dentro de cada categoría con n ≥ 1.000 en ese idioma (22 a 30 categorías por
idioma). Fuente: `results/05_categorias_negativas.csv`. **Estos % describen la muestra**, que está
equilibrada por idioma y nota, no por categoría: no son la tasa real de quejas en Amazon.

| Idioma | 1.ª | 2.ª | 3.ª |
|---|---|---|---|
| de | wireless 47,9 % (n = 19.964) | electronics 44,1 % (7.114) | digital_video_download 43,9 % (2.970) |
| en | wireless 49,7 % (15.717) | grocery 46,5 % (4.730) | electronics 45,1 % (6.186) |
| es | lawn_and_garden 47,3 % (4.237) | wireless 46,2 % (25.886) | electronics 44,2 % (10.385) |
| fr | wireless 46,3 % (26.206) | lawn_and_garden 44,6 % (5.474) | beauty 43,2 % (8.227) |
| ja | digital_video_download 51,3 % (2.506) | video_games 50,3 % (2.559) | wireless 48,4 % (16.333) |
| zh | grocery 49,2 % (7.425) | watch 47,6 % (3.133) | automotive 47,2 % (2.645) |

- `wireless` está entre las 3 primeras en cinco idiomas y es la 4.ª en chino (46,2 %, n = 6.432).
- Libros (`book`) y libros electrónicos (`digital_ebook_purchase`) son las dos categorías **menos**
  negativas en de, en, es y fr (por ejemplo, ebooks en inglés: 16,5 %, n = 6.749). En japonés y chino
  quedan en la mitad baja, pero no al final (zh `book`: puesto 17 de 22, 39,2 %, n = 63.058).
- Las diferencias entre las tres primeras de cada idioma son a veces de 1-3 puntos, del orden del error
  de muestreo (CLAUDE.md, regla 8): el orden exacto dentro del podio no es fiable; la pertenencia sí.

**¿Ordenan los idiomas las categorías igual?** Correlación de Spearman entre los % de negativas de las
categorías comunes (21 a 30 según el par). Fuente: `results/06_consistencia_categorias.csv`.

| | en | es | fr | ja | zh |
|---|---|---|---|---|---|
| **de** | 0,800 | 0,748 | 0,846 | 0,730 | 0,442 |
| **en** | | 0,597 | 0,724 | 0,681 | 0,655 |
| **es** | | | 0,882 | 0,420 | 0,259 |
| **fr** | | | | 0,529 | 0,347 |
| **ja** | | | | | 0,288 |

Los cuatro idiomas europeos se parecen entre sí (0,60-0,88; el par más parecido es es-fr). El chino se
parece poco al resto (0,26-0,66) y el japonés queda en medio. Con 21-30 categorías por par, diferencias de
una o dos décimas entre coeficientes no son significativas; el contraste europeos frente a chino sí es
claro.

## Subpregunta 4: textos repetidos, spam y robustez

Fuentes: `results/07_duplicados.csv`, `results/08_textos_mas_repetidos.csv`, `results/09_plantilla_zh.csv`,
`results/10_resumen_totales.csv`, `results/11_comparacion_robustez.csv`.

- **13.101 filas** (1,09 % de 1.200.000) tienen un texto que aparece exactamente igual más de una vez en
  su idioma; corresponden a 4.261 textos distintos. El chino es el más afectado (5.657 filas, 2,83 %) y el
  japonés el que menos (396 filas, 0,20 %).
- **Ruido en la etiqueta:** 1.329 de esos textos (5.890 filas) aparecen con notas distintas. Ejemplos:
  «Bon rapport qualité prix» (134 veces, con notas de 1 a 5) y «Buena relación calidad precio» (106 veces,
  de 2 a 5). Un mismo texto no puede ser a la vez de 1★ y de 5★ si la nota describiera el texto: la nota
  es del producto, y el texto a veces no aporta información.
- **Spam chino:** 874 reseñas con una plantilla que, traducida, dice «antes no reseñaba; ahora sé que los
  puntos se cambian por dinero, así que copio este texto en todas partes». Aparece con todas las notas:
  437 con 5★, 227 con 4★, 131 con 3★, 71 con 2★ y 8 con 1★. La versión más repetida aparece 198 veces.
- **Robustez:** al quitar las 13.239 filas repetidas o de plantilla (quedan 1.186.761), el índice de
  longitud cambia como mucho **0,9 puntos** y el % de exclamaciones como mucho **0,81 puntos** (chino,
  5★: de 18,82 % a 18,01 %). En los seis idiomas, la nota con el valor máximo y la del mínimo siguen siendo las
  mismas, tanto en longitud como en exclamaciones, (`results/04_robustez_sin_duplicados.csv`). Las conclusiones 1 y 2 no dependen de los duplicados.

## Cómo se ha comprobado cada resultado

`uv run scripts/checks.py` recalcula las cifras por un camino distinto y guarda el resultado en
`results/comprobaciones.csv` (**16/16 correctas**).

| Resultado | Comprobación independiente |
|---|---|
| Carga de datos | Filas de la tabla = filas del Parquet = 1.200.000; `review_id` único; 0 textos vacíos o NULL. |
| Diseño equilibrado | Las 30 celdas idioma × nota tienen 40.000 filas. |
| Subpregunta 1 | Las 30 medianas se recalculan en Python (`str.len()` + `groupby().median()`): diferencia máxima 0. |
| Subpregunta 2 | Exclamaciones recontadas con `str.contains` de pandas en vez de `regexp_matches`: 166.888 en ambos, 0 de diferencia por celda. Revisión manual de 60 reseñas: 60/60 bien (`results/revision_muestras.md`). |
| Subpregunta 3 | Spearman recalculado con `pandas.corr(method='spearman')` para los 15 pares: diferencia 0. Los n de categorías grandes + pequeñas suman 200.000 por idioma. |
| Subpregunta 4 | Filas repetidas recontadas de tres formas (GROUP BY, pandas, columna `dup_count`): 13.101 en las tres. Plantilla: la suma de 09 coincide con `is_template_zh` (874); revisión manual de 20 plantillas (`results/revision_muestras.md`). |
| MCP | `uv run scripts/check_mcp.py`: el servidor lee 1.200.000 filas y rechaza un `DELETE` (`results/mcp_solo_lectura.txt`). |
| Reproducibilidad | `results/huellas.csv` guarda el SHA-256 de cada CSV. Se clonó el repositorio en una carpeta vacía, se ejecutó `run_all.py` desde cero y se obtuvieron las mismas huellas. |

## Errores de la IA y qué se cambió

1. **Pregunta imposible.** Antes de mirar los datos, Claude propuso como pregunta «si la nota media
   varía entre países». El primer perfil (`01_perfil_general`) mostró 40.000 reseñas en cada celda: la
   media es 3,0 en todos los idiomas por construcción. *Cómo se detectó:* contando filas por idioma y nota
   antes de analizar nada. *Qué se cambió:* la pregunta pasó a comparar dentro de cada nota; se añadió la
   regla 2 de `CLAUDE.md` y el primer paso del método de la skill `comparar-entre-idiomas`.
2. **Fórmula de Spearman mal escrita.** La primera versión de `06_consistencia_categorias.sql` calculaba
   el rango medio como `(rank asc + rank desc) / 2`, que sin empates vale siempre (N+1)/2: una constante.
   *Cómo se detectó:* al releer la consulta antes de ejecutarla con los datos completos; ejecutada, daba
   `NaN` en los 15 pares (`results/evidencia_errores/06_spearman_formula_erronea.csv`). *Qué se cambió:*
   fórmula correcta `(rank asc + N + 1 − rank desc) / 2`, comprobación con pandas en `checks.py` y aviso
   en la skill de método para que no vuelva a pasar.
3. **Revisión manual mal atribuida.** En la primera redacción de `results/revision_muestras.md`, Claude
   atribuyó a una reseña alemana una exclamación que estaba en una francesa y afirmó que una española
   usaba `¡`, cosa que no ocurría. *Cómo se detectó:* cruzando cada fila con un script que busca la
   posición de la `!`/`！` en el texto completo. *Qué se cambió:* la tabla se rehízo desde ese cruce. Por
   eso la revisión de muestras debe repetirla una persona (ver Limitaciones).
4. **Versión de DuckDB distinta.** Durante la exploración Claude usó una DuckDB 2.0 del sistema en vez de
   la 1.5.6 del proyecto, y el código falló (`fetchone()` sobre una relación, `QUALIFY` con
   `GROUP BY ALL`). *Qué se cambió:* todo se ejecuta con `uv run` (fijado en `pyproject.toml`/`uv.lock`),
   como dice el apartado de entorno de `CLAUDE.md`.
5. **Trampa evitada a tiempo (no llegó a ser error).** La detección ingenua de exclamaciones (`LIKE '%!%'`)
   habría dado que el japonés y el chino casi no las usan. Se evitó porque se comparó explícitamente con
   `！` en la exploración; ahora la tabla guarda ambas columnas (`has_excl`, `has_excl_ascii`) y la regla 4
   lo exige.

## Limitaciones

- **Muestra equilibrada por nota.** No refleja la distribución real de notas de Amazon y los % por
  categoría dependen de ese muestreo. Las comparaciones entre categorías son *dentro* de cada idioma.
- **Longitud en caracteres.** Solo es comparable dentro de un idioma. No se han contado palabras (el chino
  y el japonés no separan palabras con espacios y haría falta un segmentador).
- **Exclamación ≠ emoción.** Se mide la presencia del carácter, no si expresa enfado o alegría.
- **Español con pocas exclamaciones.** 3,88 % frente a 11-18 % en el resto. Puede deberse al preprocesado
  de la copia del dataset, al mercado o a otra cosa: no se sabe y no se da explicación.
- **Duplicados solo exactos.** «Bon rapport qualité prix» y «bon rapport qualité prix» cuentan como textos
  distintos; con normalización (minúsculas, puntuación) habría más repetidos. La plantilla china se
  detecta con un solo patrón: puede haber otros tipos de spam.
- **Pocas categorías para Spearman** (21-30 por par) y sin intervalo de confianza calculado: se interpreta
  solo el contraste grande (europeos frente a chino).
- **Fuente secundaria.** Copia en Hugging Face del *Multilingual Amazon Reviews Corpus* sin ficha que
  explique cómo se hizo. La ficha dice `ch` para chino y los datos usan `zh`.
- **Revisión manual hecha por la IA.** La primera revisión de muestras la hizo Claude, y ya se equivocó
  dos veces (error 3). Debe repetirla una persona antes de dar el resultado por cerrado.

## Qué no sé / qué conviene verificar

- Por qué el español tiene tan pocas exclamaciones: habría que compararlo con otra fuente de reseñas en
  español.
- Si el patrón «2★ es la más larga» se mantiene contando palabras en lugar de caracteres.
- Si el chino se diferencia por el idioma o por la composición de categorías (un 31,5 % son libros).
