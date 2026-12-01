# Revisión manual de muestras

Muestras generadas por `uv run scripts/manual_sample.py` (semilla fija 7).

## 1. Detección de exclamaciones (`muestra_manual_exclamacion.csv`, 60 reseñas)

10 por idioma: 5 marcadas `has_excl = true` y 5 `false`. Se leyó cada texto y, además, se comprobó con un script la posición de la primera `!`/`！` en el texto completo de cada fila (la primera redacción de esta tabla tenía dos detalles mal atribuidos que ese cruce corrigió; ver report.md).

| Idioma | Bien marcadas | Observaciones |
|---|---|---|
| de | 10/10 | Una de 1★ es «Wir haben keine Lieferung erhalten !!!!!»: exclamación de queja. |
| en | 10/10 | Una de 3★ usa la `!` para quejarse («I still had to sweep or vacuum!»): la exclamación no indica positividad. |
| es | 10/10 | Ninguna de la muestra usa `¡`; tres son quejas (1★, 2★, 3★). |
| fr | 10/10 | En una (3★) la `!` está en la posición 352, fuera de los 300 caracteres exportados; en el texto completo está. |
| ja | 10/10 | Las 5 `true` usan `！` de ancho completo; con la detección solo ASCII las 5 se habrían perdido. |
| zh | 10/10 | Una de las `true` es la plantilla de spam (su `！` es parte de la opinión que la precede). |

**Resultado: 60/60 bien clasificadas.** La medida detecta el carácter, no la emoción: una reseña de
1★ indignada y una de 5★ entusiasta cuentan igual (es lo que se quiere medir en la subpregunta 2).

## 2. Plantilla china (`muestra_manual_plantilla_zh.csv`, 20 reseñas)

- 20/20 contienen el texto copiado «以前从不去评价，不知道浪费了多少积分，现在知道积分可以换钱…».
- 17/20 son solo plantilla (a veces con «好» o «很好» delante).
- 3/20 llevan antes una opinión breve real: «还好，有点偏软！», «很好，就是觉得不够滋润，不过价格便宜。»,
  «挺好用的，又便宜». Quitar toda la fila pierde esas opiniones; son pocas y se acepta.
- Notas de la muestra: 1×2★, 1×3★, 4×4★, 14×5★. La plantilla aparece con todas las notas.

## Quién hizo la revisión

Esta primera revisión la hizo Claude leyendo los textos (los de ja y zh, apoyándose en su conocimiento
de esos idiomas). **Antes de entregar, Carlos debe repasar al menos los de/en/es/fr** y rellenar la
columna `revision_humana` de los CSV con `ok`/`error`.
