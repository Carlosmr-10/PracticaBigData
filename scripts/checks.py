"""Comprueba los resultados de results/ por un camino DISTINTO al de las consultas.

Uso:
    uv run scripts/checks.py

Cada comprobación recalcula una cifra del informe de otra forma (otra consulta,
Python en lugar de SQL, totales que tienen que cuadrar) y la compara con el CSV
guardado. Escribe results/comprobaciones.csv y termina con error si alguna falla.
"""

import csv

import duckdb
import pandas as pd

from common import DATABASE_PATH, EXPECTED_ROWS, RAW_DIR, RESULTS_DIR

checks = []


def check(nombre, esperado, obtenido, tolerancia=0.0):
    if isinstance(esperado, (int, float)) and isinstance(obtenido, (int, float)):
        ok = abs(esperado - obtenido) <= tolerancia
    else:
        ok = esperado == obtenido
    checks.append((nombre, esperado, obtenido, "OK" if ok else "FALLO"))
    print(f"{'OK   ' if ok else 'FALLO'} {nombre}: esperado={esperado} obtenido={obtenido}")


def read(name):
    return pd.read_csv(RESULTS_DIR / f"{name}.csv")


def main():
    con = duckdb.connect(str(DATABASE_PATH), read_only=True)
    q = lambda sql: con.execute(sql).fetchall()

    # 1. La tabla tiene exactamente el Parquet original, sin perder ni duplicar filas.
    parquet = (RAW_DIR / "train.parquet").as_posix()
    check("filas tabla = filas Parquet", q(f"SELECT count(*) FROM read_parquet('{parquet}')")[0][0],
          q("SELECT count(*) FROM reviews")[0][0])
    check("filas = 1.200.000 esperadas", EXPECTED_ROWS["train"], q("SELECT count(*) FROM reviews")[0][0])
    check("review_id único", q("SELECT count(*) FROM reviews")[0][0],
          q("SELECT count(DISTINCT review_id) FROM reviews")[0][0])
    check("textos vacíos o NULL", 0,
          q("SELECT count(*) FROM reviews WHERE review_body IS NULL OR trim(review_body) = ''")[0][0])

    # 2. Perfil: todas las celdas idioma x nota tienen 40.000 filas.
    perfil = read("01_perfil_general")
    check("celdas idioma x nota", 30, len(perfil))
    check("celdas con n distinto de 40.000", 0, int((perfil["n"] != 40_000).sum()))

    # 3. Longitud: las medianas recalculadas en Python (len) coinciden con las de DuckDB.
    df = con.execute("SELECT language, stars, review_body FROM reviews").df()
    df["len_py"] = df["review_body"].str.len()
    med_py = df.groupby(["language", "stars"])["len_py"].median()
    longitud = read("02_longitud_por_estrellas").set_index(["language", "stars"])
    diffs = (longitud["mediana_chars"] - med_py).abs()
    check("medianas de longitud SQL vs Python (máx. diferencia)", 0.0, float(diffs.max()))
    check("suma de n en 02 = 1.200.000", 1_200_000, int(longitud["n"].sum()))

    # 4. Exclamación: se recuenta en Python con str.contains en lugar de regexp de DuckDB.
    df["excl_py"] = df["review_body"].str.contains("!", regex=False) | df["review_body"].str.contains("！", regex=False)
    n_excl_py = df.groupby(["language", "stars"])["excl_py"].sum()
    excl = read("03_exclamacion_por_estrellas").set_index(["language", "stars"])
    check("reseñas con exclamación SQL vs Python (máx. diferencia)", 0, int((excl["n_excl"] - n_excl_py).abs().max()))
    check("total con exclamación SQL vs Python", int(n_excl_py.sum()), int(excl["n_excl"].sum()))

    # 5. Duplicados: recontados con pandas (value_counts) en lugar de GROUP BY.
    vc = df.groupby(["language", "review_body"]).size()
    filas_rep_py = vc[vc > 1].groupby(level=0).sum()
    dup = read("07_duplicados").set_index("language")
    check("filas con texto repetido SQL vs Python (máx. diferencia)", 0,
          int((dup["filas_con_texto_repetido"] - filas_rep_py).abs().max()))
    # y cuadran con la columna dup_count de la tabla (tercer camino)
    check("filas repetidas: 07 vs dup_count>1", int(dup["filas_con_texto_repetido"].sum()),
          q("SELECT count(*) FROM reviews WHERE dup_count > 1")[0][0])

    # 6. Robustez: n_limpio = total - repetidas - plantillas no repetidas.
    rob = read("04_robustez_sin_duplicados")
    esperado_limpio = q("SELECT count(*) FROM reviews WHERE NOT (dup_count > 1 OR is_template_zh)")[0][0]
    check("suma n_limpio en 04", esperado_limpio, int(rob["n_limpio"].sum()))

    # 7. Spearman: recalculado con pandas.corr(method='spearman') para todos los pares.
    tasas = (con.execute("""SELECT language, product_category, avg(is_negative::INTEGER) AS tasa
                            FROM reviews GROUP BY ALL HAVING count(*) >= 1000""").df()
             .pivot(index="product_category", columns="language", values="tasa"))
    sp = read("06_consistencia_categorias")
    max_diff = 0.0
    for _, row in sp.iterrows():
        pair = tasas[[row["idioma_a"], row["idioma_b"]]].dropna()
        rho = pair.corr(method="spearman").iloc[0, 1]
        max_diff = max(max_diff, abs(round(rho, 3) - row["spearman"]))
        if len(pair) != row["n_categorias_comunes"]:
            check(f"categorías comunes {row['idioma_a']}-{row['idioma_b']}", len(pair), row["n_categorias_comunes"])
    check("Spearman SQL vs pandas (máx. diferencia)", 0.0, max_diff, tolerancia=0.0015)

    # 8. Categorías: la suma de n de 05 + las categorías pequeñas = 200.000 por idioma.
    cat = read("05_categorias_negativas")
    pequenas = con.execute("""SELECT language, sum(n) AS n FROM (
                                SELECT language, product_category, count(*) AS n FROM reviews GROUP BY ALL
                                HAVING count(*) < 1000) GROUP BY language""").df().set_index("language")["n"]
    total = cat.groupby("language")["n"].sum().add(pequenas, fill_value=0)
    check("categorías (>=1000) + pequeñas = 200.000 por idioma", 0, int((total != 200_000).sum()))

    # 9. Plantilla china: 09 suma lo mismo que is_template_zh.
    plant = read("09_plantilla_zh")
    check("plantilla zh: suma 09 vs columna", q("SELECT count(*) FROM reviews WHERE is_template_zh")[0][0],
          int(plant["n_plantilla"].sum()))

    con.close()
    with (RESULTS_DIR / "comprobaciones.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["comprobacion", "esperado", "obtenido", "estado"])
        w.writerows(checks)
    fallos = sum(1 for c in checks if c[3] != "OK")
    print(f"\n{len(checks) - fallos}/{len(checks)} comprobaciones correctas")
    if fallos:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
