"""
Crea los notebooks de práctica del libro en la carpeta `notebooks/`.

Uso (desde la raíz del proyecto):
    python scripts/crear_notebooks.py
"""

from __future__ import annotations

from pathlib import Path

import nbformat as nbf

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "notebooks"
SALIDA.mkdir(exist_ok=True)


def md(texto: str):
    return nbf.v4.new_markdown_cell(texto.strip())


def code(texto: str):
    return nbf.v4.new_code_cell(texto.strip())


def guardar(nombre: str, celdas: list) -> None:
    nb = nbf.v4.new_notebook()
    nb["cells"] = celdas
    nb["metadata"] = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    }
    ruta = SALIDA / nombre
    nbf.write(nb, ruta)
    print("Creado:", ruta.relative_to(RAIZ))


# ---------------------------------------------------------------- 01
guardar(
    "01_preguntas_y_datos.ipynb",
    [
        md("""# 01 · Preguntas y datos (capítulos 2 y 3)

**Objetivo:** aprender a mirar un dataset con preguntas claras antes de analizarlo.

**Dataset:** `../datos/ventas.csv` (ventas diarias de 2024 de una tienda de café)."""),
        code("""import pandas as pd

df = pd.read_csv("../datos/ventas.csv")
print("Filas y columnas:", df.shape)
df.head()"""),
        md("""## 1. ¿Qué datos tengo?

Revisa columnas, tipos y valores únicos."""),
        code("""print(df.dtypes)
print()
for columna in ["producto", "categoria", "ciudad", "canal"]:
    print(columna, "->", sorted(df[columna].unique()))"""),
        md("""## 2. Del dato a la pregunta

Ejemplos de preguntas que este dataset puede responder:

| Tipo | Pregunta |
|---|---|
| Descriptiva | ¿Cuánto se vendió por ciudad en 2024? |
| Diagnóstica | ¿Por qué cayó la venta en abril? |
| Predictiva | ¿Cuánto se venderá en enero de 2025? |
| Prescriptiva | ¿Qué producto conviene promocionar en cada canal? |

**Ejercicio:** escribe aquí tres preguntas propias y clasifícalas por tipo. Después verifica que el dataset tenga las columnas necesarias para responderlas."""),
        code("""# Pregunta 1: ¿Qué ciudad generó más ventas?
df.groupby("ciudad")["ventas"].sum().sort_values(ascending=False)"""),
        code("""# Pregunta 2: ¿Qué canal vende más?
df.groupby("canal")["ventas"].sum()"""),
        md("""## 3. Contexto que falta

Anota qué información NO está en el dataset y haría falta para interpretarlo bien:

- ¿Los precios incluyen impuestos?
- ¿Hay devoluciones?
- ¿Qué significa cada canal?
- ¿Cómo se registró la fecha?"""),
    ],
)

# ---------------------------------------------------------------- 02
guardar(
    "02_limpieza_datos.ipynb",
    [
        md("""# 02 · Limpieza de datos (capítulo 4)

**Objetivo:** detectar y corregir problemas típicos de un dataset sucio.

**Dataset:** `../datos/clientes_sucios.csv`"""),
        code("""import unicodedata

import pandas as pd

df = pd.read_csv("../datos/clientes_sucios.csv")
df"""),
        md("## 1. Diagnóstico"),
        code("""print("Faltantes:")
print(df.isnull().sum())
print()
print("Duplicados exactos:", df.duplicated().sum())
print()
print("Ciudades únicas:", df["ciudad"].unique())
print("Fechas únicas:", df["fecha_registro"].tolist())
print("Edades:", df["edad"].tolist())"""),
        md("""## 2. Limpieza paso a paso

- Nombres en mayúsculas, sin espacios y sin tildes.
- Ciudad unificada con un diccionario.
- Edad convertida a número y validada en el rango 0–110.
- Fechas convertidas con `format="mixed"` y `dayfirst=True`.
- Duplicados eliminados."""),
        code("""def sin_acentos(texto):
    return "".join(
        c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c)
    )


df["nombre_cliente"] = df["nombre_cliente"].str.strip().str.upper().map(sin_acentos)
df["ciudad"] = df["ciudad"].str.strip().str.upper().replace(
    {"BGTA": "BOGOTÁ", "BOGOTA": "BOGOTÁ"}
)
df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
df.loc[(df["edad"] < 0) | (df["edad"] > 110), "edad"] = pd.NA
df["fecha_registro"] = pd.to_datetime(
    df["fecha_registro"], format="mixed", dayfirst=True
)
df = df.drop_duplicates().reset_index(drop=True)
df"""),
        md("## 3. Resultado"),
        code("""print("Clientes únicos:", len(df))
print(df["ciudad"].value_counts())
print()
print("Edades faltantes:", df["edad"].isna().sum())"""),
        md("""## Preguntas para cerrar

1. ¿Qué decisiones tomaste y por qué?
2. ¿Qué harías con la edad vacía de Pedro y la de Juan?
3. ¿Cómo documentarías los cambios para que otra persona repita el proceso?"""),
    ],
)

# ---------------------------------------------------------------- 03
guardar(
    "03_transformacion.ipynb",
    [
        md("""# 03 · Transformación y estandarización (capítulo 5)

**Objetivo:** preparar variables para analizar o modelar.

**Dataset:** `../datos/clientes.csv`"""),
        code("""import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.read_csv("../datos/clientes.csv")
df.head()"""),
        md("## 1. Agrupar una variable numérica en categorías"),
        code("""df["grupo_edad"] = pd.cut(
    df["edad"], bins=[17, 29, 49, 100], labels=["Joven", "Adulto", "Mayor"]
)
df["grupo_edad"].value_counts()"""),
        md("## 2. Codificar categorías (one-hot encoding)"),
        code("""df = pd.get_dummies(df, columns=["ciudad"], dtype=int)
df.filter(like="ciudad_").head()"""),
        md("## 3. Escalar variables numéricas"),
        code("""scaler = MinMaxScaler()
df["total_compra_norm"] = scaler.fit_transform(df[["total_compra"]])

estandarizador = StandardScaler()
df["total_compra_std"] = estandarizador.fit_transform(df[["total_compra"]])

df[["total_compra", "total_compra_norm", "total_compra_std"]].describe().round(2)"""),
        md("""## Preguntas para cerrar

1. ¿Qué diferencia hay entre normalizar y estandarizar?
2. ¿Por qué el escalador se ajusta con los datos de entrenamiento y no con todos los datos?
3. ¿Qué transformaciones no tendrían sentido en este dataset?"""),
    ],
)

# ---------------------------------------------------------------- 04
guardar(
    "04_sql_basico.ipynb",
    [
        md("""# 04 · SQL básico con SQLite (capítulo 6)

**Objetivo:** consultar la base `../datos/tienda.db` con SQL desde Python.

Tablas: `clientes`, `productos`, `ventas`."""),
        code("""import sqlite3

import pandas as pd

con = sqlite3.connect("../datos/tienda.db")


def consulta(sql):
    return pd.read_sql_query(sql, con)


for tabla in ["clientes", "productos", "ventas"]:
    print(tabla, "->", consulta(f"SELECT COUNT(*) AS n FROM {tabla}")["n"][0], "filas")"""),
        md("## 1. Consultas básicas"),
        code("""consulta("SELECT * FROM clientes")"""),
        code("""consulta("SELECT nombre, edad FROM clientes WHERE ciudad = 'Bogotá' ORDER BY edad DESC")"""),
        md("## 2. Agregaciones"),
        code("""consulta(\"\"\"
SELECT ciudad, COUNT(*) AS clientes, ROUND(AVG(edad), 1) AS edad_promedio
FROM clientes
GROUP BY ciudad
ORDER BY edad_promedio DESC
\"\"\")"""),
        md("## 3. JOIN: gasto total por cliente"),
        code("""consulta(\"\"\"
SELECT c.nombre, SUM(v.cantidad * p.precio) AS gasto_total
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY c.nombre
ORDER BY gasto_total DESC
\"\"\")"""),
        md("## 4. Caso práctico: las cuatro preguntas del capítulo"),
        code("""# 1. ¿Cuántas ventas se hicieron en febrero de 2024?
consulta(\"\"\"
SELECT COUNT(*) AS total_ventas
FROM ventas
WHERE fecha BETWEEN '2024-02-01' AND '2024-02-29'
\"\"\")"""),
        code("""# 2. ¿Cuál fue el producto más vendido (por cantidad)?
consulta(\"\"\"
SELECT p.nombre, SUM(v.cantidad) AS unidades
FROM ventas v
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY p.nombre
ORDER BY unidades DESC
LIMIT 1
\"\"\")"""),
        code("""# 3. ¿Cuál es el gasto total por ciudad?
consulta(\"\"\"
SELECT c.ciudad, SUM(v.cantidad * p.precio) AS gasto_total
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY c.ciudad
ORDER BY gasto_total DESC
\"\"\")"""),
        code("""# 4. ¿Qué clientes compraron más de 5 veces?
consulta(\"\"\"
SELECT c.nombre, COUNT(*) AS numero_compras
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
GROUP BY c.nombre
HAVING COUNT(*) > 5
ORDER BY numero_compras DESC
\"\"\")"""),
        md("""## Ejercicio

Escribe una consulta que devuelva el producto con mayor gasto total (importe, no cantidad) y otra que muestre las ventas por mes."""),
        code("""# Escribe aquí tus consultas
consulta(\"\"\"
SELECT p.nombre, SUM(v.cantidad * p.precio) AS ingreso_total
FROM ventas v
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY p.nombre
ORDER BY ingreso_total DESC
LIMIT 1
\"\"\")"""),
        code("""con.close()"""),
    ],
)

# ---------------------------------------------------------------- 05
guardar(
    "05_visualizacion.ipynb",
    [
        md("""# 05 · Visualización de datos (capítulos 7 y 8)

**Objetivo:** comparar Matplotlib, Seaborn y Plotly con los mismos datos.

**Datasets:** `../datos/ventas_mensuales.csv` y `../datos/ventas.csv`"""),
        code("""import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import seaborn as sns

ventas_mes = pd.read_csv("../datos/ventas_mensuales.csv")
ventas = pd.read_csv("../datos/ventas.csv")
ventas_mes.head()"""),
        md("## 1. Matplotlib: barras de ventas por canal"),
        code("""canal = ventas_mes.groupby("canal")["ventas"].sum()
plt.bar(canal.index, canal.values, color=["#2563eb", "#16a34a"])
plt.title("Ventas totales por canal en 2024")
plt.ylabel("Ventas")
plt.show()"""),
        md("## 2. Seaborn: evolución mensual por canal"),
        code("""plt.figure(figsize=(9, 4))
sns.lineplot(data=ventas_mes, x="mes", y="ventas", hue="canal", marker="o")
plt.title("Ventas mensuales por canal")
plt.show()"""),
        md("## 3. Seaborn: distribución de ventas diarias"),
        code("""plt.figure(figsize=(8, 4))
sns.histplot(ventas["ventas"], bins=30)
plt.title("Distribución de ventas diarias")
plt.show()"""),
        code("""plt.figure(figsize=(8, 4))
sns.boxplot(data=ventas, x="canal", y="ventas")
plt.title("Ventas por canal")
plt.show()"""),
        md("## 4. Plotly: gráfico interactivo"),
        code("""por_mes = ventas.assign(fecha=pd.to_datetime(ventas["fecha"]))
por_mes["mes"] = por_mes["fecha"].dt.to_period("M").astype(str)
serie = por_mes.groupby(["mes", "canal"], as_index=False)["ventas"].sum()

fig = px.line(serie, x="mes", y="ventas", color="canal", markers=True,
              title="Ventas por mes y canal (interactivo)")
fig.show()"""),
        md("""## Preguntas para cerrar

1. ¿Qué canal vendió más en total? ¿En qué mes fue mayor la diferencia?
2. ¿Qué gráfico usarías para mostrar la distribución de ventas y cuál para comparar productos?
3. Cambia el título de un gráfico para que cuente un hallazgo, no solo el tipo de gráfico."""),
    ],
)

# ---------------------------------------------------------------- 06
guardar(
    "06_estadistica_descriptiva.ipynb",
    [
        md("""# 06 · Estadística descriptiva (capítulo 10)

**Objetivo:** resumir y comparar datos antes de modelar.

**Datasets:** `../datos/clientes.csv` y `../datos/ventas.csv`"""),
        code("""import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

clientes = pd.read_csv("../datos/clientes.csv")
ventas = pd.read_csv("../datos/ventas.csv")
clientes.head()"""),
        md("## 1. Tendencia central y dispersión"),
        code("""resumen = pd.DataFrame({
    "media": [ventas["ventas"].mean(), clientes["total_compra"].mean()],
    "mediana": [ventas["ventas"].median(), clientes["total_compra"].median()],
    "desv_est": [ventas["ventas"].std(), clientes["total_compra"].std()],
    "min": [ventas["ventas"].min(), clientes["total_compra"].min()],
    "max": [ventas["ventas"].max(), clientes["total_compra"].max()],
}, index=["ventas", "total_compra"])
resumen.round(1)"""),
        md("""**Observa:** si la media es mucho mayor que la mediana, hay valores extremos que empujan la media hacia arriba."""),
        md("## 2. Comparar grupos"),
        code("""clientes.groupby("ciudad")["total_compra"].agg(["mean", "median", "std"]).round(0)"""),
        code("""plt.figure(figsize=(8, 4))
sns.boxplot(data=clientes, x="ciudad", y="total_compra")
plt.title("Gasto total por ciudad")
plt.show()"""),
        md("## 3. Correlación"),
        code("""clientes[["edad", "total_compra", "frecuencia_mensual"]].corr().round(2)"""),
        code("""plt.figure(figsize=(6, 4))
sns.heatmap(clientes.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Matriz de correlación")
plt.show()"""),
        md("""## Preguntas para cerrar

1. ¿Qué ciudad tiene el gasto más consistente? (Pista: la desviación estándar más baja).
2. ¿La edad se relaciona con el gasto? ¿Eso significa que la edad causa el gasto?
3. ¿Qué columna tiene valores atípicos? ¿Los revisarías con el equipo?"""),
    ],
)

# ---------------------------------------------------------------- 07
guardar(
    "07_eda.ipynb",
    [
        md("""# 07 · Análisis Exploratorio de Datos (capítulo 11)

**Objetivo:** recorrer un EDA completo y anotar hallazgos.

**Datasets:** `../datos/clientes.csv` y `../datos/ventas.csv`"""),
        code("""import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

clientes = pd.read_csv("../datos/clientes.csv")
ventas = pd.read_csv("../datos/ventas.csv")
print("clientes:", clientes.shape, "| ventas:", ventas.shape)"""),
        md("## 1. Conoce el dataset"),
        code("""print(clientes.dtypes)
print()
clientes.head()"""),
        code("""clientes.describe(include="all").T"""),
        md("## 2. Calidad: faltantes y duplicados"),
        code("""print("Nulos por columna:")
print(clientes.isnull().sum())
print()
print("Duplicados:", clientes.duplicated().sum())"""),
        md("## 3. Distribuciones univariantes"),
        code("""plt.figure(figsize=(8, 4))
sns.histplot(clientes["edad"], bins=15, kde=True)
plt.title("Distribución de edades")
plt.show()"""),
        code("""fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
sns.histplot(clientes["total_compra"], bins=20, ax=ejes[0])
ejes[0].set_title("Distribución del gasto total")
sns.boxplot(x=clientes["total_compra"], ax=ejes[1])
ejes[1].set_title("Boxplot del gasto total")
plt.tight_layout()
plt.show()"""),
        md("## 4. Relaciones entre variables"),
        code("""plt.figure(figsize=(7, 4))
sns.scatterplot(data=clientes, x="edad", y="total_compra", hue="canal")
plt.title("Edad vs. gasto total")
plt.show()"""),
        code("""plt.figure(figsize=(8, 4))
sns.boxplot(data=clientes, x="ciudad", y="total_compra", hue="canal")
plt.title("Gasto por ciudad y canal")
plt.show()"""),
        code("""plt.figure(figsize=(6, 4))
sns.heatmap(clientes.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlaciones")
plt.show()"""),
        md("## 5. Segmentación con groupby"),
        code("""resumen = (
    clientes.groupby(["ciudad", "canal"])
    .agg(clientes=("cliente_id", "count"), gasto_medio=("total_compra", "mean"))
    .round(0)
    .sort_values("gasto_medio", ascending=False)
)
resumen"""),
        md("## 6. EDA del dataset de ventas"),
        code("""print(ventas.groupby("producto")["ventas"].sum().sort_values(ascending=False))
print()
print(ventas.groupby("canal")["ventas"].sum())
print()
print(ventas["ventas"].describe().round(1))"""),
        code("""plt.figure(figsize=(8, 4))
sns.boxplot(data=ventas, x="categoria", y="ventas")
plt.title("Ventas por categoría")
plt.show()"""),
        md("""## Hallazgos (completa esta lista)

- Patrón 1:
- Patrón 2:
- Anomalía o duda:
- Hipótesis para investigar:

**Tip:** escribe cada hallazgo en una celda Markdown y acompáñalo con su gráfico."""),
    ],
)

# ---------------------------------------------------------------- 08
guardar(
    "08_analisis_predictivo.ipynb",
    [
        md("""# 08 · Introducción al análisis predictivo (capítulo 12)

**Objetivo:** entrenar y evaluar un modelo que prediga si un cliente abandona.

**Dataset:** `../datos/clientes_abandono.csv`

Variable objetivo: `abandono` (1 = abandonó, 0 = sigue activo)."""),
        code("""import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    recall_score,
)
from sklearn.model_selection import train_test_split

df = pd.read_csv("../datos/clientes_abandono.csv")
df.head()"""),
        md("## 1. Explorar la variable objetivo y las variables de entrada"),
        code("""print(df["abandono"].value_counts())
print()
print(df["abandono"].value_counts(normalize=True).round(3))
print()
df.describe().round(2)"""),
        md("## 2. Dividir en entrenamiento y prueba"),
        code("""X = df[["edad", "frecuencia_compra", "meses_activo", "reclamos"]]
y = df["abandono"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("Entrenamiento:", X_train.shape, "Prueba:", X_test.shape)"""),
        md("## 3. Regresión logística"),
        code("""logistica = LogisticRegression(max_iter=1000)
logistica.fit(X_train, y_train)
pred_log = logistica.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, pred_log), 3))
print("Recall de abandono:", round(recall_score(y_test, pred_log), 3))
print()
print(confusion_matrix(y_test, pred_log))
print()
print(classification_report(y_test, pred_log, target_names=["Activo", "Abandona"]))"""),
        md("""**Lee la matriz de confusión:** las filas son los valores reales y las columnas las predicciones. Los falsos negativos (abandona = 1, predijo 0) son los clientes que el modelo deja escapar."""),
        md("## 4. Regresión logística con clases balanceadas"),
        code("""logistica_bal = LogisticRegression(max_iter=1000, class_weight="balanced")
logistica_bal.fit(X_train, y_train)
pred_bal = logistica_bal.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, pred_bal), 3))
print("Recall de abandono:", round(recall_score(y_test, pred_bal), 3))
print()
print(classification_report(y_test, pred_bal, target_names=["Activo", "Abandona"]))"""),
        md("## 5. Random Forest"),
        code("""bosque = RandomForestClassifier(n_estimators=100, random_state=42)
bosque.fit(X_train, y_train)
pred_rf = bosque.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, pred_rf), 3))
print("Recall de abandono:", round(recall_score(y_test, pred_rf), 3))
print()
print(confusion_matrix(y_test, pred_rf))"""),
        md("## 6. Interpretar los coeficientes"),
        code("""coeficientes = pd.DataFrame({
    "variable": X.columns,
    "coeficiente": logistica.coef_[0],
}).sort_values("coeficiente", key=abs, ascending=False)
coeficientes"""),
        md("""## Conclusiones (completa)

- ¿Qué modelo elegirías y por qué?
- ¿Qué error cuesta más en este problema: falso positivo o falso negativo?
- ¿Qué variables aumentan o reducen el riesgo de abandono?
- ¿Qué límites tiene este análisis?"""),
    ],
)

# ---------------------------------------------------------------- 09
guardar(
    "09_proyecto_final.ipynb",
    [
        md("""# 09 · Proyecto final guiado: ¿qué clientes abandonarán?

**Objetivo:** aplicar todo el proceso: pregunta, datos, calidad, EDA, modelo, evaluación, recomendaciones y límites.

**Dataset:** `../datos/clientes_abandono.csv`

**Guía completa:** Anexo E del libro."""),
        md("""## 1. Contexto y decisión

Una empresa de servicios quiere reducir la pérdida de clientes. La gerencia necesita saber qué clientes tienen más riesgo de abandonar para contactarlos antes de que se vayan.

- **Pregunta:** ¿qué características se relacionan con el abandono y qué clientes tienen mayor riesgo?
- **Decisión:** priorizar una campaña de retención con presupuesto limitado.
- **Éxito:** detectar a la mayoría de los clientes que abandonan (recall alto) y dar recomendaciones accionables."""),
        code("""import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    recall_score,
)
from sklearn.model_selection import train_test_split

df = pd.read_csv("../datos/clientes_abandono.csv")
print("Filas y columnas:", df.shape)
df.head()"""),
        md("## 2. Calidad de los datos"),
        code("""print("Faltantes:")
print(df.isnull().sum())
print()
print("Duplicados:", df.duplicated().sum())
print()
df.describe().round(2)"""),
        md("""**Documenta aquí:** ¿hay faltantes?, ¿hay duplicados?, ¿los rangos son razonables?, ¿la variable objetivo está balanceada?"""),
        code("""df["abandono"].value_counts(normalize=True).round(3)"""),
        md("## 3. Análisis exploratorio"),
        code("""fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
sns.countplot(x="abandono", data=df, ax=ejes[0])
ejes[0].set_title("Abandono (0 = activo, 1 = abandonó)")
sns.boxplot(x="abandono", y="frecuencia_compra", data=df, ax=ejes[1])
ejes[1].set_title("Frecuencia de compra según abandono")
plt.tight_layout()
plt.show()"""),
        code("""plt.figure(figsize=(8, 4))
sns.boxplot(x="abandono", y="reclamos", data=df)
plt.title("Reclamos según abandono")
plt.show()"""),
        code("""plt.figure(figsize=(6, 4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlaciones entre variables numéricas")
plt.show()"""),
        code("""df.groupby("canal")["abandono"].agg(["mean", "count"]).round(3)"""),
        md("""### Hallazgos del EDA (completa)

- Los clientes que abandonan tienen…
- El canal con mayor tasa de abandono es…
- Las variables más relacionadas con el abandono son…"""),
        md("## 4. Preparar datos y entrenar modelos"),
        code("""X = df[["edad", "frecuencia_compra", "meses_activo", "reclamos"]]
y = df["abandono"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

logistica = LogisticRegression(max_iter=1000)
logistica.fit(X_train, y_train)
pred_log = logistica.predict(X_test)

logistica_bal = LogisticRegression(max_iter=1000, class_weight="balanced")
logistica_bal.fit(X_train, y_train)
pred_bal = logistica_bal.predict(X_test)

bosque = RandomForestClassifier(n_estimators=100, random_state=42)
bosque.fit(X_train, y_train)
pred_rf = bosque.predict(X_test)

resultados = pd.DataFrame({
    "modelo": ["Logística", "Logística balanceada", "Random Forest"],
    "accuracy": [
        accuracy_score(y_test, pred_log),
        accuracy_score(y_test, pred_bal),
        accuracy_score(y_test, pred_rf),
    ],
    "recall_abandono": [
        recall_score(y_test, pred_log),
        recall_score(y_test, pred_bal),
        recall_score(y_test, pred_rf),
    ],
})
resultados.round(3)"""),
        md("## 5. Evaluar e interpretar"),
        code("""print("Matriz de confusión (logística balanceada):")
print(confusion_matrix(y_test, pred_bal))
print()
print(classification_report(y_test, pred_bal, target_names=["Activo", "Abandona"]))"""),
        code("""pd.DataFrame({
    "variable": X.columns,
    "coeficiente": logistica.coef_[0],
}).sort_values("coeficiente", key=abs, ascending=False).round(3)"""),
        md("""## 6. Conclusiones y recomendaciones (completa)

1. **Hallazgo principal:**
2. **Modelo recomendado y por qué:**
3. **Recomendación 1:**
4. **Recomendación 2:**
5. **Recomendación 3:**
6. **Límites del análisis:**

**Reto:** agrega la variable `canal` con `pd.get_dummies` y compara los resultados."""),
        code("""# Reto adicional: incluir el canal como variable codificada
df2 = pd.get_dummies(df, columns=["canal"], dtype=int)
X2 = df2[["edad", "frecuencia_compra", "meses_activo", "reclamos", "canal_Online"]]
X2_train, X2_test, y2_train, y2_test = train_test_split(
    X2, y, test_size=0.2, random_state=42, stratify=y
)
modelo2 = LogisticRegression(max_iter=1000, class_weight="balanced")
modelo2.fit(X2_train, y2_train)
pred2 = modelo2.predict(X2_test)
print("Accuracy:", round(accuracy_score(y2_test, pred2), 3))
print("Recall de abandono:", round(recall_score(y2_test, pred2), 3))"""),
    ],
)
