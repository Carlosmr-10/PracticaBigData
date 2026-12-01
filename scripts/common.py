"""Ajustes compartidos por todos los scripts del proyecto.

Todas las rutas son relativas a la raíz del repositorio: nada depende del
ordenador de quien lo ejecuta.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
DATABASE_PATH = DATA_DIR / "reviews.duckdb"
QUERIES_DIR = ROOT / "queries"
RESULTS_DIR = ROOT / "results"

# Dataset de Hugging Face. La revisión fija el commit exacto: si el autor sube
# otra versión, este análisis sigue leyendo la misma.
REPO_ID = "srvmishra832/multilingual-amazon-reviews-6-languages"
REVISION = "190acc6408a383fcaed0578c105d688b720cd4f2"
SPLITS = {
    "train": "data/train-00000-of-00001.parquet",
    "validation": "data/validation-00000-of-00001.parquet",
    "test": "data/test-00000-of-00001.parquet",
}
# Filas esperadas en cada fichero (comprobadas al descargar).
EXPECTED_ROWS = {"train": 1_200_000, "validation": 30_000, "test": 30_000}

# El análisis usa solo `train`. Ver CLAUDE.md, regla 1.
ANALYSIS_SPLIT = "train"
TABLE = "reviews"

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

# Las consolas antiguas de Windows rompen con tildes y caracteres chinos.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
