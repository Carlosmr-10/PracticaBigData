---
name: comparar-entre-idiomas
description: Método para comparar una característica del texto (longitud, puntuación, palabras, categorías) entre grupos de reseñas en idiomas distintos sin sacar conclusiones falsas por alfabeto, tamaño de grupo, duplicados o diseño muestral. Úsala cuando haya que decir «en el idioma X pasa más/menos que en Y» o «con la nota N pasa más que con M».
---

# Comparar reseñas entre idiomas y notas

## Método (en este orden)
1. **Comprueba el diseño antes de comparar.** Cuenta filas por grupo (`GROUP BY language, stars`).
   Si los grupos están fijados por muestreo (aquí, 40.000 por celda), el tamaño de grupo y las medias
   de la variable de muestreo NO son resultados.
2. **Define la medida para que signifique lo mismo en todos los idiomas.**
   - Puntuación: lista todas las formas (`[!！]`, `[?？]`, `[.。]`) y compara la detección completa con
     la ingenua: si cambian mucho en algún idioma, la ingenua estaba mal.
   - Palabras clave: una lista por idioma, revisada por alguien que lo lea; nunca traduzcas una
     palabra y supongas que se usa igual.
3. **Normaliza dentro de cada idioma.** Para magnitudes que dependen del alfabeto (longitud) usa un
   índice: `100 * medida(grupo) / medida(idioma)`. Compara la *forma* del patrón entre idiomas
   (qué nota es la máxima, si sube o baja), no los valores absolutos.
4. **Usa medianas y cuantiles** (`median`, `quantile_cont(x, 0.25)`, `0.75`) con `count(*)` al lado.
5. **Rankings entre idiomas con correlación de rangos (Spearman)**, calculada solo sobre los elementos
   que existen en ambos idiomas con n suficiente. En SQL: rango medio con empates
   `(rank() OVER asc + count(*) OVER () + 1 - rank() OVER desc) / 2` y `corr()` de los rangos.
   **Cuidado:** `(rank asc + rank desc) / 2` es constante (N+1)/2 sin empates y da `NaN`.
6. **Prueba de robustez obligatoria:** repite el cálculo quitando duplicados exactos (`dup_count > 1`)
   y plantillas (`is_template_zh`), y publica la diferencia máxima celda a celda.
7. **Verifica por otro camino**: recalcula al menos una tabla en Python (pandas) a partir de las filas,
   no del resultado SQL. Ver `scripts/checks.py`.

## Cómo redactar el resultado
- «En 5 de los 6 idiomas, las reseñas de 2★ son las más largas (índice 105-116, n = 40.000 cada celda)».
- Di cuántos idiomas siguen el patrón y cuál no.
- Si dos celdas difieren menos que el ruido (p. ej. menos de 3 puntos de índice con rangos
  intercuartílicos que se solapan mucho), di que «son parecidas», no que una es mayor.
- No expliques las diferencias con «la cultura de X» salvo que tengas un dato que lo respalde.

## Comprobación antes de dar una cifra
- ¿La n está en la tabla? ¿Sale de un CSV de `results/`?
- ¿La medida es igual de válida en los seis idiomas (alfabeto, puntuación)?
- ¿Cambia el resultado sin duplicados ni plantillas?
- ¿He descrito un efecto del muestreo como si fuera del mundo real?
