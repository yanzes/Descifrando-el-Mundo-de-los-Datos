# Anexos

---

## Anexo A: Glosario de Términos

**Accuracy (exactitud).** Porcentaje de predicciones correctas de un modelo de clasificación.

**Algoritmo.** Conjunto de pasos ordenados para resolver un problema o hacer un cálculo.

**Análisis exploratorio de datos (EDA).** Proceso de examinar y visualizar un dataset antes de modelar, para entender su estructura, patrones y problemas.

**Análisis predictivo.** Uso de datos históricos y modelos para estimar resultados futuros o desconocidos.

**API (Application Programming Interface).** Interfaz que permite a un programa pedir datos o servicios a otro sistema.

**Aprendizaje automático (Machine Learning).** Rama de la inteligencia artificial que construye modelos que aprenden patrones a partir de datos.

**Atípico (outlier).** Valor que se aleja mucho del resto de los datos. Puede ser un error o un caso real.

**Base de datos relacional.** Conjunto de tablas relacionadas entre sí mediante llaves.

**Clasificación.** Tarea predictiva que asigna una categoría (por ejemplo, "abandona" o "no abandona").

**Correlación.** Medida entre -1 y 1 que indica la fuerza y dirección de la relación lineal entre dos variables. No implica causalidad.

**Dashboard (tablero de control).** Interfaz visual que resume indicadores clave y permite explorar datos con filtros.

**Data Analyst (analista de datos).** Perfil que interpreta datos, crea reportes y responde preguntas de negocio.

**Data Scientist (científico de datos).** Perfil que construye modelos predictivos y trabaja con datos complejos.

**DataFrame.** Estructura de datos en forma de tabla (filas y columnas) que usa la librería pandas.

**Dataset.** Conjunto de datos organizado, normalmente en una tabla o archivo.

**Desviación estándar.** Medida de cuánto se alejan los valores de su media. Está en la misma unidad que los datos.

**Distribución.** Forma en que se reparten los valores de una variable (simétrica, sesgada, etc.).

**Encoding (codificación).** Transformación de categorías de texto en números para que un modelo pueda usarlas.

**Entrenamiento (train).** Parte de los datos que se usa para que el modelo aprenda patrones.

**Escalado.** Transformación de variables numéricas para que tengan una escala comparable (por ejemplo, entre 0 y 1).

**Estandarización.** Transformación de una variable para que tenga media 0 y desviación estándar 1.

**F1 Score.** Media armónica entre precision y recall. Útil cuando las clases están desbalanceadas.

**Feature (variable o característica).** Columna de datos que se usa como entrada para un modelo.

**Imputación.** Rellenar valores faltantes con un valor calculado o una categoría especial.

**JOIN.** Operación de SQL que combina filas de dos o más tablas usando una columna en común.

**Jupyter Notebook.** Documento interactivo con celdas de código y texto, muy usado en análisis de datos.

**KPI (indicador clave de desempeño).** Métrica que mide el avance hacia un objetivo importante.

**Llave primaria.** Columna (o conjunto de columnas) que identifica de forma única cada fila de una tabla.

**Machine Learning (aprendizaje automático).** Ver *Aprendizaje automático*.

**Matriz de confusión.** Tabla que compara las predicciones de un modelo con los valores reales.

**Mediana.** Valor central de un conjunto de datos ordenados. Es menos sensible a atípicos que la media.

**Media (promedio).** Suma de los valores dividida entre la cantidad de valores.

**Modelo.** Representación simplificada de un fenómeno que se usa para explicar o predecir.

**Normalización.** Transformación de valores para que queden en un rango común, normalmente entre 0 y 1.

**Overfitting (sobreajuste).** Cuando un modelo memoriza los datos de entrenamiento y falla con datos nuevos.

**Pandas.** Librería de Python para manipular tablas de datos.

**Precision (precisión).** De todos los positivos que predijo el modelo, cuántos eran realmente positivos.

**Recall (sensibilidad).** De todos los positivos reales, cuántos detectó el modelo.

**Regresión lineal.** Modelo que estima un valor numérico continuo a partir de otras variables.

**Regresión logística.** Modelo que estima la probabilidad de un resultado binario (sí/no).

**Reproducibilidad.** Capacidad de otra persona de obtener los mismos resultados con los mismos datos y pasos.

**Scikit-learn.** Librería de Python para construir y evaluar modelos de aprendizaje automático.

**Seaborn.** Librería de Python para gráficos estadísticos, basada en Matplotlib.

**Sesgo.** Error sistemático que favorece o perjudica a un grupo o resultado. Puede venir de los datos, del método o de quien analiza.

**SQL.** Lenguaje para consultar y manipular bases de datos relacionales.

**Storytelling con datos.** Técnica para presentar hallazgos con una narrativa clara: contexto, análisis, hallazgo y recomendación.

**Test (prueba).** Parte de los datos que no se usa para entrenar, sino para evaluar el modelo.

**Validación cruzada.** Técnica que divide los datos en varias particiones para evaluar un modelo de forma más estable.

**Variable categórica.** Variable que representa categorías (ciudad, canal, producto).

**Variable numérica.** Variable que representa cantidades (edad, ventas, precio).

**Varianza.** Promedio de las diferencias al cuadrado respecto a la media.

---

## Anexo B: Herramientas y Librerías Recomendadas

### Entorno y lenguajes

| Herramienta | Para qué sirve | Cómo instalar o conseguir | Capítulos |
|---|---|---|---|
| Python 3.10+ | Lenguaje base de los ejemplos | <https://www.python.org/downloads/> | 4–16 |
| Anaconda | Distribución que incluye Python, Jupyter y muchas librerías | <https://www.anaconda.com/download> | Intro, 14 |
| Jupyter Notebook | Escribir y ejecutar código con texto y gráficos | `pip install notebook` | 14 |
| Git | Guardar versiones de tu proyecto | <https://git-scm.com/downloads> | 13 |
| VS Code | Editor de código con soporte para notebooks | <https://code.visualstudio.com/> | 13–14 |

### Librerías de Python

| Librería | Para qué sirve | Instalación | Capítulos |
|---|---|---|---|
| pandas | Tablas, limpieza, agrupaciones, fechas | `pip install pandas` | 4–12 |
| NumPy | Cálculos numéricos y arreglos | `pip install numpy` | 5, 10 |
| Matplotlib | Gráficos base y exportación | `pip install matplotlib` | 7–8 |
| Seaborn | Gráficos estadísticos | `pip install seaborn` | 7–8, 10–11 |
| Plotly | Gráficos interactivos | `pip install plotly` | 8–9 |
| scikit-learn | Modelos, escalado, métricas | `pip install scikit-learn` | 5, 12 |
| openpyxl | Leer y escribir archivos Excel | `pip install openpyxl` | 16 |
| Dash | Dashboards interactivos en Python | `pip install dash` | 9 |
| requests | Consumir APIs | `pip install requests` | 3, 16 |
| papermill | Ejecutar notebooks automáticamente | `pip install papermill` | 16 |
| ydata-profiling | Reportes automáticos de EDA (opcional) | `pip install ydata-profiling` | 11 |
| sweetviz | Comparación visual de datasets (opcional) | `pip install sweetviz` | 11 |
| reportlab / weasyprint | Generar reportes PDF (opcional) | `pip install reportlab` | 16 |

> **Consejo:** instala las librerías dentro de un entorno virtual (`python -m venv .venv`) para no mezclar versiones entre proyectos.

### Herramientas sin código

| Herramienta | Para qué sirve | Costo | Capítulos |
|---|---|---|---|
| Excel / Google Sheets | Revisión rápida, validación, gráficos simples | Según versión | 4, 8 |
| OpenRefine | Limpieza visual de datos de texto | Gratis | 4 |
| Power BI Desktop | Dashboards en entornos Microsoft | Gratis (escritorio) | 8–9 |
| Tableau Public | Dashboards interactivos | Gratis con límites | 8–9 |
| Looker Studio | Dashboards web con datos de Google | Gratis | 9 |
| SQLite | Base de datos ligera para practicar SQL | Incluida con Python | 6 |

### Versiones usadas para probar este libro

| Librería | Versión probada |
|---|---|
| pandas | 3.1.x |
| NumPy | 2.5.x |
| Matplotlib | 3.11.x |
| Seaborn | 0.13.x |
| Plotly | 7.x |
| scikit-learn | 1.10.x |
| Dash | 4.x |
| openpyxl | 3.1.x |

Si una función se comporta distinto en tu versión, revisa la documentación oficial (Anexo C).

---

## Anexo C: Enlaces Útiles y Recursos Descargables

### Recursos del libro

Todos los archivos están en la carpeta del proyecto y en el repositorio de GitHub:

https://github.com/yanzes/Descifrando-el-Mundo-de-los-Datos

| Recurso | Ruta | Descripción |
|---|---|---|
| Libro en Markdown | `libro/` | Fuente editable del libro, un archivo por parte |
| Libro en HTML | `libro/index.html` | E-book para leer en el navegador, con portada, índice enlazado y capítulos |
| Libro en PDF | `libro/descifrando-el-mundo-de-los-datos.pdf` | E-book en formato 6 × 9 pulgadas, con portada, índice paginado y numeración |
| Libro en EPUB | `libro/descifrando-el-mundo-de-los-datos.epub` | Versión para e-readers (Kindle, Apple Books, Kobo y otros) |
| Datos sucios | `datos/clientes_sucios.csv` | Caso de limpieza del capítulo 4 |
| Ventas mensuales | `datos/ventas_mensuales.csv` | Gráficos de los capítulos 7, 8 y 9 |
| Ventas diarias | `datos/ventas.csv` | Estadística, EDA y dashboard |
| Clientes | `datos/clientes.csv` | Estadística descriptiva y EDA |
| Clientes con abandono | `datos/clientes_abandono.csv` | Modelo predictivo y proyecto final |
| Base SQLite | `datos/tienda.db` | Práctica de SQL del capítulo 6 |
| Ventas semanales | `datos/ventas_semanales/*.xlsx` | Automatización del capítulo 16 |
| Notebooks | `notebooks/` | Un notebook por capítulo práctico |
| Dashboard | `dashboard/app.py` | Dashboard interactivo con Dash |
| Scripts | `scripts/` | Generación de datos, verificación y automatización |

### Notebooks por capítulo

| Notebook | Capítulos | Qué practicas |
|---|---|---|
| `notebooks/01_preguntas_y_datos.ipynb` | 2–3 | Formular preguntas y explorar un dataset |
| `notebooks/02_limpieza_datos.ipynb` | 4 | Limpiar `clientes_sucios.csv` |
| `notebooks/03_transformacion.ipynb` | 5 | Codificar, agrupar y escalar variables |
| `notebooks/04_sql_basico.ipynb` | 6 | Consultas, agregaciones y joins con SQLite |
| `notebooks/05_visualizacion.ipynb` | 7–8 | Matplotlib, Seaborn y Plotly |
| `notebooks/06_estadistica_descriptiva.ipynb` | 10 | Media, mediana, dispersión y correlación |
| `notebooks/07_eda.ipynb` | 11 | EDA completo con `clientes.csv` y `ventas.csv` |
| `notebooks/08_analisis_predictivo.ipynb` | 12 | Regresión logística y Random Forest |
| `notebooks/09_proyecto_final.ipynb` | Anexo E | Proyecto final de principio a fin |

### Documentación oficial

- Python: <https://docs.python.org/es/3/>
- pandas: <https://pandas.pydata.org/docs/>
- NumPy: <https://numpy.org/doc/stable/>
- Matplotlib: <https://matplotlib.org/stable/>
- Seaborn: <https://seaborn.pydata.org/>
- Plotly: <https://plotly.com/python/>
- scikit-learn: <https://scikit-learn.org/stable/>
- Dash: <https://dash.plotly.com/>
- Jupyter: <https://docs.jupyter.org/>
- SQLite: <https://www.sqlite.org/docs.html>
- Git: <https://git-scm.com/doc>

### Datos abiertos y práctica

- Datos Abiertos Colombia: <https://www.datos.gov.co/>
- Datos Abiertos del Gobierno de España: <https://datos.gob.es/>
- Portal de datos abiertos de la Unión Europea: <https://data.europa.eu/>
- Kaggle (datasets y competencias): <https://www.kaggle.com/datasets>
- UCI Machine Learning Repository: <https://archive.ics.uci.edu/>
- Google Dataset Search: <https://datasetsearch.research.google.com/>
- Our World in Data: <https://ourworldindata.org/>

### Cursos y comunidades

- Kaggle Learn: <https://www.kaggle.com/learn>
- DataCamp: <https://www.datacamp.com/>
- Coursera: <https://www.coursera.org/>
- Khan Academy (estadística): <https://es.khanacademy.org/math/statistics-probability>
- Towards Data Science: <https://towardsdatascience.com/>
- Stack Overflow en español: <https://es.stackoverflow.com/>

### Libros recomendados

- *The Art of Data Science*, Roger D. Peng y Elizabeth Matsui (libro abierto: <https://bookdown.org/rdpeng/artofdatascience/>).
- *Python for Data Analysis*, Wes McKinney (3.ª edición, O'Reilly).
- *Storytelling with Data*, Cole Nussbaumer Knaflic (Wiley).
- *Naked Statistics*, Charles Wheelan (W. W. Norton).
- *Data Science for Business*, Foster Provost y Tom Fawcett (O'Reilly).

---

## Anexo D: Solucionario de Ejercicios Seleccionados

Las respuestas son sugerencias. Muchas preguntas abiertas admiten más de una solución correcta.

### Capítulo 2: Preguntar bien

**Ejercicio 1.** Reescribe "¿Cómo está el negocio?".

*Solución sugerida:* "¿Cómo variaron las ventas mensuales de los últimos seis meses por canal (tienda y online) y qué canal explica la mayor caída?" Es específica (variable, periodo, segmento) y se puede responder con datos.

**Ejercicio 2.** Pregunta predictiva.

*Solución sugerida:* "¿Qué clientes tienen más probabilidad de no renovar su suscripción el próximo mes?" Otra opción: "¿Cuántas unidades de café se venderán en diciembre según los últimos tres años?"

**Ejercicio 3.** Preguntas exploratorias con fecha, producto, precio, ciudad y canal.

*Soluciones sugeridas:*

- ¿Qué producto genera más ingresos en cada ciudad?
- ¿El canal online vende más que la tienda física en todos los meses?
- ¿Cómo cambia el precio promedio por producto a lo largo del tiempo?
- ¿Qué ciudad tiene el ticket promedio más alto?
- ¿Hay meses con caídas de ventas en algún canal?

### Capítulo 3: Fuentes, tipos y contexto

**Mini caso práctico.**

- *Tipo de datos:* estructurados. Nombre, fecha, producto, monto, canal y departamento son columnas con formato definido. El nombre y el producto son cualitativos; el monto es cuantitativo; la fecha es temporal.
- *Fuente probable:* el sistema de ventas o facturación de la empresa (fuente interna).
- *Contexto necesario:* ¿el monto incluye impuestos?, ¿en qué moneda está?, ¿el nombre es del comprador o del vendedor?, ¿hay devoluciones?, ¿el canal se registra siempre?, ¿qué periodo cubre?, ¿hay datos personales que requieran protección?

### Capítulo 4: Limpieza de datos

**Ejercicio.** Limpia `datos/clientes_sucios.csv` y responde: ¿cuántos clientes únicos quedan?, ¿qué problemas encontraste?

*Solución:* el código completo está en el capítulo 4 y en `notebooks/02_limpieza_datos.ipynb`. Resultado: quedan 3 clientes únicos (Laura Gómez, Pedro Duarte y Juan Rodríguez). Problemas: duplicados con distinta capitalización, ciudad escrita de tres formas, edad imposible (300), fechas en varios formatos y edades vacías.

```python
import unicodedata

import pandas as pd


def sin_acentos(texto):
    return "".join(
        c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c)
    )


df = pd.read_csv("datos/clientes_sucios.csv")
df["nombre_cliente"] = df["nombre_cliente"].str.strip().str.upper().map(sin_acentos)
df["ciudad"] = df["ciudad"].str.strip().str.upper().replace(
    {"BGTA": "BOGOTÁ", "BOGOTA": "BOGOTÁ"}
)
df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
df.loc[(df["edad"] < 0) | (df["edad"] > 110), "edad"] = pd.NA
df["fecha_registro"] = pd.to_datetime(df["fecha_registro"], format="mixed", dayfirst=True)
df = df.drop_duplicates().reset_index(drop=True)

print("Clientes únicos:", len(df))
df
```

### Capítulo 5: Transformación

**Ejercicio.** Con `datos/clientes.csv`, crea una columna `grupo_edad` (Joven: 18–29, Adulto: 30–49, Mayor: 50 o más), convierte `ciudad` en variables dummies y normaliza `total_compra` entre 0 y 1.

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

clientes = pd.read_csv("datos/clientes.csv")
clientes["grupo_edad"] = pd.cut(
    clientes["edad"], bins=[17, 29, 49, 100], labels=["Joven", "Adulto", "Mayor"]
)
clientes = pd.get_dummies(clientes, columns=["ciudad"], dtype=int)

scaler = MinMaxScaler()
clientes["total_compra_norm"] = scaler.fit_transform(clientes[["total_compra"]])
clientes.head()
```

### Capítulo 6: SQL

**Ejercicio.** Resuelve las cuatro preguntas del caso práctico usando `datos/tienda.db`.

```sql
-- 1. ¿Cuántas ventas se hicieron en total en febrero de 2024?
SELECT COUNT(*) AS total_ventas
FROM ventas
WHERE fecha BETWEEN '2024-02-01' AND '2024-02-29';

-- 2. ¿Cuál fue el producto más vendido (por cantidad)?
SELECT p.nombre, SUM(v.cantidad) AS unidades
FROM ventas v
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY p.nombre
ORDER BY unidades DESC
LIMIT 1;

-- 3. ¿Cuál es el gasto total por ciudad?
SELECT c.ciudad, SUM(v.cantidad * p.precio) AS gasto_total
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY c.ciudad
ORDER BY gasto_total DESC;

-- 4. ¿Qué clientes compraron más de 5 veces?
SELECT c.nombre, COUNT(*) AS numero_compras
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
GROUP BY c.nombre
HAVING COUNT(*) > 5
ORDER BY numero_compras DESC;
```

### Capítulo 7: Visualización

**Ejercicio guiado.** Con `datos/ventas_mensuales.csv`:

- El canal **Online** vende más que Tienda en todos los meses.
- Las ventas totales crecen de enero a diciembre, con una caída en abril.
- La mayor diferencia entre canales ocurre en diciembre (70.000 frente a 98.000).

```python
import pandas as pd

ventas = pd.read_csv("datos/ventas_mensuales.csv")
pivote = ventas.pivot(index="mes", columns="canal", values="ventas")
pivote["diferencia"] = pivote["Online"] - pivote["Tienda"]
pivote
```

### Capítulo 10: Estadística descriptiva

**Ejercicio.** Con `datos/clientes.csv`, calcula la media y la mediana de `total_compra` por ciudad y responde: ¿qué ciudad tiene el gasto más consistente?

```python
import pandas as pd

clientes = pd.read_csv("datos/clientes.csv")
resumen = clientes.groupby("ciudad")["total_compra"].agg(["mean", "median", "std"])
resumen
```

*Solución:* la ciudad con menor desviación estándar (`std`) es la más consistente. Compara también la media y la mediana: si son muy distintas, hay valores extremos que empujan la media.

### Capítulo 11: EDA

**Ejercicio.** Con `datos/ventas.csv`, responde: ¿qué producto genera más ingresos?, ¿qué canal vende más?, ¿hay ventas atípicas?

```python
import pandas as pd

ventas = pd.read_csv("datos/ventas.csv")
print(ventas.groupby("producto")["ventas"].sum().sort_values(ascending=False))
print()
print(ventas.groupby("canal")["ventas"].sum())
print()
print(ventas["ventas"].describe())
```

*Solución:* el producto con mayor suma de `ventas` es el que más ingresos genera (normalmente la prensa francesa, por su precio). El canal con mayor suma vende más. Para detectar atípicos, compara el máximo de `describe()` con el percentil 75: si está muy por encima, revisa esas filas con `ventas.nlargest(5, "ventas")`.

### Capítulo 12: Análisis predictivo

**Ejercicio.** Entrena una regresión logística con `datos/clientes_abandono.csv` usando `frecuencia_compra`, `meses_activo` y `reclamos`. Responde: ¿qué variable tiene más peso?

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("datos/clientes_abandono.csv")
X = df[["frecuencia_compra", "meses_activo", "reclamos"]]
y = df["abandono"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
modelo = LogisticRegression(max_iter=1000)
modelo.fit(X_train, y_train)
for nombre, coef in zip(X.columns, modelo.coef_[0]):
    print(f"{nombre}: {coef:.3f}")
```

*Solución:* el coeficiente con mayor valor absoluto es el que más pesa. En este dataset, `frecuencia_compra` suele tener un coeficiente negativo fuerte (más compras → menos abandono) y `reclamos` un coeficiente positivo (más reclamos → más abandono).

### Capítulo 16: Automatización

**Ejercicio.** Combina los cuatro archivos de `datos/ventas_semanales/` y calcula las ventas totales por producto.

```python
import glob
import pandas as pd

archivos = glob.glob("datos/ventas_semanales/ventas_*.xlsx")
df = pd.concat([pd.read_excel(f) for f in archivos], ignore_index=True)
df.groupby("producto")["ventas"].sum().sort_values(ascending=False)
```

*Solución:* el producto con mayor suma es el que más ingresos aporta en el periodo. El pipeline completo, que además genera un gráfico y un reporte, está en `scripts/automatizacion/pipeline_reporte.py`.

---

## Anexo E: Proyecto Final Guiado

### Título: ¿Qué clientes abandonarán? Un proyecto de principio a fin

**Objetivo:** aplicar todo lo aprendido en un proyecto completo: pregunta, datos, limpieza, EDA, modelo, evaluación, conclusiones y comunicación.

**Dataset:** [`datos/clientes_abandono.csv`](../datos/clientes_abandono.csv) (400 clientes).

**Notebook de apoyo:** [`notebooks/09_proyecto_final.ipynb`](../notebooks/09_proyecto_final.ipynb).

### Paso 1: Entender el problema y la decisión

Una empresa de servicios quiere reducir la pérdida de clientes. La gerencia necesita saber **qué clientes tienen más riesgo de abandonar** para contactarlos antes de que se vayan.

- **Pregunta:** ¿qué características de un cliente se relacionan con el abandono y qué clientes tienen mayor riesgo?
- **Decisión que habilita:** priorizar una campaña de retención con presupuesto limitado.
- **Éxito:** detectar a la mayoría de los clientes que abandonan (recall alto), entender qué variables se relacionan con el abandono y proponer recomendaciones accionables. Un accuracy alto con un recall bajo no sirve: significa que el modelo deja escapar a muchos clientes que sí se van.

### Paso 2: Conocer los datos

| Columna | Tipo | Descripción |
|---|---|---|
| `cliente_id` | Identificador | Número único de cliente |
| `edad` | Numérica | Edad en años |
| `frecuencia_compra` | Numérica | Compras en el último año |
| `meses_activo` | Numérica | Antigüedad como cliente |
| `reclamos` | Numérica | Reclamos registrados |
| `canal` | Categórica | Tienda u Online |
| `abandono` | Binaria | 1 = abandonó, 0 = sigue activo |

```python
import pandas as pd

df = pd.read_csv("datos/clientes_abandono.csv")
print("Filas y columnas:", df.shape)
print(df.dtypes)
df.head()
```

### Paso 3: Revisar calidad y limpiar

```python
print("Valores faltantes por columna:")
print(df.isnull().sum())
print("\nDuplicados:", df.duplicated().sum())
print("\nResumen:")
df.describe()
```

**Preguntas para documentar:** ¿hay faltantes?, ¿hay duplicados?, ¿los rangos son razonables?, ¿la variable `abandono` está balanceada?

```python
df["abandono"].value_counts(normalize=True).round(3)
```

### Paso 4: Análisis exploratorio

```python
import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(x="abandono", data=df)
plt.title("Distribución de abandono (0 = activo, 1 = abandonó)")
plt.show()
```

```python
sns.boxplot(x="abandono", y="frecuencia_compra", data=df)
plt.title("Frecuencia de compra según abandono")
plt.show()
```

```python
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlaciones entre variables numéricas")
plt.show()
```

```python
df.groupby("canal")["abandono"].mean().round(3)
```

**Hallazgos esperados:** los clientes que abandonan suelen tener menos frecuencia de compra, menos meses activos y más reclamos. El canal Online suele mostrar una tasa de abandono mayor.

> **Observa el desbalance:** aproximadamente 1 de cada 3 clientes del dataset abandonó. Un modelo que prediga siempre "activo" tendría un accuracy alto pero un recall de 0 para los abandonos. Por eso hay que mirar precision, recall y F1, no solo accuracy.

### Paso 5: Preparar los datos y entrenar modelos

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

X = df[["edad", "frecuencia_compra", "meses_activo", "reclamos"]]
y = df["abandono"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

logistica = LogisticRegression(max_iter=1000)
logistica.fit(X_train, y_train)
pred_log = logistica.predict(X_test)

# Versión con pesos balanceados: mejora el recall de la clase minoritaria
logistica_bal = LogisticRegression(max_iter=1000, class_weight="balanced")
logistica_bal.fit(X_train, y_train)
pred_bal = logistica_bal.predict(X_test)

bosque = RandomForestClassifier(n_estimators=100, random_state=42)
bosque.fit(X_train, y_train)
pred_rf = bosque.predict(X_test)

print("Regresión logística:", round(accuracy_score(y_test, pred_log), 3))
print("Regresión logística balanceada:", round(accuracy_score(y_test, pred_bal), 3))
print("Random Forest:", round(accuracy_score(y_test, pred_rf), 3))
```

> **Compara:** la versión balanceada suele bajar un poco el accuracy y subir bastante el recall de los clientes que abandonan. En un caso real, decide qué error te cuesta más: dejar ir a un cliente o contactar de más a alguien que no se iba.

### Paso 6: Evaluar e interpretar

```python
print("Matriz de confusión (regresión logística):")
print(confusion_matrix(y_test, pred_log))
print()
print(classification_report(y_test, pred_log, target_names=["Activo", "Abandona"]))
```

```python
for nombre, coef in zip(X.columns, logistica.coef_[0]):
    print(f"{nombre}: {coef:.3f}")
```

**Preguntas para responder en tus conclusiones:**

- ¿Qué modelo tiene mejor accuracy? ¿Basta el accuracy para elegir?
- ¿Qué pasa si el modelo no detecta a los clientes que abandonan (falsos negativos)?
- ¿Qué variables aumentan o reducen el riesgo?
- ¿Qué límites tiene el análisis? (datos sintéticos, una sola foto en el tiempo, sin variables de satisfacción, etc.)

### Paso 7: Convertir hallazgos en recomendaciones

Escribe 3 recomendaciones concretas. Ejemplo:

1. Contactar a los clientes con 3 o más reclamos y baja frecuencia de compra.
2. Revisar la experiencia del canal Online, donde la tasa de abandono es mayor.
3. Medir el resultado de la campaña con un grupo de control para saber si realmente reduce el abandono.

### Paso 8: Entregables

- Notebook documentado con el análisis completo.
- Resumen ejecutivo de una página con contexto, hallazgo, recomendación y límites.
- Opcional: un dashboard con los indicadores principales.

### Rúbrica de evaluación

| Criterio | Insuficiente | Aceptable | Excelente |
|---|---|---|---|
| Pregunta y contexto | No hay pregunta clara | Pregunta clara pero sin decisión asociada | Pregunta clara, decisión y criterio de éxito definidos |
| Calidad de datos | No revisa faltantes ni duplicados | Revisa y documenta | Revisa, documenta y justifica cada decisión |
| EDA | Solo muestra gráficos | Gráficos con interpretación | Hallazgos claros y conectados con la pregunta |
| Modelo | Entrena sin evaluar | Entrena y compara métricas | Compara, interpreta errores y explica límites |
| Comunicación | Resultados sin conclusión | Conclusión clara | Recomendaciones accionables y límites honestos |
| Reproducibilidad | No se puede ejecutar | Se ejecuta con ayuda | Se ejecuta de principio a fin y está documentado |

### Retos adicionales

1. Agrega la variable `canal` al modelo usando `pd.get_dummies` y compara el resultado.
2. Prueba distintos valores de `test_size` y `random_state`. ¿Cambia mucho el accuracy?
3. Calcula la matriz de confusión del Random Forest y compárala con la de la regresión logística.
4. Escribe una función que reciba los datos de un cliente nuevo y devuelva su probabilidad de abandono.
5. Crea un dashboard en `dashboard/app.py` con los indicadores del proyecto.

¡Felicitaciones! Completaste un proyecto de datos de principio a fin. Ese es el tipo de trabajo que puedes mostrar en tu portafolio.
