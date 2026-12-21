"""
Verifica que todos los bloques de código Python del libro se ejecuten sin errores.

Uso (desde la raíz del proyecto):
    python scripts/verificar_codigo.py

- Ejecuta los bloques en el orden en que aparecen en cada archivo de `libro/`.
- Omite los bloques marcados con `<!-- omitir-verificacion -->` antes del bloque
  (correo, API, servidor Dash, etc.) y los bloques que no son Python.
- Devuelve código de salida 0 si todo funciona y 1 si algo falla.
"""

from __future__ import annotations

import os
import re
import sys
import traceback
import warnings
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LIBRO = RAIZ / "libro"
OMITIR = re.compile(r"<!--\s*omitir-verificacion\s*-->\s*$")

os.chdir(RAIZ)
sys.path.insert(0, str(RAIZ))
warnings.filterwarnings("ignore")

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import plotly.basedatatypes as _pdt  # noqa: E402

plt.show = lambda *args, **kwargs: None
_pdt.BaseFigure.show = lambda self, *args, **kwargs: None

BLOQUE = re.compile(r"```([a-zA-Z0-9_-]*)\n(.*?)```", re.DOTALL)


def bloques_python(texto: str):
    """Devuelve (indice, codigo) de cada bloque Python ejecutable del texto."""
    resultado = []
    for i, m in enumerate(BLOQUE.finditer(texto)):
        lenguaje, codigo = m.group(1).strip().lower(), m.group(2)
        if lenguaje != "python":
            continue
        antes = texto[max(0, m.start() - 120):m.start()]
        if OMITIR.search(antes):
            continue
        resultado.append((i, m.start(), codigo))
    return resultado


def main() -> int:
    archivos = sorted(LIBRO.glob("*.md"))
    total = 0
    fallos = 0
    omitidos = 0
    for archivo in archivos:
        if archivo.name == "descifrando-el-mundo-de-los-datos.md":
            continue  # copia combinada generada por build_libro.py
        texto = archivo.read_text(encoding="utf-8")
        omitidos += len(re.findall(r"omitir-verificacion", texto))
        ns = {"__name__": "__main__", "__file__": str(archivo)}
        print(f"\n== {archivo.name} ==")
        for indice, posicion, codigo in bloques_python(texto):
            total += 1
            linea = texto[:posicion].count("\n") + 1
            try:
                exec(compile(codigo, f"{archivo.name}:bloque-{indice}", "exec"), ns)
                print(f"  OK   bloque {indice} (línea {linea})")
            except Exception:
                fallos += 1
                print(f"  FALLO bloque {indice} (línea {linea})")
                traceback.print_exc()
    print(f"\nResumen: {total} bloques ejecutados, {fallos} fallos, {omitidos} bloques omitidos a propósito.")
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
