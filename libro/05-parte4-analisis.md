# Parte IV – Análisis Exploratorio y Predictivo

---

## Capítulo 10: Estadística Descriptiva Aplicada

> "La estadística no es solo números: es el arte de resumir el mundo en patrones, sin perder el contexto."

### ¿Qué es la estadística descriptiva?

La **estadística descriptiva** es el conjunto de técnicas que se utilizan para **resumir, organizar y describir** un conjunto de datos. Es el primer paso cuando abrimos un dataset, mucho antes de modelar o predecir.

Sirve para:

- Entender las características generales de los datos.
- Identificar tendencias, promedios y variaciones.
- Detectar valores extremos.
- Comparar variables entre sí.
- Generar hipótesis para análisis posteriores.

Es la lupa que te ayuda a leer entre líneas en una hoja de cálculo.

### ¿Por qué es importante?

En cualquier análisis serio, no puedes saltarte este paso. Un gráfico sin análisis estadístico puede verse bien, pero puede **ocultar anomalías, promedios engañosos o dispersión crítica**.

**Ejemplo clásico:** dos productos tienen ventas promedio de $100.000.

- Producto A: vende todos los días $100.000 exactos.
- Producto B: un día vende $400.000 y los otros tres días no vende nada.

Sin estadística descriptiva, pensaríamos que son iguales. Pero la dispersión, la desviación y el rango nos cuentan otra historia.

### Medidas de tendencia central

Las medidas de tendencia central resumen el valor **"típico"** o representativo de una variable.

**Media (promedio).** La suma de todos los valores dividida entre la cantidad de elementos.

```python
import pandas as pd

df = pd.read_csv("datos/ventas.csv")
df["ventas"].mean()
```

Ejemplo: ventas semanales `[100, 100, 100, 100]` → media 100. Ventas `[0, 0, 0, 400]` → media 100 también… pero ¿es representativo?

*Ventaja:* fácil de calcular. *Desventaja:* muy sensible a valores extremos.

**Mediana.** El valor central cuando los datos están ordenados. Mucho más **robusta** ante valores atípicos.

```python
df["ventas"].median()
```

Ejemplo: ventas `[0, 0, 0, 400]` → mediana 0. Ventas `[100, 200, 300]` → mediana 200.

*Ventaja:* buena para distribuciones sesgadas. *Uso común:* ingresos, precios de propiedades, edad de usuarios.

**Moda.** El valor que más se repite en un conjunto.

```python
df["producto"].mode()
```

Ejemplo: productos `["A", "A", "B", "C", "A"]` → moda "A". *Útil para:* datos categóricos o identificar productos estrella.

### Medidas de dispersión

Las medidas de dispersión indican **cuánto varían los datos** respecto a la media o entre sí. Nos dicen si los datos son "consistentes" o "inestables".

**Rango.** Diferencia entre el valor máximo y el mínimo.

```python
df["ventas"].max() - df["ventas"].min()
```

*Cuidado:* se basa solo en dos valores y es sensible a atípicos.

**Varianza.** Promedio de las diferencias al cuadrado respecto a la media. No es tan intuitiva, pero es necesaria para cálculos posteriores.

```python
df["ventas"].var()
```

**Desviación estándar.** Raíz cuadrada de la varianza. Representa la variación en la misma unidad original.

```python
df["ventas"].std()
```

- Desviación = 0 → todos los valores son iguales.
- Desviación alta → los valores fluctúan mucho.

Si la media son 100 clientes y la desviación estándar es 30, es habitual que las visitas se muevan cerca de 70 a 130 (aproximadamente una desviación por debajo y por encima de la media). Es una referencia útil, no una regla exacta para todos los datos.

### Distribuciones: cómo se comportan los datos

Una **distribución** es la forma en que se dispersan los valores de una variable. Pueden ser:

- **Simétrica:** distribución similar a ambos lados de la media. Ejemplo: altura de personas adultas.
- **Sesgada a la derecha (positiva):** muchos valores pequeños y pocos muy grandes. Ejemplo: ingresos, ventas online, clics publicitarios.
- **Sesgada a la izquierda (negativa):** muchos valores altos y pocos muy bajos. Ejemplo: edad de jubilación, número de hijos en algunos países.

Usar histogramas y boxplots ayuda a detectar esto visualmente.

### Correlación: ¿se relacionan tus variables?

La **correlación** es una medida estadística que indica **la fuerza y dirección de la relación** entre dos variables numéricas.

```python
df[["precio_unitario", "ventas"]].corr()
```

| Valor de correlación | Interpretación |
|---|---|
| 0.9 a 1.0 | Correlación positiva muy fuerte |
| 0.5 a 0.9 | Correlación positiva moderada a fuerte |
| 0.3 a 0.5 | Correlación positiva débil |
| -0.3 a 0.3 | Sin correlación o correlación muy débil |
| -0.5 a -0.3 | Correlación negativa débil |
| -0.9 a -0.5 | Correlación negativa moderada a fuerte |
| -1.0 a -0.9 | Correlación negativa muy fuerte |
| 1.0 / -1.0 | Correlación perfecta positiva / negativa |

Ejemplo:

- Más publicidad → más ventas → correlación positiva.
- Más precio → menos ventas → correlación negativa.

> **Ojo:** correlación no implica causalidad. Solo porque dos variables se muevan juntas, no significa que una cause la otra.

### Visualizaciones estadísticas recomendadas

| Objetivo | Visualización |
|---|---|
| Ver distribución de una variable | Histograma, boxplot |
| Comparar promedio por categoría | Gráfico de barras con barras de error |
| Relación entre dos variables | Scatter plot (diagrama de dispersión) |
| Ver correlaciones | Heatmap |

### Caso práctico

Supón que tienes un dataset de clientes con estas columnas: `edad`, `gasto_promedio_mensual`, `ciudad`, `nivel_educativo`. En el repositorio usamos [`datos/clientes.csv`](../datos/clientes.csv), con `total_compra` y `frecuencia_mensual`.

Preguntas que puedes responder con estadística descriptiva:

1. ¿Cuál es la edad promedio de los clientes?
2. ¿Hay muchas diferencias de edad entre ciudades?
3. ¿Qué ciudad tiene clientes más consistentes en gasto?
4. ¿Existen correlaciones entre edad y gasto promedio?

Todo eso se puede resolver con `.mean()`, `.std()`, `.groupby()`, `.corr()` y un par de gráficos bien elegidos.

```python
clientes = pd.read_csv("datos/clientes.csv")
clientes.describe()
```

```python
clientes.groupby("ciudad")["total_compra"].agg(["mean", "median", "std"])
```

### Buenas prácticas y errores comunes

**Buenas prácticas:**

- Siempre analiza la mediana junto a la media.
- Usa histogramas antes de asumir "normalidad".
- Compara entre grupos con `groupby()` + estadísticas.
- Usa `.describe()` en pandas como resumen rápido.

**Errores comunes:**

- Confiar ciegamente en la media sin entender los extremos.
- Asumir correlación como causalidad.
- No validar con visualización lo que los números dicen.

> **Practica tú:** abre [`notebooks/06_estadistica_descriptiva.ipynb`](../notebooks/06_estadistica_descriptiva.ipynb).

### Preguntas para reflexionar

1. ¿Alguna vez tomaste una decisión solo con un promedio sin ver la dispersión?
2. ¿Qué variable de tu vida podrías analizar con media, mediana y desviación estándar?
3. ¿Has visto relaciones falsas solo porque dos variables "parecían" ir juntas?

### Cierre del capítulo

La estadística descriptiva es la base de todo análisis serio. Antes de modelar, predecir o presentar, necesitas comprender qué está diciendo tu dataset.

> "Saber estadística no es saber fórmulas, es saber cuándo algo no tiene sentido."

En el siguiente capítulo aprenderás cómo explorar patrones, detectar anomalías, hacer visualizaciones avanzadas y empezar a generar hipótesis reales con datos reales.

---

## Capítulo 11: Análisis Exploratorio de Datos (EDA)

> "Antes de modelar, predecir o automatizar… explora. Porque el dato no solo responde: también sorprende."

### ¿Qué es el Análisis Exploratorio de Datos?

El **Análisis Exploratorio de Datos** (EDA, por sus siglas en inglés) es el proceso de examinar, visualizar y comprender un conjunto de datos antes de hacer cualquier inferencia, predicción o modelo. Su propósito es:

- Conocer la estructura del dataset.
- Descubrir patrones, tendencias o correlaciones.
- Detectar errores, valores atípicos o datos faltantes.
- Formular preguntas y generar hipótesis.
- Preparar el terreno para el análisis profundo o predictivo.

El EDA es como ser un arqueólogo de datos: vas escarbando con curiosidad, buscando pistas que te cuenten una historia.

### ¿Por qué es tan importante?

Porque **los datos nunca vienen "listos" para analizar**. Aunque los limpies y los transformes, siguen siendo una caja de sorpresas. El EDA te ayuda a:

- Evitar errores de interpretación.
- Identificar sesgos y problemas de calidad.
- Construir intuición sobre las variables.
- Elegir el modelo adecuado en etapas posteriores.
- Hacer que los datos "te hablen" antes de imponerles un objetivo.

### Herramientas para hacer EDA

En Python, el EDA se puede realizar con varias librerías:

| Herramienta | ¿Para qué sirve? |
|---|---|
| pandas | Descripción estadística, filtrado, agrupamientos |
| seaborn | Visualizaciones estadísticas |
| matplotlib | Visualización base |
| plotly | Gráficos interactivos |
| ydata-profiling | Reportes automáticos de EDA (antes se llamaba `pandas_profiling`) |
| sweetviz | Exploración comparativa de datasets |

> **Nota:** `ydata-profiling` y `sweetviz` son opcionales. Instálalas solo si quieres reportes automáticos: `pip install ydata-profiling sweetviz`.

### Paso a paso del EDA

**1. Conoce tu dataset**

```python
import pandas as pd

df = pd.read_csv("datos/clientes.csv")
print(df.shape)        # Tamaño: filas y columnas
print(df.dtypes)       # Tipos de datos
print(df.columns.tolist())  # Nombres de columnas
df.head()              # Primeras filas
```

```python
df.tail()              # Últimas filas
```

Pregúntate:

- ¿Cuántas filas y columnas hay?
- ¿Qué tipo de variables tengo (numéricas, categóricas, fechas)?
- ¿Hay columnas que parecen irrelevantes o duplicadas?

**2. Estadísticas básicas y valores faltantes**

```python
df.describe(include="all")
```

```python
df.isnull().sum()
```

```python
df.duplicated().sum()
```

Claves a observar:

- ¿Alguna columna tiene valores nulos que superan el 10 %?
- ¿Los valores mínimos o máximos son razonables?
- ¿Hay registros duplicados?

**3. Distribuciones univariantes.** Una variable a la vez: ¿cómo se comporta?

```python
import seaborn as sns
import matplotlib.pyplot as plt

sns.histplot(df["edad"])
plt.show()
```

```python
sns.boxplot(x=df["total_compra"])
plt.show()
```

Esto te ayuda a ver sesgos, concentración de datos, atípicos o valores extremos y si la variable está "bien distribuida".

**4. Cruces bivariantes (una variable frente a otra).** ¿Cómo se relaciona una variable con otra?

```python
sns.scatterplot(x="edad", y="total_compra", data=df)
plt.show()
```

```python
sns.boxplot(x="ciudad", y="total_compra", data=df)
plt.show()
```

Preguntas clave:

- ¿A mayor edad, hay más o menos gasto?
- ¿Qué ciudad tiene más variación en ventas?

**5. Relaciones multivariantes.** Cuando tienes más de dos variables en juego, necesitas formas más visuales de explorarlas.

```python
sns.pairplot(df[["edad", "total_compra", "frecuencia_mensual"]])
plt.show()
```

Esto te permite ver todas las combinaciones posibles de variables y buscar correlaciones, agrupamientos o rarezas.

**6. Correlaciones**

```python
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.show()
```

Una matriz de correlación es como un mapa de relaciones: te muestra qué variables se mueven juntas. Cuidado: correlación no es causalidad.

<figure class="figura">
<img src="assets/fig-heatmap-correlacion.png" alt="Mapa de calor de correlaciones entre variables numéricas de datos/clientes.csv" />
<figcaption><strong>Figura 11.1.</strong> Mapa de calor de correlaciones (<code>df.corr(numeric_only=True)</code>) de <code>datos/clientes.csv</code>. El rojo indica correlación positiva y el azul, correlación negativa. La diagonal vale 1,00 porque cada variable está correlacionada consigo misma; fuera de ella, los valores son bajos y no hay relaciones fuertes entre las variables numéricas.</figcaption>
</figure>

**7. Segmentación con `groupby()`.** Puedes comparar promedios, totales o conteos entre grupos:

```python
df.groupby("ciudad")["total_compra"].mean()
```

```python
df.groupby("canal")["total_compra"].std()
```

Esto es vital para analizar diferencias por categoría, región, producto, etc.

### Caso práctico: EDA con un dataset de ventas

Columnas de [`datos/ventas.csv`](../datos/ventas.csv): `id_venta`, `fecha`, `producto`, `categoria`, `ciudad`, `canal`, `cantidad`, `precio_unitario`, `ventas`.

Preguntas exploratorias que puedes hacer:

1. ¿Cuál es la distribución de las ventas?
2. ¿Hay diferencias de venta entre tienda y online?
3. ¿Qué producto genera más ingresos?
4. ¿Qué ciudad tiene mayor número de ventas?
5. ¿Existen ventas que se alejan mucho del promedio?

Visualmente puedes usar `histplot` para las ventas, `boxplot` para ventas por canal, `barplot` para productos y `heatmap` para correlaciones.

```python
ventas = pd.read_csv("datos/ventas.csv")
ventas.groupby("producto")["ventas"].sum().sort_values(ascending=False)
```

```python
sns.boxplot(x="canal", y="ventas", data=ventas)
plt.title("Ventas por canal")
plt.show()
```

### Tips para un EDA efectivo

- Explora con curiosidad, pero sin sobrecargarte de gráficos.
- Usa visualización y estadística en conjunto.
- Documenta hallazgos: patrones, anomalías, sospechas.
- No busques solo confirmar ideas: deja que los datos te sorprendan.
- Usa dashboards temporales si necesitas compartir resultados.

### Errores comunes en EDA

- Hacer muchos gráficos sin interpretar nada.
- Ignorar atípicos sin entender por qué existen.
- Olvidar segmentar: lo que aplica a todos, a veces no aplica a nadie.
- Basarse solo en promedios sin mirar la dispersión.

> **Practica tú:** abre [`notebooks/07_eda.ipynb`](../notebooks/07_eda.ipynb) y completa el EDA guiado con `clientes.csv` y `ventas.csv`.

### Preguntas para reflexionar

1. ¿Qué descubrimientos inesperados has hecho al explorar un dataset por primera vez?
2. ¿Has validado tus intuiciones con un EDA o solo te guías por "instinto"?
3. ¿Qué variable del mundo real te gustaría explorar con este enfoque?

### Cierre del capítulo

El EDA no es solo una fase del análisis: es una **mentalidad exploradora** que deberías aplicar siempre. Es tu oportunidad de ver lo que otros no ven, de formular hipótesis y de descubrir el verdadero potencial de los datos antes de aplicar modelos o tomar decisiones.

> "El análisis no empieza cuando modelas, sino cuando te haces preguntas. Y el EDA es donde esas preguntas se vuelven visibles."

En el siguiente capítulo darás el paso al fascinante mundo de los **modelos predictivos**. Aprenderás cómo los datos históricos pueden ayudarte a anticipar el futuro, detectar riesgos, segmentar usuarios y mucho más.

---

## Capítulo 12: Introducción al Análisis Predictivo

> "El análisis descriptivo te dice lo que pasó. El predictivo te muestra lo que podría pasar. La diferencia entre mirar el retrovisor… y mirar hacia adelante."

### ¿Qué es el análisis predictivo?

El **análisis predictivo** es una rama de la ciencia de datos y la estadística que utiliza **datos históricos, patrones y modelos matemáticos** para prever eventos futuros o estimar valores desconocidos.

No se trata de adivinar ni de usar una bola de cristal: es usar lógica, matemáticas y datos previos para anticiparse a los comportamientos o resultados futuros.

### ¿Por qué es útil?

Porque el tiempo es un recurso valioso, y anticiparse a los hechos marca la diferencia entre reaccionar o liderar.

- **En negocios:** prever la demanda para no producir de más ni de menos.
- **En salud:** anticipar riesgos de enfermedades según factores clínicos.
- **En educación:** detectar estudiantes en riesgo de desertar.
- **En logística:** optimizar rutas según el patrón histórico de entregas.
- **En marketing:** identificar clientes con mayor probabilidad de comprar o abandonar.

Los datos del pasado no garantizan el futuro… pero pueden ofrecer una ventana muy útil para prepararnos.

### ¿Cuándo aplicar análisis predictivo?

Pregúntate:

- ¿Tengo datos históricos?
- ¿Hay un resultado que quiero estimar?
- ¿Ese resultado depende (o puede depender) de otras variables?
- ¿Ese resultado se puede medir (es cuantificable o clasificable)?

Si respondes sí, probablemente puedas aplicar técnicas predictivas.

| Problema | Tipo de predicción |
|---|---|
| ¿Cuántas unidades se venderán el próximo mes? | Regresión (valor continuo) |
| ¿Este cliente abandonará el servicio? | Clasificación binaria (Sí / No) |
| ¿Qué categoría de producto comprará un usuario? | Clasificación multiclase |
| ¿Cuál será el precio futuro de este activo? | Series de tiempo (regresión temporal) |

### Modelos predictivos más comunes

**1. Regresión lineal.** Estima una variable continua con base en otras variables numéricas. Ejemplo: predecir el precio de una vivienda según su tamaño, ubicación y antigüedad.

Fórmula general: `Y = a + bX + ε`

- `Y` = variable objetivo (precio)
- `X` = variable predictora (tamaño)
- `a` = intercepto
- `b` = coeficiente o pendiente
- `ε` = error

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
# model.fit(X_train, y_train)
# pred = model.predict(X_test)
```

**2. Regresión logística.** Se utiliza cuando el resultado es binario (sí/no, 0/1, ganar/perder). Ejemplo: ¿un estudiante aprobará o no el examen final?

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
# model.fit(X_train, y_train)
```

La salida es la probabilidad de que ocurra el evento (por ejemplo, `P(Aprueba) = 0.83`).

**3. Árboles de decisión y Random Forest.** Algoritmos que dividen los datos en ramas lógicas, como un "diagrama de decisiones", y permiten hacer tanto regresión como clasificación. Ejemplo: predecir si un cliente renovará la suscripción considerando edad, canal de contacto, última compra, etc.

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier()
# model.fit(X_train, y_train)
```

*Ventajas:* no requieren normalización y capturan relaciones no lineales. *Desventajas:* pueden sobreajustarse si no se controlan; un árbol individual es fácil de interpretar, pero un bosque completo es más difícil de explicar.

**4. K-Vecinos más cercanos (KNN).** Clasifica una observación según los "vecinos" más cercanos en el conjunto de entrenamiento. Ejemplo: predecir el género musical favorito de un usuario según sus hábitos de escucha.

**5. Redes neuronales / Deep Learning.** Modelos potentes que simulan el funcionamiento del cerebro. Muy útiles para grandes volúmenes de datos, procesamiento de imágenes, voz y texto. Ejemplo: clasificación de imágenes médicas o predicción de series de tiempo complejas. En este libro solo los mencionamos; son el siguiente paso después de dominar los modelos básicos.

### Flujo de trabajo del análisis predictivo

1. **Definir el problema.** ¿Qué quieres predecir? ¿Cómo se mide ese resultado?
2. **Recolectar y preparar los datos.** Dataset limpio, con variables relevantes. Dividir entre variables independientes (`X`) y dependiente (`y`).
3. **Dividir en entrenamiento y prueba.**

<!-- omitir-verificacion -->
```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

4. **Seleccionar el modelo adecuado.**
5. **Entrenar el modelo.**

<!-- omitir-verificacion -->
```python
modelo.fit(X_train, y_train)
```

6. **Evaluar el modelo.** Para regresión: MAE, RMSE, R². Para clasificación: accuracy, precision, recall, F1 score, matriz de confusión.
7. **Interpretar resultados y ajustar.**
8. **Aplicar el modelo a nuevos datos.**

### Métricas para evaluar modelos

**Para regresión:**

- **MAE (error absoluto medio):** promedio de errores en valor absoluto.
- **RMSE (raíz del error cuadrático medio):** penaliza los errores grandes.
- **R² (coeficiente de determinación):** proporción de la variabilidad explicada por el modelo.

**Para clasificación:**

- **Accuracy:** porcentaje total de aciertos.
- **Precision:** de todos los positivos predichos, ¿cuántos eran verdaderos?
- **Recall (sensibilidad):** de todos los verdaderos positivos, ¿cuántos detectamos?
- **F1 Score:** media armónica entre precision y recall.

```python
from sklearn.metrics import confusion_matrix

# confusion_matrix(y_test, pred)
```

La matriz de confusión muestra verdaderos positivos, falsos positivos, falsos negativos y verdaderos negativos.

### Caso práctico

Supón que tienes un dataset con `edad`, `frecuencia_compra`, `meses_activo`, `reclamos`, `canal` y `cliente_activo` (1 = sí, 0 = no). En el repositorio usamos [`datos/clientes_abandono.csv`](../datos/clientes_abandono.csv), donde la columna se llama `abandono` (1 = abandonó, 0 = sigue activo).

Objetivo: predecir si un cliente abandonará el servicio.

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("datos/clientes_abandono.csv")
df.head()
```

```python
X = df[["edad", "frecuencia_compra", "meses_activo", "reclamos"]]
y = df["abandono"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

modelo = LogisticRegression(max_iter=1000)
modelo.fit(X_train, y_train)
pred = modelo.predict(X_test)
```

```python
from sklearn.metrics import classification_report, confusion_matrix

print(confusion_matrix(y_test, pred))
print(classification_report(y_test, pred))
```

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

bosque = RandomForestClassifier(n_estimators=100, random_state=42)
bosque.fit(X_train, y_train)
pred_bosque = bosque.predict(X_test)
print("Accuracy Random Forest:", round(accuracy_score(y_test, pred_bosque), 3))
```

> **Practica tú:** abre [`notebooks/08_analisis_predictivo.ipynb`](../notebooks/08_analisis_predictivo.ipynb). Allí compararás ambos modelos y verás cómo interpretar las métricas.

### Cuidados éticos y técnicos

- **Evita sobreajuste:** no memorices los datos de entrenamiento.
- **Validación cruzada:** evalúa en múltiples particiones.
- **Sesgos en datos:** si los datos históricos tienen sesgos, el modelo los repetirá.
- **Explicabilidad:** no uses modelos "caja negra" sin entender su lógica.

> La responsabilidad de un modelo no es solo ser preciso. Es también ser justo, útil y comprensible.

### Preguntas para reflexionar

1. ¿En qué parte de tu vida o trabajo te gustaría poder anticipar un resultado?
2. ¿Qué decisiones cambiarías si pudieras predecir con 80 % de certeza lo que ocurrirá?
3. ¿Cómo garantizarías que un modelo sea útil y no solo "exacto en papel"?

### Cierre del capítulo

El análisis predictivo es una herramienta **poderosa pero delicada**. No se trata de acertar todo el tiempo, sino de mejorar nuestra capacidad de tomar decisiones con base en datos reales y lógica estadística.

> "Un buen modelo no te dice el futuro con certeza, pero te prepara mejor para tomar decisiones inteligentes hoy."

En el próximo capítulo aprenderás cómo construir y organizar **proyectos de ciencia de datos de principio a fin**, con estructura, orden y buenas prácticas profesionales.
