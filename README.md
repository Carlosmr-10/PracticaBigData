# Tu analista de Big Data con IA: reseñas de Amazon en 6 idiomas

Práctica del seminario *Big Data con IA* (Juan García Galán y Pablo Vera Martínez).
Autor: **Carlos Michelena Rueda**.

**Pregunta:** ¿se escribe igual una reseña negativa que una positiva en alemán, inglés, español, francés,
japonés y chino? Se analizan la longitud, las exclamaciones, las categorías con más quejas y la fiabilidad
de los textos sobre **1.200.000 reseñas** del dataset de Hugging Face
[`srvmishra832/multilingual-amazon-reviews-6-languages`](https://huggingface.co/datasets/srvmishra832/multilingual-amazon-reviews-6-languages).

- Pregunta y subpreguntas: [`question.md`](question.md)
- Resultados, comprobaciones y errores de la IA: [`report.md`](report.md)

## Requisitos

- [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/).
  uv descarga Python 3.12 y las librerías exactas de `uv.lock`.
- Unos 500 MB libres para los datos (Parquet de 215 MB + base DuckDB de ~160 MB), más el entorno de Python.
- Para usar el MCP: [Claude Code](https://code.claude.com/docs/en/setup).

## Repetir el análisis paso a paso

Desde la raíz del repositorio:

```bash
git clone https://github.com/<tu-usuario>/<este-repositorio>.git
cd <este-repositorio>
uv sync
```

**Todo de una vez** (unos 30 segundos más la descarga):

```bash
uv run scripts/run_all.py
```

**O paso a paso:**

| Paso | Comando | Qué hace |
|---|---|---|
| 1 | `uv run scripts/download.py` | Descarga los 3 Parquet (commit fijo `190acc6`) en `data/raw/` y comprueba el número de filas. |
| 2 | `uv run scripts/prepare.py` | Crea `data/reviews.duckdb` con la tabla `reviews` (split `train`) y las columnas derivadas (`queries/00_prepare.sql`). |
| 3 | `uv run scripts/run_queries.py` | Ejecuta `queries/01…12` en solo lectura y guarda cada resultado en `results/*.csv` y sus huellas en `results/huellas.csv`. |
| 4 | `uv run scripts/manual_sample.py` | Exporta las muestras para revisión manual (`results/muestra_manual_*.csv`). |
| 5 | `uv run scripts/checks.py` | Recalcula cada resultado por otro camino. Tiene que acabar en `16/16 comprobaciones correctas`. |
| 6 | `uv run scripts/check_mcp.py` | Comprueba que el servidor MCP lee la base y rechaza escrituras. |

**Para comprobar que obtienes lo mismo:** compara tu `results/huellas.csv` con el del repositorio
(`git diff results/huellas.csv` no debe mostrar cambios).

**Para probar cambios sin gastar tiempo:** `uv run scripts/prepare.py --muestra 0.02` crea una base con
una muestra estratificada del 2 % (24.000 filas). `checks.py` fallará en las comprobaciones de totales,
que es lo esperado; vuelve a ejecutar `prepare.py` sin `--muestra` antes de guardar resultados.

## MCP (DuckDB en solo lectura)

```bash
cp .mcp.json.example .mcp.json      # en Windows PowerShell: Copy-Item .mcp.json.example .mcp.json
claude
```

`.mcp.json.example` usa `mcp-server-motherduck@1.1.0` con la ruta **relativa** `data/reviews.duckdb`
(Claude Code arranca el servidor en la raíz del proyecto). Este servidor abre los ficheros locales en
**solo lectura por defecto**: no se le pasa `--read-write`. La DuckDB del proyecto (1.5.6) es la misma que
usa el servidor, para que pueda abrir la base. `.mcp.json` está en `.gitignore` por si alguien le añade
rutas propias.

Abre siempre Claude Code en la raíz del repositorio para que cargue `CLAUDE.md` y las Skills.

## Estructura

| Ruta | Contenido |
|---|---|
| `question.md` | Pregunta de investigación y 4 subpreguntas |
| `CLAUDE.md` | 10 reglas de trabajo, cada una con su motivo en los datos |
| `.claude/skills/amazon-reviews-multi-data/` | Skill del dataset: columnas, cifras de referencia, trampas, limitaciones |
| `.claude/skills/comparar-entre-idiomas/` | Skill de método: cómo comparar texto entre idiomas y notas |
| `.mcp.json.example` | Servidor MCP de DuckDB, sin rutas personales |
| `queries/` | `00_prepare.sql` (única que escribe) y `01…12` (análisis) |
| `scripts/` | Descarga, preparación, ejecución, comprobaciones, muestras y prueba del MCP |
| `results/` | CSV de cada consulta, `comprobaciones.csv`, `huellas.csv`, revisión manual y evidencia de errores |
| `report.md` | Informe final |

## Qué no se sube

`data/` (se descarga con el script), `.venv/`, `.mcp.json` y cualquier clave. No hace falta token de
Hugging Face: el dataset es público. Si la descarga avisa por límites, puedes iniciar sesión con
`uv run hf auth login`.
