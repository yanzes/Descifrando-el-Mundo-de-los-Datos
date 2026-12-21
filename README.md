# 📘 Descifrando el Mundo de los Datos

Guía práctica y visual para analizar datos con sentido común. Este repositorio contiene el libro completo (Markdown y HTML), los datasets de ejemplo, los notebooks de práctica, un dashboard y los scripts de automatización.

## Contenido

| Carpeta | Qué contiene |
|---|---|
| `libro/` | El libro en Markdown, HTML, PDF (formato 6 × 9) y EPUB, más la portada y los estilos en `libro/assets/` |
| `datos/` | Datasets CSV, archivos Excel y la base SQLite `tienda.db` |
| `notebooks/` | 9 notebooks ejecutados y listos para practicar |
| `dashboard/` | Dashboard interactivo de ventas con Dash + Plotly |
| `scripts/` | Generación de datos, verificación del código, construcción del libro y automatización |
| `reportes/` | Salida del pipeline de automatización (se crea al ejecutarlo) |

## Inicio rápido

```bash
# 1. Crear y activar un entorno virtual (opcional pero recomendado)
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux / macOS

# 2. Instalar librerías
pip install -r requirements.txt

# 3. Regenerar los datos (opcional: ya vienen incluidos)
python scripts/generar_datos.py

# 4. Abrir los notebooks
jupyter notebook
```

## Libro

- **Leer en el navegador:** abre `libro/index.html` (portada, índice enlazado y capítulos).
- **PDF tipo libro:** `libro/descifrando-el-mundo-de-los-datos.pdf` (6 × 9 pulgadas, 160 páginas, portada, página de derechos, índice con números de página, encabezado y pie).
- **PDF de tapa blanda para KDP:** `libro/descifrando-el-mundo-de-los-datos-tapa-blanda.pdf` (interior 6 × 9 pulgadas sin portada, 159 páginas, fuentes incrustadas y metadatos; autor YANCO).
- **EPUB para e-readers:** `libro/descifrando-el-mundo-de-los-datos.epub` (autor YANCO, página de derechos).
- **Editar el contenido:** modifica los archivos `libro/00-portada.md` … `libro/07-anexos.md` y reconstruye:

```bash
python scripts/generar_portada.py   # convierte libro/assets/portada-fuente.webp en portada.jpg y portada.png
python scripts/build_libro.py       # Markdown + HTML + PDF
python scripts/build_epub.py        # EPUB
```

El PDF se arma con Google Chrome (o Edge) y PyMuPDF. Si cambias el texto, los estilos están en `libro/assets/estilo.css`.

## Notebooks

| Notebook | Capítulos | Tema |
|---|---|---|
| `01_preguntas_y_datos.ipynb` | 2–3 | Preguntas y exploración inicial |
| `02_limpieza_datos.ipynb` | 4 | Limpieza de `clientes_sucios.csv` |
| `03_transformacion.ipynb` | 5 | Codificación, agrupación y escalado |
| `04_sql_basico.ipynb` | 6 | SQL con SQLite |
| `05_visualizacion.ipynb` | 7–8 | Matplotlib, Seaborn y Plotly |
| `06_estadistica_descriptiva.ipynb` | 10 | Medidas y correlación |
| `07_eda.ipynb` | 11 | Análisis exploratorio completo |
| `08_analisis_predictivo.ipynb` | 12 | Regresión logística y Random Forest |
| `09_proyecto_final.ipynb` | Anexo E | Proyecto final guiado |

## Dashboard

```bash
python dashboard/app.py
```

Abre <http://127.0.0.1:8050>. Tiene filtros por ciudad y canal, KPIs y tres gráficos.

## Automatización

```bash
python scripts/automatizacion/pipeline_reporte.py
```

Combina los Excel de `datos/ventas_semanales/`, los limpia y genera un reporte HTML, un gráfico y un log en `reportes/`. Instrucciones para programarlo con cron o el Programador de tareas en `scripts/automatizacion/README.md`.

## Verificación

```bash
python scripts/verificar_codigo.py      # ejecuta todos los bloques Python del libro
python scripts/ejecutar_notebooks.py    # ejecuta los 9 notebooks y guarda sus salidas
```

## Datasets

| Archivo | Descripción | Se usa en |
|---|---|---|
| `datos/clientes_sucios.csv` | Clientes con errores típicos | Capítulo 4 |
| `datos/ventas_mensuales.csv` | Ventas por mes y canal | Capítulos 7–9 |
| `datos/ventas.csv` | 400 ventas diarias de 2024 | Capítulos 10–11, dashboard |
| `datos/clientes.csv` | 200 clientes | Capítulos 5, 10–11 |
| `datos/clientes_abandono.csv` | 400 clientes con etiqueta de abandono | Capítulo 12, Anexo E |
| `datos/tienda.db` | Base SQLite con `clientes`, `productos`, `ventas` | Capítulo 6 |
| `datos/ventas_semanales/*.xlsx` | 4 archivos mensuales | Capítulo 16 |

Los datos son sintéticos y se generan con semilla fija (`scripts/generar_datos.py`).

## Versiones probadas

pandas 3.1 · NumPy 2.5 · Matplotlib 3.11 · Seaborn 0.13 · Plotly 7 · scikit-learn 1.10 · Dash 4 · openpyxl 3.1 · Python 3.14.
