# Parte II – Preparación y Limpieza de Datos

---

## Capítulo 4: La Realidad Sucia de los Datos

> "Los datos perfectos no existen. Y si existen… desconfía."

### ¿Por qué limpiar los datos?

Imagina que vas a cocinar con ingredientes que llevan días fuera del refrigerador, otros están vencidos y algunos ni siquiera sabes qué son. ¿Te arriesgarías a preparar una cena con eso? Probablemente no.

Así son la mayoría de los **datos en estado natural**: incompletos, duplicados, desordenados, con errores de ortografía, formatos inconsistentes y valores que no tienen ningún sentido. Bienvenido al 80 % del tiempo real de un analista: limpiar, revisar, corregir y dejar los datos en condiciones decentes para trabajar.

¿Por qué es tan importante? Porque un análisis solo es tan bueno como los datos que lo alimentan.

> Datos sucios → modelos engañosos → decisiones equivocadas.

### Problemas comunes en los datos (y cómo detectarlos)

Estos son los "villanos" clásicos del mundo del análisis:

**1. Valores faltantes (NaN, NULL, vacíos).** Campos que deberían tener información… y no la tienen. Por ejemplo, una columna de edad con celdas vacías o con guiones.

- Eliminar filas si son pocas y no representan un grupo importante.
- Imputar (rellenar) con promedios, mediana o una categoría especial como "Desconocido".
- Investigar la causa: ¿fue un error de captura o algo sistemático?

**2. Datos duplicados.** Registros repetidos que inflan el análisis sin aportar información. Por ejemplo, la misma compra registrada dos veces en la base de ventas.

- Usar `.drop_duplicates()` en pandas.
- Validar si el duplicado tiene diferencias sutiles.

**3. Datos atípicos o anómalos.** Valores que se escapan completamente del resto. No siempre son errores, pero pueden serlo. Por ejemplo, un cliente que compró 400 zapatos en un día: ¿mayorista o error de carga?

- Visualizar con boxplots o histogramas.
- Confirmar con el equipo si son reales.
- Decidir si excluir o tratar aparte.

**4. Errores de formato y escritura.** Fechas mal escritas, nombres con tildes o sin tildes, "Bogotá" escrito como "bogota", "BOGOTA", "Bgta", etc. Por ejemplo, una columna de fechas con formatos "01/01/2023", "2023-01-01" y "Enero 1, 2023".

- Estandarizar con funciones como `pd.to_datetime()`.
- Convertir texto a mayúsculas o minúsculas.
- Usar funciones de reemplazo o expresiones regulares.

### Herramientas para limpieza de datos

Estas son tus escobas, aspiradoras y limpiadores especiales:

| Herramienta | ¿Para qué sirve? |
|---|---|
| Pandas (Python) | Limpieza, imputación, eliminación de duplicados, transformación de columnas |
| Excel | Revisión manual rápida, filtros, validación visual |
| SQL | Detección de nulos, duplicados y errores de captura en bases de datos |
| OpenRefine | Herramienta visual poderosa para detectar errores en grandes volúmenes de texto |

### Caso práctico: limpieza paso a paso

Supongamos que tienes este dataset de clientes en [`datos/clientes_sucios.csv`](../datos/clientes_sucios.csv):

| nombre_cliente | edad | ciudad | fecha_registro |
|---|---|---|---|
| Laura Gómez | 28 | Bogotá | 2022/05/25 |
| Pedro Duarte | *(vacío)* | bgta | 05-01-2022 |
| laura gomez | 28 | BOGOTÁ | 25.05.2022 |
| JUAN RODRIGUEZ | 300 | Medellín | 2022/04/15 |
| Pedro Duarte | *(vacío)* | Bgta | 05/01/2022 |

**Problemas detectados:**

- Duplicados de Pedro (misma persona, misma fecha, distinta escritura).
- Errores de capitalización y tildes ("Laura Gómez" frente a "laura gomez").
- Ciudad inconsistente (Bogotá, bgta, BOGOTÁ…).
- Edad de Juan = 300 (imposible).
- Fechas con múltiples formatos.
- Duplicado potencial de Laura con nombre escrito distinto.

**Primero, explora el archivo:**

```python
import pandas as pd

df = pd.read_csv("datos/clientes_sucios.csv")
df
```

```python
df.isnull().sum()
```

```python
df.duplicated().sum()
```

**Ahora, limpia paso a paso:**

```python
import unicodedata


def sin_acentos(texto):
    return "".join(
        c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c)
    )


# 1. Nombres en mayúsculas, sin espacios sobrantes y sin tildes
df["nombre_cliente"] = df["nombre_cliente"].str.strip().str.upper().map(sin_acentos)

# 2. Unificar la ciudad con un diccionario de reemplazo
mapa_ciudades = {"BGTA": "BOGOTÁ", "BOGOTA": "BOGOTÁ", "BOGOTÁ": "BOGOTÁ"}
df["ciudad"] = df["ciudad"].str.strip().str.upper().replace(mapa_ciudades)

# 3. Convertir la edad a número y marcar valores fuera de rango (0 a 110)
df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
df.loc[(df["edad"] < 0) | (df["edad"] > 110), "edad"] = pd.NA

# 4. Convertir fechas con formatos mezclados (día primero: 05-01-2022 = 5 de enero)
df["fecha_registro"] = pd.to_datetime(df["fecha_registro"], format="mixed", dayfirst=True)

# 5. Eliminar duplicados exactos
df = df.drop_duplicates().reset_index(drop=True)
df
```

**Resultado:** quedan tres clientes únicos (Laura, Pedro y Juan). La edad de Juan queda vacía para revisarla con el equipo, la de Pedro sigue vacía porque no venía en el archivo, y los duplicados desaparecieron. Cada decisión de limpieza debe quedar documentada en el notebook.

<figure class="figura">
<img src="assets/fig-clientes-antes-despues.png" alt="Tabla comparativa: antes y después de limpiar datos/clientes_sucios.csv" />
<figcaption><strong>Figura 4.1.</strong> Antes y después de limpiar <code>datos/clientes_sucios.csv</code>. En rojo, las celdas con problemas: duplicados, nombres y ciudades sin unificar, una edad imposible y fechas con formatos mezclados. A la derecha queda la tabla limpia: tres clientes únicos y la edad de Juan vacía para revisarla.</figcaption>
</figure>

> **Practica tú:** abre [`notebooks/02_limpieza_datos.ipynb`](../notebooks/02_limpieza_datos.ipynb). Allí encontrarás este caso paso a paso y un ejercicio adicional.

### Tips clave del capítulo

- No te frustres: limpiar datos es normal (y hasta terapéutico).
- Documenta los cambios que haces: eso se llama **reproducibilidad**.
- Visualiza siempre antes y después de limpiar.
- ¡La limpieza también es análisis!

### Preguntas para reflexionar

1. ¿Qué errores de datos has visto más frecuentemente en tu trabajo o estudio?
2. ¿Qué decisiones podrían haberse afectado por datos sucios sin saberlo?
3. ¿Te animarías a limpiar un dataset como este tú mismo con Python o Excel?

¡Sobreviviste a la primera limpieza! En el próximo capítulo aprenderás a **transformar y estandarizar** esos datos recién aseados, para que queden listos para análisis, modelos o visualizaciones.

---

## Capítulo 5: Transformación y Estandarización

> "Limpiar los datos es como lavar la ropa; transformarlos es como plancharla, doblarla y organizarla por colores. Todo luce mejor, y es más útil."

### ¿Qué es transformar datos?

Transformar datos es como preparar ingredientes antes de cocinar: no basta con que estén limpios; también deben estar **cortados, organizados y listos para entrar en acción**.

En términos prácticos, es convertir columnas, ajustar escalas, agrupar categorías, convertir formatos y preparar las variables para que hablen el mismo idioma.

### Codificación de variables categóricas

Los modelos y muchas visualizaciones necesitan que **las categorías se transformen en números**. ¿Por qué? Porque un modelo no entiende "Bogotá", "Medellín" o "Cali", pero sí puede trabajar con 0, 1, 2.

| Técnica | ¿Qué hace? | Ejemplo |
|---|---|---|
| Label Encoding | Asigna un número entero a cada categoría | "Bogotá" → 0, "Cali" → 1 |
| One-Hot Encoding | Crea una columna binaria para cada categoría | "Ciudad_Bogotá" → 1 o 0 |

En Python puedes usar `scikit-learn`:

```python
from sklearn.preprocessing import OneHotEncoder
```

O algo más simple con pandas:

```python
import pandas as pd

df = pd.DataFrame({"ciudad": ["bogotá", "medellín", "cali"]})
pd.get_dummies(df["ciudad"])
```

> **Nota:** en pandas 2.x y 3.x, `pd.get_dummies` devuelve columnas booleanas (`True`/`False`). Si necesitas 0 y 1, agrega `dtype=int`: `pd.get_dummies(df["ciudad"], dtype=int)`.

### Normalización y escalado de datos

No todas las variables numéricas están en la misma escala, y eso **puede sesgar el análisis o el modelo**.

- **Normalizar:** llevar los valores a un rango entre 0 y 1.
- **Estandarizar:** transformar los valores para que tengan media 0 y desviación estándar 1.

Ejemplo:

| Edad | Ingresos |
|---|---|
| 25 | 3.000.000 |
| 45 | 15.000.000 |

Sin escalar, algunos modelos pueden dar más peso a los ingresos solo porque tienen números más grandes.

En Python:

```python
from sklearn.preprocessing import MinMaxScaler, StandardScaler
```

> **Importante:** los escaladores se ajustan (`fit`) con los datos de entrenamiento y se aplican (`transform`) a los datos nuevos. Así evitas que información del conjunto de prueba se filtre en el entrenamiento.

### Agrupación y categorización de variables numéricas

A veces queremos **convertir variables numéricas en rangos o categorías**, como:

- Edad → joven, adulto, mayor
- Ingreso → bajo, medio, alto

Ejemplo en pandas:

```python
import pandas as pd

df = pd.DataFrame({"edad": [28, 47, 19]})
df["rango_edad"] = pd.cut(
    df["edad"], bins=[0, 25, 45, 100], labels=["Joven", "Adulto", "Mayor"]
)
df
```

### Ejemplo de transformación paso a paso

Tienes este dataset:

| nombre | edad | ingresos | ciudad |
|---|---|---|---|
| Laura | 28 | 3.000.000 | bogotá |
| Pedro | 47 | 9.000.000 | Medellín |
| Ana | 19 | 1.500.000 | cali |

Objetivos:

- Unificar ciudad
- Convertir ciudad a variables dummies
- Agrupar edades
- Escalar ingresos

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.DataFrame(
    {
        "nombre": ["Laura", "Pedro", "Ana"],
        "edad": [28, 47, 19],
        "ingresos": [3000000, 9000000, 1500000],
        "ciudad": ["bogotá", "Medellín", "cali"],
    }
)

# 1. Unificar ciudad
df["ciudad"] = df["ciudad"].str.lower()

# 2. One-hot encoding
df = pd.get_dummies(df, columns=["ciudad"], dtype=int)

# 3. Agrupar edad
df["grupo_edad"] = pd.cut(
    df["edad"], bins=[0, 25, 45, 100], labels=["Joven", "Adulto", "Mayor"]
)

# 4. Escalar ingresos
scaler = MinMaxScaler()
df["ingresos_norm"] = scaler.fit_transform(df[["ingresos"]])

df
```

**Resultado:** datos listos, coherentes y preparados para analizar, visualizar o modelar.

### Herramientas clave para transformar

| Herramienta | ¿Qué hace bien? |
|---|---|
| Pandas | Transformaciones simples y rápidas |
| NumPy | Operaciones matemáticas avanzadas |
| Scikit-learn | Escalado, codificación y preparación para modelos |
| OpenRefine | Categorización masiva y limpieza con interfaz |

### Tips clave del capítulo

- No transformes todo "porque sí": ten un propósito claro.
- Guarda los cambios transformados para reproducibilidad.
- Aplica transformaciones en notebooks documentados.
- Verifica el antes y el después con `.head()` o visualizaciones.

> **Practica tú:** abre [`notebooks/03_transformacion.ipynb`](../notebooks/03_transformacion.ipynb) y trabaja con [`datos/clientes.csv`](../datos/clientes.csv).

### Preguntas para reflexionar

1. ¿Alguna vez tus datos tenían valores tan distintos que un gráfico salió distorsionado?
2. ¿Has tenido que agrupar datos en rangos (por ejemplo, por edad o ingresos)?
3. ¿Sabías que transformar mal puede alterar el resultado final de un análisis?

¡Ya tienes tus datos limpios y transformados! En el próximo capítulo aprenderás a trabajar con **bases de datos relacionales**, el lugar donde la mayoría de los datos viven y esperan ser consultados con elegancia (y con SQL).

---

## Capítulo 6: Manejo Básico de Bases de Datos

> "Si los datos fueran oro, las bases de datos serían las minas. Y SQL, tu pico y pala."

### ¿Qué es una base de datos relacional?

Piensa en una base de datos relacional como un **gran archivo con múltiples hojas de cálculo conectadas entre sí**. Cada hoja es una **tabla**, y todas están organizadas en filas y columnas, y pueden relacionarse unas con otras.

Ejemplo de tablas en un sistema de ventas:

- Clientes
- Productos
- Ventas
- Empleados

Un cliente puede tener varias compras. Un producto puede ser vendido muchas veces. Ahí entra la magia de las **relaciones entre tablas**.

### ¿Por qué aprender SQL?

Porque la gran mayoría de los datos del mundo real vive en bases de datos… ¡y no siempre puedes descargarlos en Excel! SQL (*Structured Query Language*) es el lenguaje universal para:

- Consultar datos
- Filtrar registros
- Resumir y agrupar
- Unir tablas
- Crear reportes en tiempo real

Aprender SQL es como aprender a leer y escribir en el idioma nativo de los datos empresariales.

### Estructura básica de una tabla

```text
Tabla: clientes
| id_cliente | nombre      | ciudad   | edad |
|------------|-------------|----------|------|
| 1          | Laura Gómez | Bogotá   | 28   |
| 2          | Pedro Ruiz  | Medellín | 45   |
| 3          | Ana Torres  | Cali     | 19   |
```

Cada fila es un registro. Cada columna, un atributo. Y la **llave primaria** (por ejemplo, `id_cliente`) identifica cada fila de forma única.

### Consultas básicas en SQL

**1. Seleccionar todos los datos**

```sql
SELECT * FROM clientes;
```

Muestra todos los registros y columnas de la tabla.

**2. Filtrar con condiciones**

```sql
SELECT * FROM clientes WHERE ciudad = 'Bogotá';
```

Devuelve solo los clientes que viven en Bogotá.

**3. Seleccionar columnas específicas**

```sql
SELECT nombre, edad FROM clientes;
```

Ideal para trabajar con lo que necesitas (¡y no más!).

**4. Ordenar resultados**

```sql
SELECT * FROM clientes ORDER BY edad DESC;
```

Ordena de mayor a menor por edad.

**5. Contar registros**

```sql
SELECT COUNT(*) FROM clientes;
```

Perfecto para saber cuántos registros hay en una tabla.

### Agregaciones y agrupamientos

SQL también sirve para hacer análisis básicos: sumar, promediar, contar, etc.

```sql
SELECT ciudad, AVG(edad) AS edad_promedio
FROM clientes
GROUP BY ciudad;
```

**Resultado:** la edad promedio por ciudad.

### Joins: uniendo tablas como un experto

Aquí es donde SQL brilla: puedes combinar datos de distintas tablas relacionadas. Supón que tienes estas dos tablas:

**clientes**

| id_cliente | nombre |
|---|---|
| 1 | Laura |
| 2 | Pedro |

**ventas**

| id_venta | id_cliente | total |
|---|---|---|
| 101 | 1 | 50.000 |
| 102 | 2 | 70.000 |

Para saber cuánto gastó cada cliente:

```sql
SELECT c.nombre, v.total
FROM clientes c
JOIN ventas v ON c.id_cliente = v.id_cliente;
```

### Caso práctico básico

Supón que te dan acceso a esta base de datos:

- `productos(id_producto, nombre, categoria, precio)`
- `ventas(id_venta, id_cliente, id_producto, cantidad, fecha)`
- `clientes(id_cliente, nombre, ciudad)`

Preguntas que podrías responder con SQL:

1. ¿Cuántas ventas se hicieron en total este mes?
2. ¿Cuál fue el producto más vendido?
3. ¿Cuál es el gasto total por ciudad?
4. ¿Qué clientes compraron más de 5 veces?

¡Y todo sin salir de tu editor SQL!

> **Practica tú:** abre [`notebooks/04_sql_basico.ipynb`](../notebooks/04_sql_basico.ipynb). Allí se carga la base [`datos/tienda.db`](../datos/tienda.db) (creada a partir de `clientes_sql.csv`, `productos_sql.csv` y `ventas_sql.csv`) y se resuelven estas cuatro preguntas paso a paso.

### Herramientas para practicar SQL

| Herramienta | Ideal para… |
|---|---|
| SQLite | Proyectos pequeños, sin instalar nada |
| MySQL / PostgreSQL | Uso profesional, bases de datos robustas |
| BigQuery | Consultas sobre big data en la nube |
| Mode / DataCamp | Aprender con datasets reales, online |
| Jupyter + SQLite3 | Usar SQL dentro de notebooks de Python |

### Tips clave del capítulo

- SQL es un lenguaje declarativo: tú dices **qué** quieres, no **cómo** hacerlo.
- Aprende primero `SELECT`, `WHERE`, `GROUP BY` y `JOIN`.
- ¡Practica con datos reales! Hay muchas bases de datos públicas disponibles.
- Intenta armar tus propias consultas para tus propias preguntas.

### Preguntas para reflexionar

1. ¿Dónde viven los datos que más usas? ¿En Excel, en SQL, en la nube?
2. ¿Has necesitado juntar tablas o archivos manualmente alguna vez?
3. ¿Qué pregunta te gustaría resolver si pudieras acceder a la base de datos de tu empresa o institución?

Ahora que sabes **acceder y consultar datos como un profesional**, estás listo para comenzar la parte más visual, creativa y poderosa del análisis de datos: **convertir números en historias visuales que todos entiendan**.
