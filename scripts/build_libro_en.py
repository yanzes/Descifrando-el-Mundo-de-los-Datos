"""
Builds the complete English e-book from the files in `libro/en/`.

Usage (from the project root):
    python scripts/build_libro_en.py

Generates:
    libro/en/deciphering-the-world-of-data.md    (all chapters and appendices together)
    libro/index-en.html                          (e-book for screen, cover + content + chapters)
    libro/deciphering-the-world-of-data.pdf      (6 x 9 inch PDF with cover, paginated TOC and numbering)
    libro/deciphering-the-world-of-data-paperback.pdf
                                                 (6 x 9 inch interior for KDP paperback,
                                                  without cover, embedded fonts and metadata)

Requires Google Chrome (or Edge) to generate the PDF and PyMuPDF for the cover,
numbering, and header/footer.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import markdown

RAIZ = Path(__file__).resolve().parent.parent
LIBRO = RAIZ / "libro"
LIBRO_EN = LIBRO / "en"
ASSETS = LIBRO / "assets"
SALIDA_MD = LIBRO_EN / "deciphering-the-world-of-data.md"
SALIDA_HTML = LIBRO / "index-en.html"
SALIDA_PDF = LIBRO / "deciphering-the-world-of-data.pdf"
SALIDA_PDF_TAPA = LIBRO / "deciphering-the-world-of-data-paperback.pdf"
DERECHOS = LIBRO_EN / "00-derechos.md"

ORDEN = [
    "01-introduction.md",
    "02-part1-fundamentals.md",
    "03-part2-preparation.md",
    "04-part3-visualization.md",
    "05-part4-analysis.md",
    "06-part5-skills.md",
    "07-appendices.md",
]

TITULO = "Deciphering the World of Data"
SUBTITULO = "A practical, visual guide to analyzing with common sense"
AUTOR = "YANCO"
ANIO = 2026
CLAVES = (
    "data analysis, data science, Python, pandas, SQL, data visualization, "
    "statistics, practical guide, YANCO"
)

HEAD_RE = re.compile(r'<(h[12]) id="([^"]+)">(.*?)</\1>', re.DOTALL)
TAG_RE = re.compile(r"<[^>]+>")


# ----------------------------------------------------------------- utilities


def texto_plano(html: str) -> str:
    return re.sub(r"\s+", " ", TAG_RE.sub("", html)).strip()


def primera_palabra(texto: str) -> str:
    for palabra in re.split(r"[\s:–—-]+", texto):
        limpia = re.sub(r"[^\wÁÉÍÓÚÜÑáéíóúüñ]", "", palabra)
        if len(limpia) > 3:
            return limpia
    return texto[:6]


def num_capitulo(kicker: str) -> str:
    if kicker.startswith("Chapter"):
        return f"{int(kicker.split()[-1]):02d}"
    if kicker.startswith("Appendix"):
        return kicker.split()[-1]
    return ""


def convertir_md(texto: str) -> str:
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "attr_list", "toc", "codehilite"],
        extension_configs={
            "toc": {"toc_depth": "1-2", "title": ""},
            "codehilite": {"noclasses": False, "pygments_style": "monokai"},
        },
    )
    html = md.convert(texto)
    html = html.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return html


def pagina_about() -> str:
    portada = (LIBRO_EN / "00-portada.md").read_text(encoding="utf-8")
    contenido = portada.split("## Contents")[0]
    lineas = [
        linea
        for linea in contenido.splitlines()
        if not linea.startswith("# ")
        and not linea.startswith("## A practical")
        and not linea.startswith("*Revised")
        and linea.strip() != "---"
    ]
    html = convertir_md("\n".join(lineas).strip())
    return f"""<section class="pagina about-page" id="acerca">
<p class="eyebrow">About this book</p>
{html}
</section>"""


def pagina_derechos() -> str:
    texto = DERECHOS.read_text(encoding="utf-8")
    texto = re.sub(r"^#\s+.+$", "", texto, count=1, flags=re.M).strip()
    html = convertir_md(texto)
    return f"""<section class="pagina derechos-page" id="derechos">
<p class="eyebrow">Copyright</p>
{html}
</section>"""


# ----------------------------------------------------------------- structure


def procesar_cuerpo(html: str):
    """Splits the HTML into part and chapter sections. Returns (sections, toc)."""
    salida = []
    toc = []
    actual = None
    parte_actual = None
    ultimo = 0

    def volcar_hasta(pos: int):
        if actual is not None:
            trozo = html[ultimo:pos].replace("<hr />", "")
            if trozo.strip():
                actual["partes"].append(trozo)

    for m in HEAD_RE.finditer(html):
        etiqueta, hid, dentro = m.group(1), m.group(2), m.group(3)
        volcar_hasta(m.start())
        texto = texto_plano(dentro)

        if etiqueta == "h1":
            if texto.startswith("Introduction"):
                actual = {
                    "tipo": "intro",
                    "clase": "chapter chapter-intro",
                    "id": hid,
                    "kicker": "Introduction",
                    "titulo": texto.split(":", 1)[1].strip() if ":" in texto else texto,
                    "parte": None,
                    "partes": [],
                }
                parte_actual = None
                salida.append(("chapter", actual))
                toc.append(
                    {
                        "kind": "intro",
                        "id": hid,
                        "num": "",
                        "label": "Introduction",
                        "kicker": "Introduction",
                        "word": primera_palabra(actual["titulo"]),
                        "titulo": actual["titulo"],
                    }
                )
            elif texto.lower().startswith("part"):
                partes = re.split(r"\s[–-]\s", texto, maxsplit=1)
                kicker = partes[0].strip()
                titulo = partes[1].strip() if len(partes) > 1 else texto
                parte_actual = {"kicker": kicker, "titulo": titulo, "id": hid, "capitulos": []}
                salida.append(("part", parte_actual))
                toc.append(
                    {
                        "kind": "part",
                        "id": hid,
                        "kicker": kicker,
                        "label": f"{kicker} · {titulo}",
                        "word": primera_palabra(titulo),
                        "titulo": titulo,
                    }
                )
                actual = None
            elif texto == "Appendices":
                parte_actual = {
                    "kicker": "Supplementary material",
                    "titulo": "Appendices",
                    "id": hid,
                    "capitulos": [],
                }
                salida.append(("part", parte_actual))
                toc.append(
                    {
                        "kind": "part",
                        "id": hid,
                        "kicker": "Supplementary material",
                        "label": "Appendices",
                        "word": "Appendices",
                        "titulo": "Appendices",
                    }
                )
                actual = None
            else:
                if actual is not None:
                    actual["partes"].append(m.group(0))
        else:  # h2
            if texto.startswith("Chapter ") or texto.startswith("Appendix "):
                if ":" in texto:
                    kicker, titulo = [x.strip() for x in texto.split(":", 1)]
                else:
                    kicker, titulo = texto.strip(), ""
                actual = {
                    "tipo": "capitulo",
                    "clase": "chapter",
                    "id": hid,
                    "kicker": kicker,
                    "titulo": titulo,
                    "parte": parte_actual,
                    "partes": [],
                }
                salida.append(("chapter", actual))
                if parte_actual is not None:
                    parte_actual["capitulos"].append(
                        {"kicker": kicker, "titulo": titulo, "id": hid}
                    )
                toc.append(
                    {
                        "kind": "annex" if kicker.startswith("Appendix") else "chapter",
                        "id": hid,
                        "num": num_capitulo(kicker),
                        "label": titulo,
                        "kicker": kicker,
                        "word": primera_palabra(titulo),
                        "titulo": titulo,
                        "parent": parte_actual["id"] if parte_actual else None,
                    }
                )
            else:
                if actual is not None:
                    actual["partes"].append(f'<h3 id="{hid}">{dentro}</h3>')
        ultimo = m.end()

    volcar_hasta(len(html))

    secciones = []
    for tipo, dato in salida:
        if tipo == "part":
            sub = ""
            if dato["capitulos"]:
                primeros = [c["kicker"] for c in dato["capitulos"]]
                nums = [num_capitulo(k) for k in primeros if num_capitulo(k)]
                if nums:
                    primero = primeros[0].split()[-1]
                    ultimo = primeros[-1].split()[-1]
                    if primeros[0].startswith("Chapter"):
                        sub = f"Chapters {primero}–{ultimo}"
                    elif primeros[0].startswith("Appendix"):
                        sub = f"Appendices {primero}–{ultimo}"
            sub_html = f'<p class="part-sub">{sub}</p>' if sub else ""
            secciones.append(
                f"""<section class="part" id="{dato['id']}">
<p class="part-kicker">{dato['kicker']}</p>
<h1>{dato['titulo']}</h1>
{sub_html}
</section>"""
            )
        else:
            linea_parte = ""
            if dato["parte"] is not None and dato["parte"]["kicker"].startswith("Part"):
                linea_parte = (
                    f'<p class="chapter-part">{dato["parte"]["kicker"]} · '
                    f'{dato["parte"]["titulo"]}</p>'
                )
            contenido = "".join(dato["partes"])
            secciones.append(
                f"""<section class="{dato['clase']}" id="sec-{dato['id']}">
<header class="chapter-open">
<p class="chapter-kicker">{dato['kicker']}</p>
<h2 id="{dato['id']}">{dato['titulo']}</h2>
{linea_parte}
</header>
{contenido}
</section>"""
            )
    return "\n".join(secciones), toc


def generar_toc_html(toc: list[dict]) -> str:
    piezas = []
    abierto_parte = False
    for entrada in toc:
        if entrada["kind"] == "intro":
            piezas.append(
                f'<li class="toc-intro"><a href="#{entrada["id"]}">'
                f'<span class="toc-label">Introduction</span>'
                f'<span class="toc-dots"></span>'
                f'<span class="toc-pg" data-target="{entrada["id"]}"></span></a></li>'
            )
        elif entrada["kind"] == "part":
            if abierto_parte:
                piezas.append("</ol></li>")
            piezas.append(
                f'<li class="toc-part"><a href="#{entrada["id"]}">'
                f'<span class="toc-label">{entrada["label"]}</span>'
                f'<span class="toc-dots"></span>'
                f'<span class="toc-pg" data-target="{entrada["id"]}"></span></a>'
                f'<ol class="toc-caps">'
            )
            abierto_parte = True
        else:
            piezas.append(
                f'<li><a href="#{entrada["id"]}">'
                f'<span class="toc-num">{entrada["num"]}</span>'
                f'<span class="toc-label">{entrada["label"]}</span>'
                f'<span class="toc-dots"></span>'
                f'<span class="toc-pg" data-target="{entrada["id"]}"></span></a></li>'
            )
    if abierto_parte:
        piezas.append("</ol></li>")
    return f"""<nav class="pagina toc-page" id="contenido" aria-label="Contents">
<p class="eyebrow">Contents</p>
<ol class="toc-lista">
{''.join(piezas)}
</ol>
</nav>"""


def construir_html(cuerpo_html: str, toc_html: str, about_html: str, derechos_html: str, css: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITULO} — {SUBTITULO}</title>
<meta name="description" content="{SUBTITULO}">
<meta name="author" content="{AUTOR}">
<meta name="copyright" content="© {ANIO} {AUTOR}">
<style>
{css}
</style>
</head>
<body>
<section class="cover-page">
<img src="assets/portada-en.jpg" alt="Cover of {TITULO}">
</section>
{about_html}
{derechos_html}
{toc_html}
<main class="pagina lectura">
{cuerpo_html}
</main>
</body>
</html>
"""


# ----------------------------------------------------------------- PDF


def buscar_chrome() -> str:
    candidatos = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for ruta in candidatos:
        if Path(ruta).exists():
            return ruta
    for nombre in ("chrome", "google-chrome", "chromium", "msedge"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    raise SystemExit("Chrome or Edge was not found to generate the PDF.")


def imprimir_pdf(chrome: str, html_path: Path, pdf_path: Path) -> None:
    perfil = tempfile.mkdtemp(prefix="libro-chrome-")
    try:
        resultado = subprocess.run(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--user-data-dir={perfil}",
                f"--print-to-pdf={pdf_path}",
                html_path.as_uri(),
            ],
            capture_output=True,
            text=True,
            timeout=180,
        )
        if not pdf_path.exists():
            raise SystemExit(f"Chrome did not generate the PDF:\n{resultado.stderr[-800:]}")
    finally:
        shutil.rmtree(perfil, ignore_errors=True)


def inyectar_paginas(html: str, paginas: dict[str, int]) -> str:
    for hid, numero in paginas.items():
        html = html.replace(
            f'<span class="toc-pg" data-target="{hid}"></span>',
            f'<span class="toc-pg" data-target="{hid}">{numero}</span>',
        )
    return html


def localizar_paginas(pdf_path: Path, toc: list[dict], desplazamiento: int) -> dict[str, int]:
    import pymupdf

    def normalizar(texto: str) -> str:
        return re.sub(r"\s+", "", texto).upper()

    def titulos_grandes(pagina) -> str:
        piezas = []
        for bloque in pagina.get_text("dict")["blocks"]:
            for linea in bloque.get("lines", []):
                for span in linea.get("spans", []):
                    if span["size"] >= 15:
                        piezas.append(span["text"])
        return normalizar("".join(piezas))

    doc = pymupdf.open(pdf_path)
    grandes = [titulos_grandes(pagina) for pagina in doc]
    # Page 0 of the body PDF is "About this book" and page 1 is the copyright page.
    desde = 2
    paginas: dict[str, int] = {}
    for entrada in toc:
        buscado = normalizar(entrada["titulo"])
        for idx in range(desde, len(grandes)):
            if buscado and buscado in grandes[idx]:
                paginas[entrada["id"]] = idx + desplazamiento
                desde = idx
                break
        else:
            print(f"  Warning: page not found for {entrada['kicker']} ({entrada['id']})")
    doc.close()
    return paginas


def buscar_fuente_pdf() -> Path:
    candidatos = [
        Path(r"C:\Windows\Fonts\segoeui.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial.ttf"),
    ]
    for ruta in candidatos:
        if ruta.exists():
            return ruta
    raise SystemExit(
        "A TrueType font (Segoe UI, DejaVu Sans or Liberation Sans) was not found "
        "for the PDF header and footer."
    )


def componer_pdf(
    cuerpo_pdf: Path,
    portada: Path | None,
    salida: Path,
    metadatos: dict[str, str],
) -> int:
    import pymupdf

    final = pymupdf.open()
    ancho, alto = 432, 648  # 6 x 9 inches in points
    if portada is not None:
        tapa = final.new_page(width=ancho, height=alto)
        tapa.insert_image(pymupdf.Rect(0, 0, ancho, alto), filename=str(portada))

    cuerpo = pymupdf.open(cuerpo_pdf)
    final.insert_pdf(cuerpo)
    cuerpo.close()

    gris = (0.42, 0.40, 0.36)
    tinta = (0.07, 0.07, 0.06)
    margen = 47.5
    fuente = buscar_fuente_pdf()
    fuente_pdf = pymupdf.Font(fontfile=str(fuente))
    inicio = 2 if portada is not None else 1

    for i in range(inicio, final.page_count):
        p = final[i]
        p.insert_text(
            (margen, 31),
            "DECIPHERING THE WORLD OF DATA",
            fontsize=6.3,
            fontname="F0",
            fontfile=str(fuente),
            color=gris,
        )
        p.insert_text(
            (margen, 624),
            "A practical, visual guide",
            fontsize=6.8,
            fontname="F0",
            fontfile=str(fuente),
            color=gris,
        )
        numero = str(i + 1)
        ancho_num = fuente_pdf.text_length(numero, fontsize=8.2)
        p.insert_text(
            (ancho - margen - ancho_num, 624),
            numero,
            fontsize=8.2,
            fontname="F0",
            fontfile=str(fuente),
            color=tinta,
        )

    final.set_metadata(metadatos)
    final.save(salida, garbage=4, deflate=True)
    total = final.page_count
    final.close()
    return total


# ----------------------------------------------------------------- main


def main() -> None:
    css = (ASSETS / "estilo.css").read_text(encoding="utf-8")
    portada_jpg = ASSETS / "portada-en.jpg"
    if not portada_jpg.exists():
        raise SystemExit("Missing libro/assets/portada-en.jpg. Run scripts/generar_portada_en.py first")

    partes = []
    for nombre in ["00-portada.md", *ORDEN]:
        ruta = LIBRO_EN / nombre
        if not ruta.exists():
            raise SystemExit(f"Missing file: {ruta}")
        partes.append(ruta.read_text(encoding="utf-8").strip())
    completo = "\n\n---\n\n".join(partes) + "\n"
    SALIDA_MD.write_text(completo, encoding="utf-8")

    cuerpo_md = "\n\n---\n\n".join(
        (LIBRO_EN / nombre).read_text(encoding="utf-8").strip() for nombre in ORDEN
    )
    cuerpo_html, toc = procesar_cuerpo(convertir_md(cuerpo_md))
    toc_html = generar_toc_html(toc)
    about_html = pagina_about()
    derechos_html = pagina_derechos()

    html_base = construir_html(cuerpo_html, toc_html, about_html, derechos_html, css)
    SALIDA_HTML.write_text(html_base, encoding="utf-8")

    metadatos = {
        "title": TITULO,
        "author": AUTOR,
        "subject": SUBTITULO,
        "keywords": CLAVES,
        "creator": "scripts/build_libro_en.py (Deciphering the World of Data)",
        "producer": "PyMuPDF",
    }

    chrome = buscar_chrome()
    with tempfile.TemporaryDirectory(prefix="libro-en-pdf-") as tmp:
        tmp = Path(tmp)
        cuerpo_pdf = tmp / "cuerpo.pdf"
        imprimir_pdf(chrome, SALIDA_HTML, cuerpo_pdf)

        paginas = localizar_paginas(cuerpo_pdf, toc, desplazamiento=2)
        html = inyectar_paginas(html_base, paginas)
        SALIDA_HTML.write_text(html, encoding="utf-8")

        cuerpo_pdf_2 = tmp / "cuerpo2.pdf"
        imprimir_pdf(chrome, SALIDA_HTML, cuerpo_pdf_2)
        paginas_2 = localizar_paginas(cuerpo_pdf_2, toc, desplazamiento=2)
        if paginas_2 != paginas:
            html = inyectar_paginas(html_base, paginas_2)
            SALIDA_HTML.write_text(html, encoding="utf-8")
            imprimir_pdf(chrome, SALIDA_HTML, cuerpo_pdf_2)
            paginas = paginas_2

        total = componer_pdf(cuerpo_pdf_2, portada_jpg, SALIDA_PDF, metadatos)

        paginas_tapa = {k: v - 1 for k, v in paginas.items()}
        temporal_tapa = LIBRO / "_tapa_blanda_en_tmp.html"
        cuerpo_tapa = tmp / "tapa.pdf"
        try:
            for _ in range(3):
                temporal_tapa.write_text(
                    inyectar_paginas(html_base, paginas_tapa), encoding="utf-8"
                )
                imprimir_pdf(chrome, temporal_tapa, cuerpo_tapa)
                nuevas = localizar_paginas(cuerpo_tapa, toc, desplazamiento=1)
                if nuevas == paginas_tapa:
                    break
                paginas_tapa = nuevas
            else:
                raise SystemExit("Page numbers for the paperback did not stabilize.")
        finally:
            temporal_tapa.unlink(missing_ok=True)

        total_tapa = componer_pdf(cuerpo_tapa, None, SALIDA_PDF_TAPA, metadatos)

    print(f"Combined Markdown: {SALIDA_MD} ({len(completo):,} characters)")
    print(f"HTML e-book:       {SALIDA_HTML} ({len(html):,} characters)")
    print(f"PDF e-book:        {SALIDA_PDF} ({total} pages)")
    print(f"PDF paperback:     {SALIDA_PDF_TAPA} ({total_tapa} pages)")
    print("TOC with pages:", ", ".join(f"{k}={v}" for k, v in paginas.items()))


if __name__ == "__main__":
    main()
