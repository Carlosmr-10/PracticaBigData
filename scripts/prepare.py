"""Construye data/reviews.duckdb a partir del Parquet descargado.

Uso:
    uv run scripts/prepare.py                 # datos completos (1.200.000 reseñas)
    uv run scripts/prepare.py --muestra 0.02  # muestra aleatoria del 2 % para pruebas

La muestra es estratificada por idioma y nota y usa una semilla fija, así que
dos personas obtienen la misma. Los resultados de results/ salen SIEMPRE de los
datos completos: la muestra solo sirve para construir y depurar.
"""

import argparse

import duckdb

from common import ANALYSIS_SPLIT, DATABASE_PATH, QUERIES_DIR, RAW_DIR, TABLE

SEED = 42


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--muestra", type=float, default=None, help="fracción entre 0 y 1")
    args = parser.parse_args()

    parquet = RAW_DIR / f"{ANALYSIS_SPLIT}.parquet"
    if not parquet.exists():
        raise SystemExit("Falta el Parquet. Ejecuta antes: uv run scripts/download.py")

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    source = parquet.as_posix()
    with duckdb.connect(str(DATABASE_PATH)) as con:
        if args.muestra:
            # Muestra estratificada: la misma fracción en cada (idioma, nota).
            sample_path = (RAW_DIR / "muestra.parquet").as_posix()
            con.execute(f"""
                COPY (
                    SELECT * FROM read_parquet('{source}')
                    QUALIFY row_number() OVER (PARTITION BY language, stars ORDER BY hash(review_id, {SEED}))
                            <= {args.muestra} * count(*) OVER (PARTITION BY language, stars)
                ) TO '{sample_path}' (FORMAT parquet)
            """)
            source = sample_path

        sql = (QUERIES_DIR / "00_prepare.sql").read_text(encoding="utf-8").replace("{source}", source)
        con.execute(sql)
        con.execute("CREATE OR REPLACE TABLE meta AS SELECT ? AS modo, now() AS creado",
                    ["muestra" if args.muestra else "completo"])
        rows = con.execute(f"SELECT count(*) FROM {TABLE}").fetchall()[0][0]
    modo = f"muestra {args.muestra:.0%}" if args.muestra else "datos completos"
    print(f"OK  {DATABASE_PATH.name}: tabla `{TABLE}` con {rows:,} filas ({modo})")


if __name__ == "__main__":
    main()
