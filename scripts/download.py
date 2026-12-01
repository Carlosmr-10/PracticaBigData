"""Descarga los ficheros Parquet del dataset en data/raw/.

Uso:
    uv run scripts/download.py

Se puede repetir: lo ya descargado no se vuelve a bajar. Al terminar comprueba
que cada fichero tiene el número de filas esperado.
"""

import shutil

import duckdb
from huggingface_hub import hf_hub_download

from common import EXPECTED_ROWS, RAW_DIR, REPO_ID, REVISION, SPLITS


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for split, remote_path in SPLITS.items():
        target = RAW_DIR / f"{split}.parquet"
        if not target.exists():
            print(f"Descargando {split}...")
            cached = hf_hub_download(
                repo_id=REPO_ID,
                filename=remote_path,
                repo_type="dataset",
                revision=REVISION,
            )
            shutil.copyfile(cached, target)
        rows = duckdb.sql(f"SELECT count(*) FROM read_parquet('{target.as_posix()}')").fetchall()[0][0]
        expected = EXPECTED_ROWS[split]
        if rows != expected:
            raise SystemExit(f"ERROR: {split} tiene {rows:,} filas y se esperaban {expected:,}. Borra {target} y repite.")
        print(f"OK  {split}: {rows:,} filas")


if __name__ == "__main__":
    main()
