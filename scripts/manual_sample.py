"""Exporta muestras pequeñas para revisarlas A MANO (una persona, no la IA).

Uso:
    uv run scripts/manual_sample.py

Genera, con semilla fija:
  - results/muestra_manual_exclamacion.csv: 60 reseñas (10 por idioma, mitad
    marcadas con exclamación y mitad sin ella) para comprobar que has_excl acierta.
  - results/muestra_manual_plantilla_zh.csv: 20 reseñas marcadas como plantilla
    china para comprobar que son spam y no opiniones.
La columna `revision_humana` se rellena a mano (ok / error) y se resume en report.md.
"""

import duckdb

from common import DATABASE_PATH, RESULTS_DIR

SEED = 7


def main():
    con = duckdb.connect(str(DATABASE_PATH), read_only=True)
    con.execute(f"""
        COPY (
            SELECT language, has_excl, stars, review_id, left(review_body, 300) AS texto, '' AS revision_humana
            FROM reviews
            QUALIFY row_number() OVER (PARTITION BY language, has_excl ORDER BY hash(review_id, {SEED})) <= 5
            ORDER BY language, has_excl, review_id
        ) TO '{(RESULTS_DIR / "muestra_manual_exclamacion.csv").as_posix()}' (HEADER, DELIMITER ',')
    """)
    con.execute(f"""
        COPY (
            SELECT stars, review_id, review_body AS texto, '' AS revision_humana
            FROM reviews WHERE is_template_zh
            QUALIFY row_number() OVER (ORDER BY hash(review_id, {SEED})) <= 20
            ORDER BY stars, review_id
        ) TO '{(RESULTS_DIR / "muestra_manual_plantilla_zh.csv").as_posix()}' (HEADER, DELIMITER ',')
    """)
    print("OK  muestras manuales en results/")


if __name__ == "__main__":
    main()
