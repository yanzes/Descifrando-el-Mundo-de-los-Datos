"""
Construye la versión EPUB del libro (para e-readers, Kindle, Apple Books, etc.).

Uso (desde la raíz del proyecto):
    python scripts/build_epub.py

Genera:
    libro/descifrando-el-mundo-de-los-datos.epub
"""

from __future__ import annotations

import re
import zipfile
from pathlib import Path

import markdown
from ebooklib import epub

RAIZ = Path(__file__).resolve().parent.parent
LIBRO = RAIZ / "libro"
SALIDA = LIBRO / "descifrando-el-mundo-de-los-datos.epub"
PORTADA = LIBRO / "assets" / "portada.jpg"
DERECHOS = LIBRO / "00-derechos.md"
AUTOR = "YANCO"
ANIO = 2026
ARCHIVOS_MD = [
    "01-introduccion.md",
    "02-parte1-fundamentos.md",
    "03-parte2-preparacion.md",
    "04-parte3-visualizacion.md",
    "05-parte4-analisis.md",
    "06-parte5-habilidades.md",
    "07-anexos.md",
]

CSS = """
@charset "utf-8";
/* Paleta y jerarquía tomadas de la portada: papel crema, tinta negra,
   dorado (antetítulo), burdeos (subtítulo) y azul del logotipo. */
body { font-family: Georgia, "Times New Roman", serif; line-height: 1.6; color: #121310; margin: 0 4%; }
h1, h2, h3 { font-family: "Segoe UI", Helvetica, Arial, sans-serif; color: #11120f; line-height: 1.22; }
h1 { font-size: 1.6em; font-weight: bold; margin: 1.1em 0 0.6em; }
h2 { font-size: 1.3em; font-weight: bold; margin: 1.4em 0 0.5em; }
h3 { font-size: 1.12em; margin: 1.5em 0 0.4em; padding-left: 0.55em; border-left: 3px solid #8a3238; }
p { margin: 0.7em 0; }
.kicker { font-family: "Segoe UI", Helvetica, Arial, sans-serif; font-size: 0.75em; font-weight: bold; letter-spacing: 0.14em; text-transform: uppercase; color: #a9852f; margin: 1.2em 0 0.2em; }
.chapter-title { margin-top: 0.1em; }
.part-page { text-align: left; padding-top: 1.6em; border-top: 4px solid #a9852f; }
.part-page .kicker { color: #a9852f; }
.part-page h1 { font-family: "Segoe UI", Helvetica, Arial, sans-serif; font-weight: bold; font-size: 1.9em; margin-top: 0.4em; }
.part-page p { color: #8a3238; font-size: 0.9em; }
blockquote { margin: 1em 0; padding: 0.6em 0.9em; background: #f7f2e6; border-left: 4px solid #8a3238; font-style: italic; }
blockquote p { margin: 0.3em 0; }
code { font-family: "Courier New", monospace; font-size: 0.88em; background: #f3eee1; color: #8a3238; padding: 0.05em 0.25em; }
pre { background: #151513; border: 1px solid #151513; border-radius: 6px; color: #ebe7dc; padding: 0.7em; font-size: 0.78em; line-height: 1.45; white-space: pre-wrap; word-wrap: break-word; overflow-wrap: break-word; }
pre code { background: transparent; color: inherit; padding: 0; font-size: 1em; white-space: pre-wrap; }
img { max-width: 100%; height: auto; }
figure { margin: 1.2em 0; text-align: center; }
figure img { display: block; margin: 0 auto; }
figcaption { margin-top: 0.45em; font-family: "Segoe UI", Helvetica, Arial, sans-serif; font-size: 0.82em; line-height: 1.45; color: #6a655b; text-align: left; }
table { border-collapse: collapse; width: 100%; margin: 1em 0; font-family: "Segoe UI", Helvetica, Arial, sans-serif; font-size: 0.82em; }
th, td { border: 1px solid #d8cfbc; padding: 0.35em 0.45em; text-align: left; vertical-align: top; word-wrap: break-word; overflow-wrap: break-word; }
th { background: #f3eee2; color: #11120f; }
hr { border: 0; border-top: 1px solid #d8cfbc; margin: 1.4em 0; }
a { color: #14429c; }
@media (prefers-color-scheme: dark) {
  h1, h2, h3 { color: #f0ede4; }
  .kicker { color: #d3b566; }
  code { background: #26241f; color: #e0a9ad; }
  pre { background: #161614; border-color: #3a3833; }
  blockquote { background: #2a2118; }
  th { background: #2b2823; color: #f0ede4; }
  th, td { border-color: #45413a; }
  a { color: #8fb4ff; }
  figcaption { color: #b5b0a5; }
  .part-page { border-top-color: #d3b566; }
  .part-page .kicker { color: #d3b566; }
  .part-page p { color: #d99aa0; }
}
.derechos-page { margin-top: 1.2em; }
.derechos-page p { margin: 0.5em 0; }
.derechos-page p:first-of-type { font-family: "Segoe UI", Helvetica, Arial, sans-serif; font-size: 1.05em; font-weight: bold; color: #11120f; }
"""


def convertir(texto: str) -> str:
    # En el EPUB no existen las rutas locales del repositorio: dejamos solo el texto del enlace.
    texto = re.sub(r"\[([^\]]+)\]\(\.\./[^)]+\)", r"\1", texto)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])
    html = md.convert(texto)
    # Las imágenes viven en EPUB/images/ y los capítulos en EPUB/texto_XX.xhtml.
    return re.sub(r'src="assets/([^"]+)"', r'src="images/\1"', html)


def imagenes_usadas() -> dict[str, str]:
    """Devuelve {ruta_en_markdown: nombre_en_epub} para las imágenes de assets/."""
    usadas: dict[str, str] = {}
    for nombre in ARCHIVOS_MD:
        texto = (LIBRO / nombre).read_text(encoding="utf-8")
        for rel in re.findall(r'src="(assets/[^"]+)"', texto):
            usadas[rel] = "images/" + Path(rel).name
    return usadas


def portada_xhtml() -> bytes:
    """Portada a página completa, con la imagen escalada y centrada."""
    return """<?xml version='1.0' encoding='utf-8'?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="es" xml:lang="es">
  <head>
    <meta name="viewport" content="width=1600, height=2400"/>
    <title>Portada</title>
    <style type="text/css">
      html, body { margin: 0; padding: 0; height: 100%; }
      svg { display: block; width: 100%; height: 100%; }
    </style>
  </head>
  <body epub:type="cover">
    <svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" version="1.1" width="100%" height="100%" viewBox="0 0 1600 2400" preserveAspectRatio="xMidYMid meet">
      <image width="1600" height="2400" xlink:href="cover.jpg"/>
    </svg>
  </body>
</html>
""".encode("utf-8")


def reemplazar_en_epub(ruta: Path, reemplazos: dict[str, bytes]) -> None:
    """Reescribe entradas concretas del EPUB sin tocar el resto."""
    temporal = ruta.with_suffix(".tmp.epub")
    with zipfile.ZipFile(ruta, "r") as origen, zipfile.ZipFile(temporal, "w") as destino:
        destino.writestr("mimetype", origen.read("mimetype"), compress_type=zipfile.ZIP_STORED)
        for info in origen.infolist():
            if info.filename == "mimetype":
                continue
            datos = reemplazos.get(info.filename, origen.read(info.filename))
            destino.writestr(info.filename, datos, compress_type=zipfile.ZIP_DEFLATED)
    temporal.replace(ruta)


def limpiar_titulo(titulo: str) -> str:
    return titulo.strip()


def separar_partes(texto: str):
    """Devuelve (bloque_parte, [(kicker, titulo, cuerpo_md)]) para un archivo de parte."""
    lineas = texto.splitlines()
    cabecera = []
    capitulos = []
    actual = None
    for linea in lineas:
        m = re.match(r"^##\s+((?:Capítulo|Anexo)\s+[^:]+):\s*(.+)$", linea.strip())
        if m:
            actual = {"kicker": m.group(1).strip(), "titulo": m.group(2).strip(), "lineas": []}
            capitulos.append(actual)
        elif actual is not None:
            actual["lineas"].append(linea)
        else:
            cabecera.append(linea)
    return "\n".join(cabecera), [
        (c["kicker"], c["titulo"], "\n".join(c["lineas"])) for c in capitulos
    ]


def main() -> None:
    if not PORTADA.exists():
        raise SystemExit("Falta libro/assets/portada.jpg. Ejecuta primero scripts/generar_portada.py")

    book = epub.EpubBook()
    book.set_identifier("descifrando-el-mundo-de-los-datos")
    book.set_title("Descifrando el Mundo de los Datos")
    book.set_language("es")
    book.add_author(AUTOR)
    book.add_metadata("DC", "publisher", AUTOR)
    book.add_metadata("DC", "date", str(ANIO))
    book.add_metadata("DC", "rights", f"© {ANIO} {AUTOR}. Todos los derechos reservados.")
    book.add_metadata("DC", "description", "Una guía práctica y visual para analizar con sentido común.")
    book.set_cover("cover.jpg", PORTADA.read_bytes())
    # La portada abre el libro: debe ser lineal para que los lectores la muestren
    # y para que epubcheck no marque el contenido no lineal como inaccesible.
    portada_item = book.get_item_with_id("cover")
    if portada_item is not None:
        portada_item.is_linear = True

    estilo = epub.EpubItem(
        uid="style",
        file_name="style/estilo.css",
        media_type="text/css",
        content=CSS.encode("utf-8"),
    )
    book.add_item(estilo)

    # Figuras referenciadas en el texto (libro/assets/fig-*.png)
    for i, (rel, destino) in enumerate(sorted(imagenes_usadas().items()), start=1):
        ruta = LIBRO / rel
        if not ruta.exists():
            raise SystemExit(f"Falta la imagen referenciada en el texto: {ruta}")
        media = "image/png" if ruta.suffix.lower() == ".png" else "image/jpeg"
        book.add_item(
            epub.EpubImage(
                uid=f"figura{i:02d}",
                file_name=destino,
                media_type=media,
                content=ruta.read_bytes(),
            )
        )

    docs = []
    toc = []
    contador = 0

    # Página de derechos de autor: va después de la portada y antes del índice.
    derechos_md = DERECHOS.read_text(encoding="utf-8")
    derechos_md = re.sub(r"^#\s+.+$", "", derechos_md, count=1, flags=re.M).strip()
    derechos = epub.EpubHtml(title="Derechos de autor", file_name="derechos.xhtml", lang="es")
    derechos.content = (
        '<div class="derechos-page"><p class="kicker">Derechos de autor</p>'
        + convertir(derechos_md)
        + "</div>"
    )
    derechos.add_item(estilo)
    book.add_item(derechos)

    def nuevo_doc(titulo: str, cuerpo: str, clase_body: str = "") -> epub.EpubHtml:
        nonlocal contador
        contador += 1
        nombre = f"texto_{contador:02d}.xhtml"
        doc = epub.EpubHtml(title=titulo, file_name=nombre, lang="es")
        extra = f' class="{clase_body}"' if clase_body else ""
        doc.content = f'<div{extra}>{cuerpo}</div>'
        doc.add_item(estilo)
        book.add_item(doc)
        docs.append(doc)
        return doc

    # Introducción
    intro_md = (LIBRO / "01-introduccion.md").read_text(encoding="utf-8")
    m = re.search(r"^#\s+Introducción:\s*(.+)$", intro_md, flags=re.M)
    if m:
        titulo_intro = m.group(1).strip()
        intro_md = intro_md[: m.start()] + intro_md[m.end() :]
    else:
        titulo_intro = "Bienvenido al Mundo de los Datos"
    intro = nuevo_doc(
        "Introducción",
        f'<p class="kicker">Introducción</p><h1 class="chapter-title">{titulo_intro}</h1>'
        + convertir(intro_md),
    )
    toc.append(epub.Link(intro.file_name, "Introducción", "intro"))

    # Partes y capítulos
    for nombre in ARCHIVOS_MD[1:]:
        texto = (LIBRO / nombre).read_text(encoding="utf-8")
        cabecera_md, capitulos = separar_partes(texto)

        m = re.search(r"^#\s+(.+)$", cabecera_md, flags=re.M)
        titulo_parte = m.group(1).strip() if m else nombre
        if titulo_parte.lower().startswith("parte") and "–" in titulo_parte:
            kicker_parte, titulo_limpio = [x.strip() for x in titulo_parte.split("–", 1)]
        elif titulo_parte == "Anexos":
            kicker_parte, titulo_limpio = "Material complementario", "Anexos"
        else:
            kicker_parte, titulo_limpio = "", titulo_parte

        # La cabecera de la parte trae el título y un separador; la portadilla
        # se arma con el mismo formato que los capítulos (antetítulo + título).
        cabecera_md = re.sub(r"^#\s+.+$", "", cabecera_md, count=1, flags=re.M)
        cabecera_md = re.sub(r"^\s*---\s*$", "", cabecera_md, flags=re.M).strip()
        cuerpo_parte = convertir(cabecera_md)
        antetitulo = f'<p class="kicker">{kicker_parte}</p>' if kicker_parte else ""
        parte = nuevo_doc(
            titulo_limpio,
            f'<div class="part-page">{antetitulo}<h1>{titulo_limpio}</h1>{cuerpo_parte}</div>',
            "part-page-wrap",
        )
        hijos = []
        for kicker, titulo, cuerpo_md in capitulos:
            contenido = convertir(cuerpo_md)
            cuerpo = (
                f'<p class="kicker">{kicker}</p>'
                f'<h1 class="chapter-title">{titulo}</h1>{contenido}'
            )
            doc = nuevo_doc(f"{kicker}: {titulo}", cuerpo)
            hijos.append(epub.Link(doc.file_name, f"{kicker}: {titulo}", f"cap-{contador}"))
        # La sección del índice enlaza a la portadilla de la parte y ya no repite
        # el título como entrada hija.
        toc.append((epub.Section(titulo_limpio, href=parte.file_name), hijos))

    book.toc = tuple(toc)
    book.add_item(epub.EpubNcx())
    nav = epub.EpubNav()
    nav.add_item(estilo)
    book.add_item(nav)
    book.spine = ["cover", derechos, "nav", *docs]

    # epub3_pages=False evita un error de ebooklib 0.21 al generar la navegación
    # con documentos que no tienen la propiedad epub:type.
    epub.write_epub(
        str(SALIDA),
        book,
        {"epub3_pages": False, "play_order": {"enabled": True, "start_from": 1}},
    )

    # Ajustes finales sobre el paquete ya escrito.
    with zipfile.ZipFile(SALIDA, "r") as z:
        ncx = z.read("EPUB/toc.ncx")
        opf = z.read("EPUB/content.opf").decode("utf-8")
    ncx = re.sub(rb'(<meta content=")0(" name="dtb:depth"/>)', rb"\g<1>2\g<2>", ncx)
    # La portada usa un SVG en línea; el manifiesto debe declarar la propiedad.
    opf = re.sub(
        r'<item href="cover\.xhtml"([^>]*?)/>',
        r'<item href="cover.xhtml"\1 properties="svg"/>',
        opf,
        count=1,
    )
    reemplazar_en_epub(
        SALIDA,
        {
            "EPUB/cover.xhtml": portada_xhtml(),
            "EPUB/toc.ncx": ncx,
            "EPUB/content.opf": opf.encode("utf-8"),
        },
    )
    print(f"EPUB generado: {SALIDA} ({SALIDA.stat().st_size / 1024:.0f} KB, {len(docs)} documentos)")


if __name__ == "__main__":
    main()
