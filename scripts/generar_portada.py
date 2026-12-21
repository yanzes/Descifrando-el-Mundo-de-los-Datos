"""
Prepara la portada del e-book a partir de una imagen fuente.

Uso (desde la raíz del proyecto):
    python scripts/generar_portada.py

Toma la primera imagen `libro/assets/portada-fuente.*` (webp, png, jpg o jpeg)
y genera, sin escalar:
    libro/assets/portada.jpg   (calidad 92, para HTML, PDF y EPUB)
    libro/assets/portada.png   (sin pérdida)

La portada debe tener proporción 10:16 para KDP (por ejemplo, 1600 x 2560).
Para cambiar el diseño, reemplaza `portada-fuente.*` y vuelve a ejecutar este
script y los dos scripts de construcción.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "libro" / "assets"
SALIDA_PNG = ASSETS / "portada.png"
SALIDA_JPG = ASSETS / "portada.jpg"
EXTENSIONES = (".webp", ".png", ".jpg", ".jpeg")


def buscar_fuente() -> Path:
    for ext in EXTENSIONES:
        ruta = ASSETS / f"portada-fuente{ext}"
        if ruta.exists():
            return ruta
    raise SystemExit(
        "Falta libro/assets/portada-fuente.webp (o .png/.jpg). "
        "Coloca allí la imagen de la portada."
    )


def main() -> None:
    fuente = buscar_fuente()
    with Image.open(fuente) as original:
        perfil = original.info.get("icc_profile")
        img = original.convert("RGB")

    ancho, alto = img.size
    proporcion = ancho / alto
    if abs(proporcion - 10 / 16) > 0.01:
        print(
            f"Aviso: la portada mide {ancho} x {alto} px (proporción {proporcion:.3f}); "
            "lo esperado para la portada de eBook en KDP es 10:16 (0.625)."
        )

    guardar = {"optimize": True}
    if perfil:
        guardar["icc_profile"] = perfil

    img.save(SALIDA_PNG, **guardar)
    img.save(SALIDA_JPG, quality=92, subsampling=0, **guardar)

    print(f"Fuente:  {fuente.relative_to(RAIZ)} ({ancho} x {alto} px)")
    print(f"Portada JPG: {SALIDA_JPG.relative_to(RAIZ)} ({SALIDA_JPG.stat().st_size / 1024:.0f} KB)")
    print(f"Portada PNG: {SALIDA_PNG.relative_to(RAIZ)} ({SALIDA_PNG.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
