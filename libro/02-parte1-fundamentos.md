# Parte I – Fundamentos del Pensamiento Analítico

---

## Capítulo 1: El Arte de la Ciencia de Datos

> "La ciencia de datos no es solo matemática y programación: es hacer las preguntas correctas, entender el contexto y transformar números en decisiones que importan."

### ¿Qué es la ciencia de datos?

Imagina que eres un detective del siglo XXI. Pero en lugar de lupa y gabardina, tienes un teclado, una base de datos y una libreta llena de preguntas. Eso es, en esencia, lo que hace un científico de datos.

La ciencia de datos es la disciplina que combina habilidades estadísticas, conocimiento del negocio y programación para convertir datos crudos en **información útil y accionable**. Es una mezcla de arte y ciencia, donde analizas lo que otros ignoran, ves patrones ocultos y cuentas historias que impactan decisiones.

No se trata solo de algoritmos sofisticados o modelos predictivos. Se trata de tener la curiosidad y el pensamiento crítico para hacer la pregunta correcta, reunir la información adecuada, limpiarla, analizarla, visualizarla y comunicarla.

### Ciclo de vida del análisis de datos

Al igual que una planta necesita varias etapas para crecer, un análisis de datos exitoso sigue un ciclo de vida. Saltarse pasos puede llevar a resultados confusos o, peor aún, a decisiones erradas.

1. **Plantear la pregunta correcta.** Todo empieza con una duda: ¿por qué han bajado las ventas?, ¿quiénes son nuestros mejores clientes?, ¿dónde se están generando los costos? Sin una buena pregunta, los datos no tienen dirección.
2. **Recolección de datos.** Desde encuestas, bases de datos internas, hojas de Excel, APIs o sensores. La materia prima del análisis es diversa. Aquí empieza el trabajo sucio y fascinante.
3. **Limpieza y preparación de datos.** La mayor parte del trabajo está aquí (con frecuencia se habla de un 70–80 %). Datos incompletos, errores humanos, duplicados… ¡el caos! Con paciencia y herramientas como Pandas, todo se organiza.
4. **Análisis exploratorio y modelado.** Gráficos, tablas, relaciones entre variables. Aquí se revelan patrones y nacen ideas. Si hace falta, aplicamos modelos predictivos o de segmentación.
5. **Visualización y comunicación.** No basta con entender los datos: hay que contarlos bien. Con gráficos claros y un buen storytelling, convencemos y explicamos.
6. **Toma de decisiones.** Todo análisis busca generar acción: cambiar una estrategia, optimizar un proceso, diseñar un nuevo producto.

El ciclo no siempre es lineal. Muchas veces vuelves a la pregunta inicial o a la limpieza cuando descubres algo nuevo.

### Roles en el mundo del análisis

El mundo de los datos es diverso y existen varios perfiles que se complementan:

| Rol | ¿Qué hace? |
|---|---|
| Data Analyst | Interpreta datos, crea dashboards y responde preguntas específicas. |
| Data Scientist | Desarrolla modelos predictivos, trabaja con big data y experimentación. |
| BI Analyst | Crea reportes ejecutivos y extrae hallazgos para el negocio con herramientas visuales como Power BI o Tableau. |

Todos tienen una base común: **pensamiento analítico, dominio de herramientas y habilidad para comunicar**. No necesitas elegir uno desde ya: puedes explorarlos todos y adaptarte según el proyecto o la empresa.

### Herramientas comunes en el análisis de datos

El maletín de un buen analista tiene herramientas como:

- **Python:** ideal para automatizar, limpiar, modelar y visualizar.
- **Pandas y NumPy:** los caballos de batalla para manipular datos.
- **SQL:** el lenguaje universal para extraer información de bases de datos.
- **Excel:** sí, todavía es útil, especialmente para visualizar o validar rápido.
- **Seaborn y Plotly:** para gráficos bellos y comprensibles.
- **Jupyter Notebooks:** para mezclar código, explicación y visualización en un solo lugar.

No necesitas dominarlas todas de inmediato. Este libro te irá llevando poco a poco por ellas, con ejemplos claros.

### Inspiración: The Art of Data Science

Este capítulo se inspira en la obra *The Art of Data Science* de Roger D. Peng y Elizabeth Matsui, quienes proponen ver el análisis de datos como un proceso narrativo, iterativo y profundamente humano. Ellos no hablan solo de modelos matemáticos, sino del viaje de entender una pregunta, sumergirse en los datos y contar la historia detrás de ellos. Y eso es lo que tú harás aquí. Paso a paso.

### Tips del capítulo

- Preguntar bien es más importante que modelar rápido.
- Nunca subestimes el poder de limpiar los datos.
- El mejor gráfico no es el más colorido, sino el que se entiende.
- Cometer errores es parte del aprendizaje. ¡Experimenta sin miedo!

### Preguntas para reflexionar

1. ¿Qué problema real te gustaría resolver usando datos?
2. ¿Conoces alguna situación en tu entorno donde se tomen decisiones sin evidencia?
3. ¿Qué rol del mundo de los datos te llama más la atención?

¿Listo para entrenar tu pensamiento crítico? Vamos al **Capítulo 2: Preguntar Bien es Mitad del Análisis**, donde aprenderás que toda buena respuesta comienza con una pregunta poderosa.

---

## Capítulo 2: Preguntar Bien es Mitad del Análisis

> "Un mal análisis con una buena pregunta aún puede enseñarte algo. Pero un gran modelo con una mala pregunta… solo te llevará a conclusiones inútiles."

### La importancia de formular buenas preguntas

Antes de abrir un archivo Excel o escribir una sola línea de código, necesitas algo mucho más poderoso: **una pregunta clara, específica y útil**.

Analizar datos no es buscar "a ver qué encontramos". Es como ser un explorador: necesitas saber **a dónde vas**, qué estás buscando y qué harás cuando lo encuentres. Los datos no hablan solos. Necesitan preguntas que los despierten.

Una buena pregunta guía todo el análisis:

- ¿Qué datos recolectar?
- ¿Cómo prepararlos?
- ¿Qué tipo de visualización usar?
- ¿Qué modelos aplicar?
- ¿A quién comunicar los resultados?

Por eso, **saber preguntar es una de las habilidades más valiosas de cualquier analista**.

### Tipos de preguntas en análisis de datos

No todas las preguntas son iguales. Dependiendo del objetivo, podemos clasificarlas en:

| Tipo de pregunta | Ejemplo | Objetivo principal |
|---|---|---|
| Exploratoria | ¿Qué variables están relacionadas con la satisfacción? | Descubrir patrones o comportamientos |
| Descriptiva | ¿Cuántas ventas se generaron por región este mes? | Resumir y entender lo que ha pasado |
| Diagnóstica | ¿Por qué bajaron los ingresos el último trimestre? | Buscar causas detrás de un fenómeno |
| Predictiva | ¿Cuáles clientes podrían dejar de comprar el próximo mes? | Anticiparse a eventos futuros |
| Prescriptiva | ¿Qué promociones debemos ofrecer para retener clientes? | Sugerir decisiones a partir de los datos |
| Causal | ¿Esta campaña realmente aumentó las ventas? | Evaluar relaciones de causa y efecto |

> **Dato:** muchos errores en proyectos de datos vienen por no saber qué tipo de pregunta estamos intentando responder.

### Errores comunes al formular preguntas

1. **Preguntas demasiado amplias o vagas.**
   - Mal: "¿Qué está pasando con los clientes?"
   - Bien: "¿Cuál fue la tasa de retención mensual en los últimos seis meses y cómo varía por segmento?"
2. **Preguntar sin contexto.** Antes de preguntar, entiende el negocio o la realidad detrás del dato. No es lo mismo analizar ventas de helado en Bogotá que en Barranquilla.
3. **Hacer preguntas que los datos no pueden responder.** Si tus datos no incluyen edades, no puedes responder: "¿Qué grupo etario compra más?". Solución: redefine la pregunta o busca nuevas fuentes.
4. **Buscar confirmar creencias en lugar de descubrir.** Cuidado con los sesgos. Analizar para "probar que tenías razón" es el camino más corto al autoengaño.

### Cómo formular una buena pregunta analítica

Esta es una receta sencilla:

1. **Define el contexto:** ¿qué estás intentando entender? ¿Para quién es el análisis?
2. **Sé específico:** ¿qué variable o fenómeno te interesa? ¿En qué periodo?
3. **Asegúrate de que sea medible:** ¿tienes datos suficientes para responderla?
4. **Alinea con una decisión o acción:** ¿qué cambiará si tienes una buena respuesta?

### Ejercicios prácticos (¡hazlos tú!)

**Ejercicio 1.** Reescribe esta pregunta para hacerla más útil para un análisis: "¿Cómo está el negocio?"

**Ejercicio 2.** Piensa en una pregunta predictiva que podrías hacer en tu trabajo, estudio o emprendimiento.

**Ejercicio 3.** Dado este conjunto de datos:

- Fecha de compra
- Producto vendido
- Precio
- Ciudad
- Canal de venta (online / tienda física)

¿Qué preguntas exploratorias podrías hacer?

> Las soluciones sugeridas están en el **Anexo D**. Además, puedes practicar con el notebook [`notebooks/01_preguntas_y_datos.ipynb`](../notebooks/01_preguntas_y_datos.ipynb) y el dataset [`datos/ventas.csv`](../datos/ventas.csv).

### Tip del capítulo

> "Una buena pregunta puede salvar semanas de análisis sin sentido."

No necesitas saber de modelos estadísticos complejos para empezar a pensar como un analista. Solo necesitas **curiosidad estructurada** y **preguntas con propósito**.

### Preguntas para reflexionar

1. ¿Sueles hacer preguntas concretas o amplias cuando necesitas datos?
2. ¿Has tomado decisiones alguna vez sin tener evidencia clara?
3. ¿Puedes pensar en una pregunta que haya cambiado la forma en que viste un problema?

¿Preparado para empezar a entender qué datos usar y de dónde sacarlos? Nos vemos en el **Capítulo 3: Fuentes, Tipos y Contexto de los Datos**.

---

## Capítulo 3: Fuentes, Tipos y Contexto de los Datos

> "Antes de analizar datos… tienes que encontrarlos, entenderlos y respetarlos."

### Diferentes tipos de datos: ¿con qué estamos trabajando?

Los datos no vienen en un solo formato ni hablan el mismo idioma. Algunos son ordenados como una planilla de Excel; otros son desordenados como una conversación de WhatsApp. Saber qué tipo de datos tienes entre manos es clave para analizarlos con éxito.

**Según su naturaleza:**

| Tipo | Ejemplo | ¿Qué los hace especiales? |
|---|---|---|
| Cuantitativos | Precio, edad, número de ventas | Son medibles numéricamente |
| Cualitativos | Color de producto, opinión del cliente | Representan categorías o descripciones |

**Según su estructura:**

| Tipo | Ejemplo | Característica principal |
|---|---|---|
| Estructurados | Base de datos con columnas definidas | Organizados, fáciles de consultar con SQL |
| Semiestructurados | Archivos JSON o XML | No son una tabla, pero tienen cierta forma reconocible |
| No estructurados | Imágenes, audios, correos, comentarios | Desorganizados, requieren procesamiento especial |

### Fuentes internas y externas de datos

Una buena pregunta analítica necesita alimentarse de **buenas fuentes**. Algunas están al alcance de la mano; otras hay que salir a buscarlas.

**Fuentes internas:** son los datos que ya existen dentro de tu organización o proyecto.

- Ventas históricas
- Encuestas a clientes
- Registros de asistencia
- Base de datos de empleados
- Tráfico en el sitio web

*Ventaja:* suelen estar alineadas al negocio. *Riesgo:* pueden tener errores o estar incompletas.

**Fuentes externas:** datos que vienen de fuera, ya sean públicos o de terceros.

- Datos abiertos del gobierno (por ejemplo, <https://www.datos.gov.co>)
- APIs públicas (clima, monedas, noticias)
- Redes sociales
- Web scraping (extraer información de páginas web)
- Datos comprados o de investigación de mercado

*Ventaja:* permiten comparar, enriquecer o validar. *Riesgo:* hay que evaluar su calidad, licencia y confiabilidad.

### Introducción a APIs, bases de datos y web scraping

Hay tres formas modernas de conseguir datos sin descargar archivos manualmente:

1. **APIs (Application Programming Interfaces).** Son como "ventanas" que otros sistemas abren para darte datos en tiempo real. Una API de clima puede darte la temperatura actual de cualquier ciudad con solo una petición. Se usan con Python y librerías como `requests`.
2. **Bases de datos.** Sistemas como MySQL, PostgreSQL o SQL Server almacenan grandes cantidades de datos estructurados. Una base de datos de un supermercado puede tener millones de registros de productos, ventas y clientes. Se consultan con SQL para extraer justo lo que necesitas.
3. **Web scraping.** Cuando no hay API ni base de datos, usamos código para "leer" sitios web y extraer contenido. Por ejemplo, extraer precios de productos de una tienda en línea para compararlos. Se hace con Python y herramientas como BeautifulSoup o Selenium.

> **Ojo:** no todos los sitios permiten scraping. Consulta sus políticas y sus términos de uso antes de hacerlo.

### El contexto detrás de los datos: ¡no te saltes esta parte!

Tener datos no es lo mismo que entenderlos. ¿De dónde vienen? ¿Quién los recolectó? ¿Con qué objetivo? ¿Hay sesgos? ¿Faltan datos? ¿Cómo se midieron?

Por ejemplo: si analizas salarios pero no sabes si son mensuales, quincenales o brutos frente a netos, tu análisis podría ser un desastre.

Conocer el contexto es más importante que aplicar un modelo complejo.

### Mini caso práctico

Tienes acceso a estos datos:

- Nombre del cliente
- Fecha de compra
- Producto comprado
- Monto total
- Canal (online / tienda física)
- Departamento del país

Preguntas:

- ¿Qué tipo de datos son?
- ¿Qué fuente podrían tener?
- ¿Qué contexto necesitarías para analizarlos bien?

> Solución sugerida en el **Anexo D**. Para explorar un dataset real de este tipo, abre [`notebooks/01_preguntas_y_datos.ipynb`](../notebooks/01_preguntas_y_datos.ipynb) con [`datos/ventas.csv`](../datos/ventas.csv).

### Tips clave del capítulo

- No todos los datos son iguales. Aprende a clasificarlos.
- Las mejores fuentes a veces ya están en tu organización.
- Usa APIs y scraping para mantener tus datos frescos, siempre dentro de lo permitido.
- Entender el **por qué** y el **cómo** se recolectaron los datos es tan importante como los datos mismos.

### Preguntas para reflexionar

1. ¿Qué tipo de datos manejas en tu día a día?
2. ¿Conoces su fuente y confiabilidad?
3. ¿Qué harías diferente si entendieras mejor el contexto de esos datos?

Ahora que sabes qué tipos de datos existen y dónde encontrarlos, en el próximo capítulo descubrirás qué hacer con ellos cuando vienen sucios, incompletos o llenos de errores: ¡prepárate para entrar a la jungla de la limpieza de datos!
