"""
Genera las figuras del libro (capítulos 4, 7 y 11) en `libro/assets/`.

Uso (desde la raíz del proyecto):
    python scripts/generar_figuras.py

Figuras:
    fig-clientes-antes-despues.png  (capítulo 4: datos/clientes_sucios.csv)
    fig-boxplot-ventas-canal.png    (capítulo 7: datos/ventas.csv)
    fig-heatmap-correlacion.png     (capítulo 11: datos/clientes.csv)

La figura del dashboard (capítulo 9, `fig-dashboard-ventas.png`) es una
captura real de `dashboard/app.py` en ejecución; no se genera aquí.
"""

from __future__ import annotations

import unicodedata
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib import font_manager

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
ASSETS = RAIZ / "libro" / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

# Paleta tomada de la portada: azul del logotipo, burdeos del subtítulo,
# dorado del antetítulo y papel crema.
AZUL = "#14429c"
BURDEOS = "#8a3238"
ORO = "#a9852f"
TINTA = "#121310"
TITULO = "#11120f"
GRIS = "#6a655b"
ROJO_FONDO = "#f7e7e6"
VERDE_FONDO = "#e6ecf7"
BORDE = "#d8cfbc"

# Tipografía: Segoe UI si está instalada; si no, la sans-serif por defecto
_disponibles = {f.name for f in font_manager.fontManager.ttflist}
FAMILIA = "Segoe UI" if "Segoe UI" in _disponibles else "DejaVu Sans"
plt.rcParams.update(
    {
        "font.family": FAMILIA,
        "text.color": TINTA,
        "axes.labelcolor": TINTA,
        "xtick.color": GRIS,
        "ytick.color": GRIS,
        "savefig.facecolor": "white",
        "figure.facecolor": "white",
    }
)


def sin_acentos(texto: str) -> str:
    return "".join(
        c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c)
    )


# ---------------------------------------------------------------- capítulo 4


def limpiar_clientes_sucios() -> pd.DataFrame:
    """Aplica el mismo proceso de limpieza del capítulo 4."""
    df = pd.read_csv(DATOS / "clientes_sucios.csv", dtype=str, keep_default_na=False)
    df["nombre_cliente"] = df["nombre_cliente"].str.strip().str.upper().map(sin_acentos)
    mapa_ciudades = {"BGTA": "BOGOTÁ", "BOGOTA": "BOGOTÁ", "BOGOTÁ": "BOGOTÁ"}
    df["ciudad"] = df["ciudad"].str.strip().str.upper().replace(mapa_ciudades)
    df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
    df.loc[(df["edad"] < 0) | (df["edad"] > 110), "edad"] = pd.NA
    df["fecha_registro"] = pd.to_datetime(df["fecha_registro"], format="mixed", dayfirst=True)
    df = df.drop_duplicates().reset_index(drop=True)
    return df


def dibujar_tabla(ax, filas, encabezados, mascara, color_fondo, ancho_columnas, tam, alto=1.0):
    # `alto` < 1 ancla la tabla arriba (misma altura de fila que la tabla completa)
    tabla = ax.table(
        cellText=filas,
        colLabels=encabezados,
        cellLoc="left",
        colLoc="left",
        colWidths=ancho_columnas,
        bbox=[0.0, 1.0 - alto, 1.0, alto],
    )
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(tam)
    for (r, c), celda in tabla.get_celld().items():
        celda.set_edgecolor(BORDE)
        celda.set_linewidth(0.8)
        if r == 0:
            celda.set_facecolor("#f3eee2")
            celda.set_text_props(weight="bold", color=TITULO)
            celda.set_height(0.17)
        else:
            celda.set_facecolor(color_fondo(r - 1, c) if callable(color_fondo) else color_fondo)
            celda.set_height(0.165)
        if mascara is not None and (r - 1, c) in mascara:
            celda.set_facecolor(ROJO_FONDO)
            celda.set_text_props(weight="bold", color="#7a262c")
    return tabla


def figura_antes_despues() -> Path:
    crudo = pd.read_csv(DATOS / "clientes_sucios.csv", dtype=str, keep_default_na=False)
    antes = [
        [
            fila["nombre_cliente"],
            "(vacío)" if fila["edad"] == "" else fila["edad"],
            fila["ciudad"],
            fila["fecha_registro"],
        ]
        for _, fila in crudo.iterrows()
    ]
    limpio = limpiar_clientes_sucios()
    despues = []
    for _, fila in limpio.iterrows():
        edad = "(vacío)" if pd.isna(fila["edad"]) else str(int(fila["edad"]))
        despues.append(
            [fila["nombre_cliente"], edad, fila["ciudad"], fila["fecha_registro"].strftime("%Y-%m-%d")]
        )

    # Celdas con problemas en la tabla "Antes"
    problemas = {
        (1, 2),  # bgta
        (2, 0),  # laura gomez
        (2, 3),  # 25.05.2022
        (3, 1),  # 300
        (4, 2),  # Bgta
        (4, 3),  # 05/01/2022 (duplicado de Pedro)
    }

    encabezados = ["nombre_cliente", "edad", "ciudad", "fecha_registro"]
    anchos = [0.36, 0.15, 0.21, 0.28]

    fig = plt.figure(figsize=(9.2, 4.1), dpi=200)
    gs = fig.add_gridspec(1, 2, left=0.015, right=0.985, top=0.86, bottom=0.03, wspace=0.07)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    for ax in (ax1, ax2):
        ax.axis("off")

    dibujar_tabla(ax1, antes, encabezados, problemas, "white", anchos, 10.5)
    # Celdas vacías en un tono neutro
    for r in (1, 4):
        ax1.tables[0][(r + 1, 1)].set_facecolor("#f4f0e6")
        ax1.tables[0][(r + 1, 1)].set_text_props(style="italic", color=GRIS)
    ax1.set_title(
        "Antes: 5 filas, datos inconsistentes",
        loc="left",
        fontsize=12.5,
        fontweight="bold",
        color=BURDEOS,
        pad=10,
    )

    # Misma altura de fila que la tabla "Antes": cabecera + 5 filas = 1.0
    alto_despues = (0.17 + 3 * 0.165) / (0.17 + 5 * 0.165)
    dibujar_tabla(ax2, despues, encabezados, None, VERDE_FONDO, anchos, 10.5, alto=alto_despues)
    ax2.tables[0][(2, 1)].set_text_props(style="italic", color=GRIS)
    ax2.tables[0][(3, 1)].set_text_props(style="italic", color=GRIS)
    ax2.set_title(
        "Después: 3 clientes únicos y limpios",
        loc="left",
        fontsize=12.5,
        fontweight="bold",
        color=AZUL,
        pad=10,
    )

    salida = ASSETS / "fig-clientes-antes-despues.png"
    fig.savefig(salida, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return salida


# ---------------------------------------------------------------- capítulo 7


def figura_boxplot() -> Path:
    ventas = pd.read_csv(DATOS / "ventas.csv")
    fig, ax = plt.subplots(figsize=(8.4, 4.6), dpi=200)
    sns.boxplot(
        x="canal",
        y="ventas",
        hue="canal",
        data=ventas,
        palette={"Online": AZUL, "Tienda": BURDEOS},
        width=0.45,
        linewidth=1.4,
        fliersize=4,
        legend=False,
        ax=ax,
    )
    ax.set_title(
        "Ventas diarias por canal",
        loc="left",
        fontsize=15,
        fontweight="bold",
        color=TITULO,
        pad=33,
    )
    ax.text(
        0,
        1.025,
        "Cada punto es una venta de datos/ventas.csv (400 registros)",
        transform=ax.transAxes,
        fontsize=10.5,
        color=GRIS,
    )
    ax.set_xlabel("Canal")
    ax.set_ylabel("Ventas (COP)")
    ax.yaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter("{x:,.0f}"))
    ax.grid(axis="y", color=BORDE, linewidth=0.7, alpha=0.7)
    ax.set_axisbelow(True)
    sns.despine(ax=ax)
    fig.tight_layout()
    salida = ASSETS / "fig-boxplot-ventas-canal.png"
    fig.savefig(salida)
    plt.close(fig)
    return salida


# --------------------------------------------------------------- capítulo 11


def figura_heatmap() -> Path:
    clientes = pd.read_csv(DATOS / "clientes.csv")
    corr = clientes.corr(numeric_only=True)
    etiquetas = {
        "cliente_id": "cliente_id",
        "edad": "edad",
        "total_compra": "total_compra",
        "frecuencia_mensual": "frecuencia_mensual",
    }
    corr = corr.rename(index=etiquetas, columns=etiquetas)
    fig, ax = plt.subplots(figsize=(7.4, 5.6), dpi=200)
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=2,
        linecolor="white",
        cbar_kws={"shrink": 0.8, "label": "Correlación"},
        annot_kws={"fontsize": 10.5},
        ax=ax,
    )
    ax.set_title(
        "Correlación entre variables numéricas",
        loc="left",
        fontsize=14,
        fontweight="bold",
        color=TITULO,
        pad=14,
    )
    ax.tick_params(axis="x", rotation=25)
    ax.tick_params(axis="y", rotation=0)
    fig.tight_layout()
    salida = ASSETS / "fig-heatmap-correlacion.png"
    fig.savefig(salida)
    plt.close(fig)
    return salida


def main() -> None:
    for funcion in (figura_antes_despues, figura_boxplot, figura_heatmap):
        salida = funcion()
        print(f"Figura generada: {salida.relative_to(RAIZ)} ({salida.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
