"""Ejecuta cada consulta de queries/ (salvo 00_prepare.sql) y guarda su resultado
en results/<nombre>.csv. Abre la base en SOLO LECTURA.

Uso:
    uv run scripts/run_queries.py

Además escribe results/huellas.csv con el número de filas y un hash SHA-256 de
cada CSV, para que otra persona compruebe que obtiene exactamente lo mismo.
"""

import csv
import hashlib

import duckdb

from common import DATABASE_PATH, QUERIES_DIR, RESULTS_DIR


def main():
    if not DATABASE_PATH.exists():
        raise SystemExit("Falta la base. Ejecuta antes: uv run scripts/prepare.py")
    RESULTS_DIR.mkdir(exist_ok=True)
    huellas = []
    with duckdb.connect(str(DATABASE_PATH), read_only=True) as con:
        modo = con.execute("SELECT modo FROM meta").fetchall()[0][0]
        if modo != "completo":
            print("AVISO: la base es una MUESTRA. No subas estos resultados: repite prepare.py sin --muestra.")
        for sql_file in sorted(QUERIES_DIR.glob("[0-9][0-9]_*.sql")):
            if sql_file.name.startswith("00_"):
                continue
            cursor = con.execute(sql_file.read_text(encoding="utf-8"))
            columns = [d[0] for d in cursor.description]
            rows = cursor.fetchall()
            out = RESULTS_DIR / f"{sql_file.stem}.csv"
            with out.open("w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f, lineterminator="\n")
                writer.writerow(columns)
                writer.writerows(rows)
            digest = hashlib.sha256(out.read_bytes()).hexdigest()[:16]
            huellas.append((out.name, len(rows), digest))
            print(f"OK  {out.name}: {len(rows)} filas")
    with (RESULTS_DIR / "huellas.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["fichero", "filas", "sha256_16"])
        writer.writerows(huellas)


if __name__ == "__main__":
    main()
