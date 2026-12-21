"""
Genera todos los datasets de ejemplo del libro.

Uso (desde la raíz del proyecto):
    python scripts/generar_datos.py

Los datos son sintéticos y reproducibles (semilla fija). Se crean:
    datos/clientes_sucios.csv
    datos/ventas_mensuales.csv
    datos/ventas.csv
    datos/clientes.csv
    datos/clientes_abandono.csv
    datos/clientes_sql.csv, productos_sql.csv, ventas_sql.csv
    datos/tienda.db  (base SQLite para el capítulo 6)
    datos/ventas_semanales/ventas_2024_01.xlsx ... ventas_2024_04.xlsx
"""

from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
DATOS.mkdir(exist_ok=True)

rng = np.random.default_rng(42)


def crear_clientes_sucios() -> None:
    """Dataset con errores típicos para el capítulo 4."""
    filas = [
        ("Laura Gómez", "28", "Bogotá", "2022/05/25"),
        ("Pedro Duarte", "", "bgta", "05-01-2022"),
        ("laura gomez", "28", "BOGOTÁ", "25.05.2022"),
        ("JUAN RODRIGUEZ", "300", "Medellín", "2022/04/15"),
        ("Pedro Duarte", "", "Bgta", "05/01/2022"),
    ]
    df = pd.DataFrame(filas, columns=["nombre_cliente", "edad", "ciudad", "fecha_registro"])
    df.to_csv(DATOS / "clientes_sucios.csv", index=False)


def crear_ventas_mensuales() -> None:
    """Ventas por mes y canal para los capítulos 7, 8 y 9."""
    datos = {
        "Ene": (50000, 65000),
        "Feb": (48000, 70000),
        "Mar": (52000, 74000),
        "Abr": (45000, 68000),
        "May": (53000, 76000),
        "Jun": (55000, 79000),
        "Jul": (50000, 72000),
        "Ago": (49000, 71000),
        "Sep": (56000, 80000),
        "Oct": (58000, 83000),
        "Nov": (62000, 90000),
        "Dic": (70000, 98000),
    }
    filas = []
    for mes, (tienda, online) in datos.items():
        filas.append({"mes": mes, "canal": "Tienda", "ventas": tienda})
        filas.append({"mes": mes, "canal": "Online", "ventas": online})
    pd.DataFrame(filas).to_csv(DATOS / "ventas_mensuales.csv", index=False)


def crear_ventas() -> None:
    """Ventas diarias de 2024 para los capítulos 10, 11 y el dashboard."""
    productos = {
        "Café molido": ("Bebidas", 18000),
        "Té verde": ("Bebidas", 12000),
        "Chocolate": ("Bebidas", 9500),
        "Galletas": ("Snacks", 6500),
        "Maní": ("Snacks", 5000),
        "Barra de cereal": ("Snacks", 4200),
        "Taza artesanal": ("Accesorios", 35000),
        "Prensa francesa": ("Accesorios", 85000),
    }
    ciudades = ["Bogotá", "Medellín", "Cali", "Barranquilla"]
    canales = ["Tienda", "Online"]
    fechas = pd.date_range("2024-01-01", "2024-12-31", freq="D")
    n = 400
    elegidos = rng.choice(fechas, size=n)
    nombres = list(productos.keys())
    filas = []
    for i in range(n):
        producto = nombres[rng.integers(0, len(nombres))]
        categoria, precio = productos[producto]
        cantidad = int(rng.integers(1, 11))
        filas.append(
            {
                "id_venta": 1000 + i,
                "fecha": pd.Timestamp(elegidos[i]).strftime("%Y-%m-%d"),
                "producto": producto,
                "categoria": categoria,
                "ciudad": ciudades[rng.integers(0, len(ciudades))],
                "canal": canales[rng.integers(0, len(canales))],
                "cantidad": cantidad,
                "precio_unitario": precio,
                "ventas": cantidad * precio,
            }
        )
    df = pd.DataFrame(filas).sort_values("fecha").reset_index(drop=True)
    df.to_csv(DATOS / "ventas.csv", index=False)


def crear_clientes() -> None:
    """Clientes para estadística descriptiva y EDA (capítulos 10 y 11)."""
    n = 200
    ciudades = ["Bogotá", "Medellín", "Cali", "Barranquilla"]
    canales = ["Tienda", "Online"]
    edad = rng.integers(18, 71, size=n)
    frecuencia = rng.integers(1, 13, size=n)
    gasto_base = rng.gamma(shape=4, scale=45000, size=n)
    gasto = gasto_base + (edad - 18) * 800 + frecuencia * 2500
    df = pd.DataFrame(
        {
            "cliente_id": range(1, n + 1),
            "edad": edad,
            "ciudad": rng.choice(ciudades, size=n),
            "canal": rng.choice(canales, size=n),
            "total_compra": np.round(gasto, -2),
            "frecuencia_mensual": frecuencia,
        }
    )
    df.to_csv(DATOS / "clientes.csv", index=False)


def crear_clientes_abandono() -> None:
    """Clientes con etiqueta de abandono para el capítulo 12 y el proyecto final."""
    n = 400
    edad = rng.integers(18, 71, size=n)
    frecuencia = rng.integers(1, 21, size=n)
    meses_activo = rng.integers(1, 37, size=n)
    reclamos = rng.integers(0, 6, size=n)
    canal = rng.choice(["Tienda", "Online"], size=n)

    # Probabilidad de abandono: más frecuencia y más antigüedad reducen el riesgo;
    # más reclamos y canal Online lo aumentan.
    logit = (
        -0.4
        - 0.18 * frecuencia
        - 0.05 * meses_activo
        + 0.55 * reclamos
        + 0.7 * (canal == "Online")
        + 0.01 * (edad - 40)
    )
    prob = 1 / (1 + np.exp(-logit))
    abandono = (rng.random(n) < prob).astype(int)

    df = pd.DataFrame(
        {
            "cliente_id": range(1, n + 1),
            "edad": edad,
            "frecuencia_compra": frecuencia,
            "meses_activo": meses_activo,
            "reclamos": reclamos,
            "canal": canal,
            "abandono": abandono,
        }
    )
    df.to_csv(DATOS / "clientes_abandono.csv", index=False)


def crear_datos_sql() -> None:
    """Tablas para el capítulo 6 (CSV + base SQLite)."""
    clientes = pd.DataFrame(
        {
            "id_cliente": [1, 2, 3, 4, 5, 6],
            "nombre": ["Laura Gómez", "Pedro Ruiz", "Ana Torres", "Luis Pérez", "Marta Díaz", "Carlos Ríos"],
            "ciudad": ["Bogotá", "Medellín", "Cali", "Bogotá", "Medellín", "Cali"],
            "edad": [28, 45, 19, 34, 52, 41],
        }
    )
    productos = pd.DataFrame(
        {
            "id_producto": [1, 2, 3, 4],
            "nombre": ["Café molido", "Té verde", "Galletas", "Prensa francesa"],
            "categoria": ["Bebidas", "Bebidas", "Snacks", "Accesorios"],
            "precio": [18000, 12000, 6500, 85000],
        }
    )
    ventas = pd.DataFrame(
        {
            "id_venta": list(range(101, 121)),
            "id_cliente": [1, 1, 2, 3, 1, 4, 5, 2, 6, 3, 1, 4, 2, 5, 6, 1, 3, 4, 2, 5],
            "id_producto": [1, 3, 2, 1, 4, 3, 1, 2, 3, 4, 1, 2, 3, 1, 4, 2, 1, 3, 4, 2],
            "cantidad": [2, 1, 3, 1, 1, 2, 4, 1, 2, 1, 3, 2, 1, 2, 1, 1, 2, 3, 1, 2],
            "fecha": [
                "2024-01-05", "2024-01-07", "2024-01-10", "2024-01-12", "2024-01-15",
                "2024-01-18", "2024-01-20", "2024-01-22", "2024-01-25", "2024-01-28",
                "2024-02-02", "2024-02-05", "2024-02-08", "2024-02-11", "2024-02-14",
                "2024-02-17", "2024-02-20", "2024-02-23", "2024-02-26", "2024-02-28",
            ],
        }
    )
    clientes.to_csv(DATOS / "clientes_sql.csv", index=False)
    productos.to_csv(DATOS / "productos_sql.csv", index=False)
    ventas.to_csv(DATOS / "ventas_sql.csv", index=False)

    import sqlite3

    db = DATOS / "tienda.db"
    if db.exists():
        db.unlink()
    con = sqlite3.connect(db)
    clientes.to_sql("clientes", con, index=False)
    productos.to_sql("productos", con, index=False)
    ventas.to_sql("ventas", con, index=False)
    con.close()


def crear_ventas_semanales() -> None:
    """Archivos Excel mensuales para el capítulo 16 (automatización)."""
    carpeta = DATOS / "ventas_semanales"
    carpeta.mkdir(exist_ok=True)
    productos = [("Café molido", 18000), ("Té verde", 12000), ("Galletas", 6500), ("Prensa francesa", 85000)]
    canales = ["Tienda", "Online"]
    for mes in range(1, 5):
        fechas = pd.date_range(f"2024-{mes:02d}-01", periods=28, freq="D")
        filas = []
        for fecha in fechas:
            producto, precio = productos[rng.integers(0, len(productos))]
            cantidad = int(rng.integers(1, 8))
            filas.append(
                {
                    "fecha": fecha.strftime("%Y-%m-%d"),
                    "producto": producto,
                    "canal": canales[rng.integers(0, len(canales))],
                    "cantidad": cantidad,
                    "precio_unitario": precio,
                    "ventas": cantidad * precio,
                }
            )
        pd.DataFrame(filas).to_excel(carpeta / f"ventas_2024_{mes:02d}.xlsx", index=False)


if __name__ == "__main__":
    crear_clientes_sucios()
    crear_ventas_mensuales()
    crear_ventas()
    crear_clientes()
    crear_clientes_abandono()
    crear_datos_sql()
    crear_ventas_semanales()
    print("Datos generados en:", DATOS)
    for archivo in sorted(DATOS.rglob("*")):
        if archivo.is_file():
            print(" -", archivo.relative_to(RAIZ))
