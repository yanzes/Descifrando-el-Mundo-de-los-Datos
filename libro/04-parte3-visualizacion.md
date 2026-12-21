# Parte III – Visualización: Contar Historias con Datos

---

## Capítulo 7: Fundamentos de Visualización de Datos

> "Un buen gráfico no solo decora: revela. Es el puente entre los datos y la acción."

### ¿Por qué visualizar datos?

Los humanos somos criaturas visuales. Podemos analizar una hoja de cálculo durante horas y no notar nada… pero al ver un gráfico de barras, una línea de tiempo o un mapa de calor, **de repente lo invisible se vuelve obvio**.

Visualizar datos no es una "etapa decorativa" del análisis. Es parte fundamental del proceso de pensar con claridad. Un gráfico bien diseñado puede ayudarte a:

- Detectar patrones ocultos
- Comunicar hallazgos complejos en segundos
- Comparar elementos con facilidad
- Identificar errores o inconsistencias
- Tomar decisiones con más confianza y respaldo

> "Los datos bien visualizados son como mapas: no te dicen a dónde ir, pero te muestran claramente dónde estás."

### Una historia visual: el caso de Florence Nightingale

En 1858, Florence Nightingale revolucionó la salud pública no con estadísticas aburridas, sino con una visualización. Usó un gráfico circular especial —el *coxcomb chart*— para mostrar que la mayoría de las muertes de soldados británicos no eran por heridas de batalla, sino por enfermedades prevenibles. Esa visualización impactó al gobierno británico y salvó miles de vidas.

Ese es el poder de la visualización: **cambiar decisiones con claridad y evidencia**.

### Principios de diseño efectivo

Como todo lenguaje, la visualización tiene sus **reglas gramaticales**. Estos son los principios más importantes:

**1. Claridad por encima de estética.** Aunque es tentador usar colores y estilos llamativos, el objetivo es la comprensión, no el aplauso visual.

- Ejemplo malo: gráfico 3D de pastel con 10 categorías, todas del mismo color y con texto inclinado.
- Ejemplo bueno: gráfico de barras horizontales, colores contrastantes, etiquetas claras y ordenadas de mayor a menor.

**2. Cada gráfico responde una pregunta.** No uses gráficos por usarlos. Piensa: ¿qué quiero mostrar?

| Objetivo | Tipo de gráfico ideal |
|---|---|
| Comparar valores | Barras, columnas |
| Mostrar evolución en el tiempo | Líneas, áreas |
| Ver distribución | Histogramas, boxplots |
| Mostrar relaciones | Dispersión (scatter plot), heatmaps |
| Ver proporciones | Gráficos de pastel o donut (con moderación) |

Un gráfico mal elegido puede ocultar una verdad que los datos querían contar.

**3. Reducir el ruido visual.** Usa el mínimo número de elementos visuales necesario. Menos es más: elimina bordes innecesarios, sombras, rellenos decorativos, fuentes difíciles de leer y leyendas confusas.

> "Tu gráfico no es un afiche para un concierto: es una herramienta de pensamiento."

**4. Facilita la lectura.**

- Usa títulos descriptivos ("Ventas por región en el último trimestre" en lugar de "Ventas").
- Etiqueta directamente los valores cuando sea posible.
- Ordena los ejes de forma lógica.
- Usa una paleta de colores accesible (por ejemplo, para personas con daltonismo).

### Tipos de gráficos y sus usos

**Gráfico de barras.** Ideal para comparar cantidades entre categorías. Ejemplo: comparar ventas por canal (tienda física frente a online).

```python
import seaborn as sns
import matplotlib.pyplot as plt

sns.barplot(x=["Tienda", "Online"], y=[50000, 85000])
plt.title("Ventas por canal")
plt.show()
```

*Ventajas:* fácil de entender, bueno para informes ejecutivos. *Evita:* muchas categorías (más de 10), usar 3D y colores similares.

**Gráfico de líneas.** Muestra cómo cambian los valores en el tiempo. Ejemplo: evolución mensual de ingresos en el año.

```python
sns.lineplot(x=["Ene", "Feb", "Mar", "Abr"], y=[10000, 12000, 11000, 13000])
plt.title("Evolución mensual de ingresos")
plt.show()
```

*Ventajas:* perfecto para series temporales, detecta tendencias y estacionalidad. *Evita:* líneas en zig-zag por exceso de puntos mal agrupados.

**Boxplot (diagrama de caja).** Muestra la distribución, los valores atípicos y la mediana de un conjunto. Ejemplo: comparar ingresos entre ciudades.

```python
import pandas as pd

df = pd.read_csv("datos/clientes.csv").rename(columns={"total_compra": "ingresos"})
sns.boxplot(x="ciudad", y="ingresos", data=df)
plt.show()
```

*Ventajas:* detecta rápidamente valores extremos y resume bien grandes volúmenes de datos. *Evita:* usarlo si la audiencia no está familiarizada, sin explicación previa.

**Heatmap (mapa de calor).** Muestra relaciones o intensidad entre variables. Ejemplo: matriz de correlación entre variables numéricas.

```python
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()
```

*Ventajas:* muy útil para análisis exploratorio, intuitivo si se combina con etiquetas y escalas. *Evita:* usar demasiados colores o datos sin agrupar.

> **Nota:** en pandas 2.x y 3.x, `df.corr()` falla si el DataFrame tiene columnas de texto. Usa `df.corr(numeric_only=True)`.

### Ejercicio guiado: visualización en acción

Supón que tienes este dataset de ventas en [`datos/ventas_mensuales.csv`](../datos/ventas_mensuales.csv):

| Mes | Canal | Ventas |
|---|---|---|
| Ene | Tienda | 50.000 |
| Ene | Online | 65.000 |
| Feb | Tienda | 48.000 |
| Feb | Online | 70.000 |

Preguntas que podrías responder visualmente:

1. ¿Qué canal vendió más en cada mes? → Gráfico de barras agrupado.
2. ¿Cómo evolucionaron las ventas totales? → Gráfico de líneas.
3. ¿Cuál fue el mes con mayor diferencia entre canales? → Gráfico de columnas apiladas.

```python
ventas = pd.read_csv("datos/ventas_mensuales.csv")

sns.barplot(x="mes", y="ventas", hue="canal", data=ventas)
plt.title("Ventas por mes y canal")
plt.show()
```

```python
totales = ventas.groupby("mes", as_index=False)["ventas"].sum()
sns.lineplot(x="mes", y="ventas", data=totales)
plt.title("Ventas totales por mes")
plt.show()
```

<figure class="figura">
<img src="assets/fig-boxplot-ventas-canal.png" alt="Diagrama de caja de las ventas diarias por canal, tienda y online" />
<figcaption><strong>Figura 7.1.</strong> Diagrama de caja (boxplot) de las ventas diarias por canal, hecho con <code>datos/ventas.csv</code>. La caja muestra el rango donde se concentra el 50 % de las ventas, la línea central es la mediana y cada punto es una venta atípica. Online vende más que Tienda, aunque ambos canales tienen ventas altas ocasionales (por ejemplo, la prensa francesa).</figcaption>
</figure>

> **Practica tú:** abre [`notebooks/05_visualizacion.ipynb`](../notebooks/05_visualizacion.ipynb) para ver estos gráficos y otros ejemplos con [`datos/ventas.csv`](../datos/ventas.csv).

### Recomendaciones de buenas prácticas

| Buen hábito | ¿Por qué importa? |
|---|---|
| Usar títulos completos | Evita ambigüedades y da contexto |
| Colores con propósito | No usar colores por estética, sino por contraste o énfasis |
| Leyendas claras y cercanas | Si el gráfico necesita instrucciones, no es bueno |
| Comparar solo cuando tiene sentido | No mezcles peras con manzanas |
| Validar con otros | Un gráfico claro para ti puede ser confuso para otros |

### Preguntas para reflexionar

1. ¿Has visto alguna vez un gráfico que parecía decir algo, pero luego resultó ser confuso o engañoso?
2. ¿Qué tipo de gráfico usas más seguido? ¿Crees que es el más adecuado para lo que haces?
3. ¿Cómo puedes mejorar la próxima vez que necesites presentar datos?

### Cierre del capítulo

Visualizar datos es mucho más que "hacer gráficos". Es un **acto de traducción**: conviertes números en imágenes, y esas imágenes en decisiones. Aprender a visualizar bien es una forma de pensar mejor, comunicar con poder y generar impacto.

En el próximo capítulo aprenderás a usar las **herramientas específicas** que te permiten crear estos gráficos en Python, ¡sin necesidad de ser un experto en diseño!

---

## Capítulo 8: Herramientas de Visualización

> "No necesitas ser diseñador gráfico para crear gráficos memorables. Solo necesitas las herramientas correctas y una buena historia que contar."

### ¿Por qué aprender a usar herramientas de visualización?

Imagina que tienes un análisis brillante, descubriste un patrón valioso, encontraste algo que puede cambiar decisiones… y todo se queda en una tabla.

- Sin visualización, es probable que nadie lo entienda.
- Sin la herramienta correcta, te tomará más tiempo del necesario.
- Con las herramientas adecuadas, puedes construir gráficos, dashboards e informes dinámicos que hablan por sí solos.

Hoy las empresas no buscan solo analistas que entiendan los datos, sino **analistas que sepan comunicar con claridad y convicción**. Las herramientas que verás aquí son las más utilizadas por analistas, científicos de datos y profesionales de inteligencia de negocios en el mundo real.

### Visualización en Python

Python no solo es un lenguaje poderoso para manipular datos. También ofrece varias librerías para crear visualizaciones profesionales, interactivas y personalizables.

#### 1. Matplotlib: "el abuelo respetado de las visualizaciones en Python"

Es la librería de visualización base en Python. Todas las demás se construyen sobre ella o la utilizan en su interior.

*Ideal para:* visualizaciones rápidas y básicas, control total sobre cada elemento del gráfico y exportación en alta calidad para informes.

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [100, 200, 300, 400]
plt.plot(x, y)
plt.title("Ventas por Trimestre")
plt.xlabel("Trimestre")
plt.ylabel("Ventas")
plt.show()
```

*Ventajas:* personalización total, compatible con todo. *Desventajas:* verboso (mucho código para gráficos simples) y menos estético por defecto.

#### 2. Seaborn: "estadística y elegancia en un solo paquete"

Es una librería que se basa en Matplotlib, pero con un enfoque más visual, moderno y automatizado.

*Ideal para:* visualizaciones estadísticas, análisis exploratorio de datos y gráficos de dispersión, regresión, boxplots y mapas de calor.

```python
import pandas as pd
import seaborn as sns

df = pd.read_csv("datos/ventas.csv")
sns.boxplot(x="ciudad", y="ventas", data=df)
```

*Ventajas:* estética moderna por defecto, funciones optimizadas para DataFrames, fácil de usar. *Desventajas:* menos control detallado que Matplotlib y menos útil para gráficos altamente personalizados.

#### 3. Plotly: "interactividad sin complicaciones"

Es una librería de gráficos **interactivos** para Python (también disponible en R y JavaScript).

*Ideal para:* dashboards interactivos, gráficos dinámicos para web y exploración de datos con usuarios no técnicos.

```python
import pandas as pd
import plotly.express as px

df = pd.read_csv("datos/ventas.csv")
df["fecha"] = pd.to_datetime(df["fecha"])
df["mes"] = df["fecha"].dt.to_period("M").astype(str)
df_mes = df.groupby(["mes", "canal"], as_index=False)["ventas"].sum()

fig = px.line(df_mes, x="mes", y="ventas", color="canal")
fig.show()
```

*Ventajas:* gráficos listos para web, interactividad (zoom, tooltip, filtros) sin esfuerzo y compatibilidad con Dash para crear dashboards. *Desventajas:* los gráficos interactivos pesan más en documentos estáticos y requieren conexión para algunas funciones.

### Comparación rápida entre librerías

| Criterio | Matplotlib | Seaborn | Plotly |
|---|---|---|---|
| Facilidad de uso | Media | Alta | Alta |
| Estética por defecto | Básica | Moderna | Moderna |
| Personalización | Alta | Media | Media |
| Interactividad | Nula | Nula | Excelente |
| Casos ideales | Informes estáticos | Exploración | Dashboards y apps |

### Herramientas no-código (opcionales)

Aunque en este libro nos centramos en Python, es útil conocer otras herramientas utilizadas en entornos empresariales y corporativos.

**Tableau.** "Visualizaciones con clics, no código." Es una plataforma profesional para visualización de datos interactiva, muy usada en áreas de Business Intelligence (BI).

- *Ideal para:* empresas que requieren dashboards, usuarios sin conocimiento técnico y reportes ejecutivos actualizables.
- *Ventajas:* rápido para construir dashboards, conexión en vivo con bases de datos, interactividad y facilidad de filtrado.
- *Desventajas:* licencia de pago (la versión pública es gratuita pero limitada) y menos flexible que programar con código.

**Power BI (bonus).** Herramienta de Microsoft para BI y visualización. Ideal si ya trabajas en entornos de Excel, SQL Server o Microsoft 365. Muy usada en empresas de todos los tamaños.

### ¿Cómo elegir la herramienta correcta?

La herramienta no lo es todo. Lo importante es **saber qué necesitas comunicar y a quién**. Esta es una pequeña guía:

| Situación | Herramienta recomendada |
|---|---|
| Necesitas un gráfico rápido para exploración | Seaborn |
| Vas a preparar un informe para imprimir | Matplotlib |
| Tu audiencia quiere explorar los datos | Plotly o Tableau |
| Vas a trabajar en la nube con dashboards | Plotly + Dash, Tableau, Power BI |
| Quieres programar con libertad total | Matplotlib |

### Tips prácticos del capítulo

- No te cases con una sola herramienta: aprende lo esencial de varias.
- No necesitas dominar todas: empieza con una y ve subiendo.
- Lo más importante es la intención del gráfico, no la tecnología.
- Puedes combinar herramientas: por ejemplo, usar pandas + seaborn para exploración y Plotly para presentación.

> **Practica tú:** abre [`notebooks/05_visualizacion.ipynb`](../notebooks/05_visualizacion.ipynb) y compara las tres librerías con los mismos datos.

### Preguntas para reflexionar

1. ¿Qué herramienta te resulta más atractiva para lo que haces actualmente?
2. ¿Con cuál te animarías a experimentar por primera vez?
3. ¿Has usado gráficos sin saber si realmente eran los adecuados para tu audiencia?

### Cierre del capítulo

Ya no estás limitado a tablas frías o reportes en texto. Con las herramientas que ahora conoces, puedes construir narrativas visuales poderosas, accesibles y efectivas. Las visualizaciones no son solo dibujos bonitos: **son decisiones que hablan**.

En el siguiente capítulo aprenderás cómo llevar todo esto al siguiente nivel: **crear dashboards y reportes interactivos**, donde los usuarios no solo leen… ¡interactúan!

---

## Capítulo 9: Dashboards y Reportes Interactivos

> "Si los datos son el lenguaje del negocio, el dashboard es el traductor que convierte cifras en decisiones."

### ¿Por qué los dashboards son esenciales?

Durante años, los reportes tradicionales eran documentos extensos, llenos de números y texto plano. Se hacían en Excel, Word o incluso en papel. Se compartían por correo o en reuniones… y muchas veces nadie los leía.

Hoy, en un entorno donde el tiempo es limitado y las decisiones son urgentes, necesitamos **resúmenes claros, visuales y fáciles de explorar**. Por eso nacieron los dashboards (tableros de control).

Un dashboard bien construido te permite:

- Ver el **estado actual** de un sistema, empresa o proceso en segundos.
- Detectar **anomalías o riesgos** de forma inmediata.
- Facilitar el **análisis** por parte de usuarios no técnicos.
- **Automatizar** la actualización de información clave.
- Tomar **decisiones informadas** sin tener que ir al archivo crudo.

En la práctica, los dashboards son **ventanas vivas a los datos**. Si los datos cambian, el dashboard cambia. Y si está bien diseñado, puede reducir reuniones, acelerar respuestas y mejorar la productividad.

### ¿Qué es un dashboard? ¿Y qué no es?

**Sí es:**

- Una interfaz visual con indicadores clave y gráficos interpretables.
- Un resumen estratégico con filtros interactivos y segmentación.
- Una herramienta de monitoreo que se puede consultar a diario o en tiempo real.

**No es:**

- Un lugar para mostrar todos los datos sin procesar.
- Un archivo que se abre solo cuando hay un problema.
- Una colección aleatoria de gráficos sin conexión entre sí.

> "Un buen dashboard no debe explicar los datos. Debe mostrar lo necesario para que los datos se expliquen solos."

### Tipos de dashboards según su propósito

1. **Dashboard estratégico.** Muestra KPIs de alto nivel. Público: directivos y gerentes generales. Ejemplos: ingresos, crecimiento, margen, expansión.
2. **Dashboard operativo.** Muestra métricas del día a día. Público: líderes de equipo y supervisores. Ejemplos: ventas por día, producción por turno, incidentes reportados.
3. **Dashboard analítico.** Permite explorar, comparar y profundizar en los datos. Público: analistas y científicos de datos. Ejemplos: segmentación de clientes, análisis de cohortes, exploración de tendencias.
4. **Dashboard táctico.** Apoya decisiones a corto plazo y el seguimiento de acciones específicas. Público: equipos de producto, marketing, logística. Ejemplos: desempeño de campañas, rotación de inventario, atención al cliente.

Muchos dashboards combinan más de un enfoque, pero es importante saber a qué tipo pertenece para evitar sobrecargas innecesarias.

### Elementos esenciales de un dashboard efectivo

| Elemento | Función |
|---|---|
| KPIs destacados | Deben estar en la parte superior, con contexto y comparación histórica |
| Gráficos bien elegidos | Cada uno debe responder a una pregunta específica |
| Filtros interactivos | Permiten personalizar la vista según fechas, regiones, categorías |
| Contexto narrativo | Títulos, descripciones y leyendas claras |
| Sistema de alertas (opcional) | Llamar la atención sobre cambios bruscos o metas no cumplidas |
| Diseño limpio y consistente | Paleta de colores clara, tipografía legible, jerarquía visual |

**Consejo práctico:** usa la regla de los **5 segundos**. Cualquier usuario debería entender el 80 % del dashboard con solo mirarlo durante 5 segundos.

### Herramientas para crear dashboards

#### Dash + Plotly (Python)

Dash es una de las librerías más potentes de Python para construir dashboards web completamente interactivos.

- Puedes integrar gráficos con Plotly.
- Soporta *callbacks* (respuestas dinámicas a eventos del usuario).
- Permite desplegar dashboards en internet, intranets o servidores privados.

<!-- omitir-verificacion -->
```python
import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd

df = pd.read_csv("datos/ventas_mensuales.csv")
fig = px.bar(df, x="mes", y="ventas", color="canal")

app = dash.Dash(__name__)
app.layout = html.Div(
    [
        html.H1("Dashboard de Ventas"),
        dcc.Graph(figure=fig),
    ]
)

if __name__ == "__main__":
    app.run(debug=True)
```

> **Nota:** en versiones recientes de Dash, `app.run_server()` está obsoleto. Usa `app.run()`. El ejemplo completo, con filtros interactivos, está en [`dashboard/app.py`](../dashboard/app.py).

<figure class="figura">
<img src="assets/fig-dashboard-ventas.png" alt="Captura del dashboard de ventas en ejecución con filtros, indicadores y tres gráficos" />
<figcaption><strong>Figura 9.1.</strong> El dashboard de ejemplo (<code>dashboard/app.py</code>) en ejecución con <code>datos/ventas.csv</code>. Arriba están los filtros de ciudad y canal y las tarjetas de indicadores (ventas totales, operaciones, ticket promedio y unidades vendidas). Abajo, las ventas por mes y canal, por producto y por ciudad.</figcaption>
</figure>

*Ideal para:* desarrolladores, analistas técnicos y proyectos personalizados. *Requiere:* conocimientos de Python y lógica web mínima.

#### Tableau

Plataforma profesional enfocada en la construcción de dashboards empresariales. Muy usada en Business Intelligence, marketing, finanzas y operaciones.

- Conecta fácilmente con múltiples fuentes de datos.
- Permite filtros, parámetros, cálculos y dashboards compartibles.
- Tiene versión pública gratuita y versiones profesionales.

*Ideal para:* usuarios no técnicos, gerencias y equipos multidisciplinarios. *Requiere:* licencia o cuenta de Tableau Public.

#### Power BI

Producto de Microsoft que permite crear dashboards integrados con Excel, SQL Server, SharePoint, etc.

- Muy usado en empresas que ya trabajan con el ecosistema Microsoft.
- Permite automatizar actualizaciones y publicar dashboards en la nube.

*Ideal para:* usuarios de Excel y entornos corporativos. *Requiere:* conocimiento intermedio de Power BI Desktop.

#### Google Looker Studio (antes Google Data Studio)

Herramienta gratuita de Google para construir dashboards conectados con Google Sheets, BigQuery, Analytics, etc.

- Basada en la web.
- Integración con Gmail, Google Ads y Search Console.

*Ideal para:* marketing digital, emprendimientos y freelancers. *Requiere:* cuenta de Google.

### Casos reales de dashboards impactantes

**Caso 1: Dashboard de salud pública.** Un gobierno local implementó un dashboard con datos de vacunación, camas UCI, casos activos y fallecimientos por COVID-19. *Impacto:* permitía a ciudadanos y tomadores de decisiones monitorear la pandemia en tiempo real, por barrio y rango etario.

**Caso 2: Dashboard de producto digital.** Una startup tecnológica creó un dashboard de uso de su aplicación móvil: usuarios activos por día, tasa de retención y embudos de conversión. *Impacto:* el equipo detectó dónde los usuarios abandonaban el proceso y rediseñó esa parte de la app.

**Caso 3: Dashboard educativo.** Una universidad pública creó un dashboard para monitorear asistencia, rendimiento y deserción por facultad y semestre. *Impacto:* permitió identificar carreras con riesgo alto y priorizar intervenciones.

### Buenas prácticas de diseño y mantenimiento

- Diseña para una audiencia específica, no para todos.
- Haz pruebas de lectura con usuarios reales.
- Usa colores de forma funcional, no decorativa.
- Evita gráficos redundantes o confusos.
- Documenta las métricas: ¿qué es "cliente activo"? ¿Cómo se calcula?
- Actualiza los datos con frecuencia y automatiza si es posible.
- Mide el uso del dashboard: si nadie lo usa, algo no está funcionando.

### Checklist para tu primer dashboard

- ¿Tiene un propósito claro?
- ¿Los datos están actualizados?
- ¿Cada visualización responde una pregunta?
- ¿Tiene filtros interactivos útiles?
- ¿Se adapta a la audiencia final?
- ¿Es claro, accesible, entendible y usable?

> **Practica tú:** ejecuta el dashboard de ejemplo desde la raíz del proyecto con `python dashboard/app.py` y ábrelo en <http://127.0.0.1:8050>.

### Preguntas para reflexionar

1. ¿Qué decisiones de tu vida o trabajo se beneficiarían de un dashboard en tiempo real?
2. ¿Podrías construir uno simple con los datos que ya tienes?
3. ¿Cuál es la métrica más importante que deberías monitorear diariamente?

### Cierre del capítulo

Los dashboards no reemplazan al análisis, pero **lo hacen visible, accionable y compartible**. Son faros en medio del mar de datos: te ayudan a ver hacia dónde vas y cómo ajustar el rumbo.

> "Un buen dashboard no se mide por la cantidad de gráficos, sino por cuántas decisiones correctas ayudó a tomar."

En el siguiente capítulo aprenderás a **interpretar los datos con el rigor de la estadística**, pero sin necesidad de fórmulas intimidantes. Te enseñaré a comprender la variación, las distribuciones y los resúmenes numéricos como un verdadero analista.
