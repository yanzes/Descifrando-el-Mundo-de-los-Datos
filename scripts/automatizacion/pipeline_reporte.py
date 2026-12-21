"""
Pipeline de automatización (capítulo 16).

Lee los archivos Excel de `datos/ventas_semanales/`, los limpia, calcula KPIs,
genera un gráfico y un reporte HTML en `reportes/`.

Uso (desde la raíz del proyecto):
    python scripts/automatizacion/pipeline_reporte.py

Para programarlo cada lunes a las 9:00:
    - Linux/macOS:  cron ->  0 9 * * 1 python /ruta/al/proyecto/scripts/automatizacion/pipeline_reporte.py
    - Windows:      Programador de tareas -> acción: iniciar un programa -> python.exe
                    con argumento: scripts/automatizacion/pipeline_reporte.py
                    y "Iniciar en": la carpeta raíz del proyecto.
"""

from __future__ import annotations

import glob
import logging
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
ENTRADA = RAIZ / "datos" / "ventas_semanales"
SALIDA = RAIZ / "reportes"
SALIDA.mkdir(exist_ok=True)


def configurar_log() -> logging.Logger:
    logger = logging.getLogger("pipeline_ventas")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    formato = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    archivo = logging.FileHandler(SALIDA / "pipeline.log", encoding="utf-8")
    archivo.setFormatter(formato)
    consola = logging.StreamHandler()
    consola.setFormatter(formato)
    logger.addHandler(archivo)
    logger.addHandler(consola)
    return logger


def cargar_y_limpiar(logger: logging.Logger) -> pd.DataFrame:
    archivos = sorted(glob.glob(str(ENTRADA / "ventas_*.xlsx")))
    if not archivos:
        raise FileNotFoundError(f"No se encontraron archivos en {ENTRADA}")

    partes = []
    for archivo in archivos:
        try:
            df = pd.read_excel(archivo)
        except Exception as error:  # archivo corrupto o bloqueado
            logger.error("No se pudo leer %s: %s", Path(archivo).name, error)
            continue
        partes.append(df)
    if not partes:
        raise RuntimeError("Ningún archivo se pudo leer")

    df = pd.concat(partes, ignore_index=True)
    filas_iniciales = len(df)

    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
    df["precio_unitario"] = pd.to_numeric(df["precio_unitario"], errors="coerce")
    df["ventas"] = cantidad_ventas = df["cantidad"] * df["precio_unitario"]
    df = df.drop_duplicates()
    df = df.dropna(subset=["fecha", "producto", "ventas"])
    df = df[df["ventas"] >= 0]

    logger.info(
        "Archivos leídos: %d | filas: %d -> %d tras limpieza", len(partes), filas_iniciales, len(df)
    )
    return df


def generar_reporte(df: pd.DataFrame, logger: logging.Logger) -> None:
    df.to_csv(SALIDA / "ventas_consolidadas.csv", index=False)

    total = df["ventas"].sum()
    operaciones = len(df)
    ticket = df["ventas"].mean()
    por_producto = df.groupby("producto")["ventas"].sum().sort_values(ascending=False)
    por_canal = df.groupby("canal")["ventas"].sum().sort_values(ascending=False)

    plt.figure(figsize=(8, 4))
    por_producto.sort_values().plot(kind="barh", color="#2563eb")
    plt.title("Ventas por producto")
    plt.xlabel("Ventas")
    plt.tight_layout()
    plt.savefig(SALIDA / "ventas_por_producto.png", dpi=120)
    plt.close()

    filas_productos = "".join(
        f"<tr><td>{producto}</td><td>${valor:,.0f}</td></tr>"
        for producto, valor in por_producto.items()
    )
    filas_canales = "".join(
        f"<tr><td>{canal}</td><td>${valor:,.0f}</td></tr>"
        for canal, valor in por_canal.items()
    )
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Reporte semanal de ventas</title>
<style>
  body {{ font-family: Segoe UI, Arial, sans-serif; max-width: 760px; margin: 2rem auto; color: #1f2933; }}
  h1 {{ color: #102a43; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; }}
  th, td {{ border: 1px solid #d9e2ec; padding: .5rem .7rem; text-align: left; }}
  th {{ background: #e8f0fe; }}
  .kpi {{ display: flex; gap: 1rem; flex-wrap: wrap; }}
  .kpi div {{ background: #f5f7fa; border: 1px solid #d9e2ec; border-radius: 8px; padding: .8rem 1rem; }}
  img {{ max-width: 100%; }}
</style>
</head>
<body>
<h1>Reporte semanal de ventas</h1>
<p>Generado automáticamente el {fecha} a partir de {df["fecha"].min():%Y-%m-%d} y {df["fecha"].max():%Y-%m-%d}.</p>
<div class="kpi">
  <div><strong>Ventas totales</strong><br>${total:,.0f}</div>
  <div><strong>Operaciones</strong><br>{operaciones:,}</div>
  <div><strong>Ticket promedio</strong><br>${ticket:,.0f}</div>
</div>
<h2>Ventas por producto</h2>
<table><tr><th>Producto</th><th>Ventas</th></tr>{filas_productos}</table>
<h2>Ventas por canal</h2>
<table><tr><th>Canal</th><th>Ventas</th></tr>{filas_canales}</table>
<h2>Gráfico</h2>
<img src="ventas_por_producto.png" alt="Ventas por producto">
</body>
</html>
"""
    (SALIDA / "reporte_semanal.html").write_text(html, encoding="utf-8")
    logger.info("Reporte generado en %s", SALIDA)


if __name__ == "__main__":
    log = configurar_log()
    try:
        datos = cargar_y_limpiar(log)
        generar_reporte(datos, log)
        log.info("Pipeline terminado con éxito")
    except Exception as error:
        log.exception("El pipeline falló: %s", error)
        raise
