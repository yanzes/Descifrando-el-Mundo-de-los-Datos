"""
Ejecuta todos los notebooks de `notebooks/` para comprobar que funcionan
y guarda las salidas (gráficos y resultados) dentro de cada notebook.

Uso (desde la raíz del proyecto):
    python scripts/ejecutar_notebooks.py
"""

from __future__ import annotations

from pathlib import Path

import nbformat
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parent.parent
NOTEBOOKS = RAIZ / "notebooks"


def main() -> int:
    fallos = 0
    for ruta in sorted(NOTEBOOKS.glob("*.ipynb")):
        nb = nbformat.read(ruta, as_version=4)
        cliente = NotebookClient(
            nb,
            timeout=300,
            kernel_name="python3",
            resources={"metadata": {"path": str(ruta.parent)}},
        )
        try:
            cliente.execute()
            nbformat.write(nb, ruta)
            print("OK   ", ruta.name)
        except Exception as error:
            fallos += 1
            print("FALLO", ruta.name, "->", error)
    print(f"\nNotebooks ejecutados: {len(list(NOTEBOOKS.glob('*.ipynb')))}, fallos: {fallos}")
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
