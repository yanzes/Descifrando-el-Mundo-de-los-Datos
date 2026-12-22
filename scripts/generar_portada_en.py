"""
Genera la portada en inglés a partir de la portada española.

Toma libro/assets/portada-fuente.webp, borra el bloque de texto superior
(manteniendo el cóndor, el logotipo y el copyright) y dibuja el texto en inglés.
Salida:
    libro/assets/portada-en.png
    libro/assets/portada-en.jpg
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "libro" / "assets"
FUENTE = ASSETS / "portada-fuente.webp"
SALIDA_PNG = ASSETS / "portada-en.png"
SALIDA_JPG = ASSETS / "portada-en.jpg"

BG = (249, 250, 247)
GOLD = (174, 148, 73)
RED = (134, 51, 54)
BLACK = (17, 18, 15)

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"


def dibujar_con_tracking(draw, texto, fuente, x, y, color, tracking=0):
    for ch in texto:
        draw.text((x, y), ch, font=fuente, fill=color)
        x += draw.textlength(ch, font=fuente) + tracking


def main() -> None:
    with Image.open(FUENTE) as original:
        perfil = original.info.get("icc_profile")
        img = original.convert("RGB")

    # Tapar el bloque de texto original (el cóndor empieza más abajo).
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 1600, 1165), fill=BG)

    # Antetítulo
    eyebrow = ImageFont.truetype(FONT_BOLD, 62)
    dibujar_con_tracking(draw, "PRACTICAL AND VISUAL GUIDE", eyebrow, 166, 160, GOLD, tracking=4)

    # Título en tres líneas (Segoe UI Bold, tamaño 190)
    titulo = ImageFont.truetype(FONT_BOLD, 190)
    for i, linea in enumerate(["Deciphering", "the World", "of Data"]):
        draw.text((164, 310 + i * 198), linea, font=titulo, fill=BLACK)

    # Subtítulo en dos líneas
    subtitulo = ImageFont.truetype(FONT_REG, 76)
    for i, linea in enumerate(
        ["A practical, visual guide to analyzing", "with common sense"]
    ):
        draw.text((166, 968 + i * 92), linea, font=subtitulo, fill=RED)

    guardar = {"optimize": True}
    if perfil:
        guardar["icc_profile"] = perfil
    img.save(SALIDA_PNG, **guardar)
    img.save(SALIDA_JPG, quality=92, subsampling=0, **guardar)
    print(f"Portada EN JPG: {SALIDA_JPG} ({SALIDA_JPG.stat().st_size / 1024:.0f} KB)")
    print(f"Portada EN PNG: {SALIDA_PNG} ({SALIDA_PNG.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
