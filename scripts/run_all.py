"""Repite el análisis completo de principio a fin.

Uso:
    uv run scripts/run_all.py

Equivale a ejecutar, en orden: download.py, prepare.py, run_queries.py,
manual_sample.py, checks.py y check_mcp.py.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = ["download.py", "prepare.py", "run_queries.py", "manual_sample.py", "checks.py", "check_mcp.py"]

for step in STEPS:
    print(f"\n=== {step} ===")
    result = subprocess.run([sys.executable, str(HERE / step)])
    if result.returncode != 0:
        raise SystemExit(f"Falló {step}. Corrige el error y vuelve a ejecutar.")
print("\nAnálisis completo repetido. Compara results/huellas.csv con el del repositorio.")
