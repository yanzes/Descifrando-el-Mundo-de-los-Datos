# Appendices

---

## Appendix A: Glossary of Terms

**Accuracy.** Percentage of correct predictions of a classification model.

**Algorithm.** Set of ordered steps to solve a problem or perform a calculation.

**Exploratory Data Analysis (EDA).** Process of examining and visualizing a dataset before modeling, to understand its structure, patterns, and problems.

**Predictive analysis.** Use of historical data and models to estimate future or unknown outcomes.

**API (Application Programming Interface).** Interface that allows a program to request data or services from another system.

**Machine Learning.** Branch of artificial intelligence that builds models that learn patterns from data.

**Outlier.** Value that is far from the rest of the data. It can be an error or a real case.

**Relational database.** Set of tables related to each other through keys.

**Classification.** Predictive task that assigns a category (for example, "churns" or "does not churn").

**Correlation.** Measure between -1 and 1 that indicates the strength and direction of the linear relationship between two variables. It does not imply causation.

**Dashboard.** Visual interface that summarizes key indicators and allows exploring data with filters.

**Data Analyst.** Profile that interprets data, creates reports, and answers business questions.

**Data Scientist.** Profile that builds predictive models and works with complex data.

**DataFrame.** Table-shaped data structure (rows and columns) used by the pandas library.

**Dataset.** Organized set of data, usually in a table or file.

**Standard deviation.** Measure of how far values are from their mean. It is in the same unit as the data.

**Distribution.** Way in which the values of a variable are spread out (symmetric, skewed, etc.).

**Encoding.** Transformation of text categories into numbers so a model can use them.

**Train (training).** Part of the data used for the model to learn patterns.

**Scaling.** Transformation of numeric variables so they have a comparable scale (for example, between 0 and 1).

**Standardization.** Transformation of a variable so it has mean 0 and standard deviation 1.

**F1 Score.** Harmonic mean between precision and recall. Useful when classes are unbalanced.

**Feature.** Data column used as input for a model.

**Imputation.** Filling missing values with a calculated value or a special category.

**JOIN.** SQL operation that combines rows from two or more tables using a common column.

**Jupyter Notebook.** Interactive document with code and text cells, widely used in data analysis.

**KPI (key performance indicator).** Metric that measures progress toward an important goal.

**Primary key.** Column (or set of columns) that uniquely identifies each row of a table.

**Confusion matrix.** Table that compares a model's predictions with the real values.

**Median.** Central value of a sorted dataset. It is less sensitive to outliers than the mean.

**Mean (average).** Sum of values divided by the number of values.

**Model.** Simplified representation of a phenomenon used to explain or predict.

**Normalization.** Transformation of values so they fall in a common range, normally between 0 and 1.

**Overfitting.** When a model memorizes the training data and fails with new data.

**Pandas.** Python library for manipulating data tables.

**Precision.** Of all the positives the model predicted, how many were really positive.

**Recall (sensitivity).** Of all the real positives, how many the model detected.

**Linear regression.** Model that estimates a continuous numeric value from other variables.

**Logistic regression.** Model that estimates the probability of a binary outcome (yes/no).

**Reproducibility.** Ability of another person to get the same results with the same data and steps.

**Scikit-learn.** Python library for building and evaluating machine learning models.

**Seaborn.** Python library for statistical charts, based on Matplotlib.

**Bias.** Systematic error that favors or harms a group or outcome. It can come from the data, the method, or the person analyzing.

**SQL.** Language to query and manipulate relational databases.

**Data storytelling.** Technique to present findings with a clear narrative: context, analysis, finding, and recommendation.

**Test.** Part of the data not used for training, but to evaluate the model.

**Cross-validation.** Technique that divides the data into several partitions to evaluate a model more stably.

**Categorical variable.** Variable that represents categories (city, channel, product).

**Numeric variable.** Variable that represents quantities (age, sales, price).

**Variance.** Average of the squared differences with respect to the mean.

---

## Appendix B: Recommended Tools and Libraries

### Environment and languages

| Tool | What is it for? | How to install or get it | Chapters |
|---|---|---|---|
| Python 3.10+ | Base language of the examples | <https://www.python.org/downloads/> | 4–16 |
| Anaconda | Distribution that includes Python, Jupyter, and many libraries | <https://www.anaconda.com/download> | Intro, 14 |
| Jupyter Notebook | Writing and running code with text and charts | `pip install notebook` | 14 |
| Git | Saving versions of your project | <https://git-scm.com/downloads> | 13 |
| VS Code | Code editor with notebook support | <https://code.visualstudio.com/> | 13–14 |

### Python libraries

| Library | What is it for? | Installation | Chapters |
|---|---|---|---|
| pandas | Tables, cleaning, groupings, dates | `pip install pandas` | 4–12 |
| NumPy | Numerical calculations and arrays | `pip install numpy` | 5, 10 |
| Matplotlib | Base charts and export | `pip install matplotlib` | 7–8 |
| Seaborn | Statistical charts | `pip install seaborn` | 7–8, 10–11 |
| Plotly | Interactive charts | `pip install plotly` | 8–9 |
| scikit-learn | Models, scaling, metrics | `pip install scikit-learn` | 5, 12 |
| openpyxl | Reading and writing Excel files | `pip install openpyxl` | 16 |
| Dash | Interactive dashboards in Python | `pip install dash` | 9 |
| requests | Consuming APIs | `pip install requests` | 3, 16 |
| papermill | Running notebooks automatically | `pip install papermill` | 16 |
| ydata-profiling | Automatic EDA reports (optional) | `pip install ydata-profiling` | 11 |
| sweetviz | Visual dataset comparison (optional) | `pip install sweetviz` | 11 |
| reportlab / weasyprint | Generating PDF reports (optional) | `pip install reportlab` | 16 |

> **Tip:** install libraries inside a virtual environment (`python -m venv .venv`) to avoid mixing versions between projects.

### No-code tools

| Tool | What is it for? | Cost | Chapters |
|---|---|---|---|
| Excel / Google Sheets | Quick review, validation, simple charts | Depends on version | 4, 8 |
| OpenRefine | Visual cleaning of text data | Free | 4 |
| Power BI Desktop | Dashboards in Microsoft environments | Free (desktop) | 8–9 |
| Tableau Public | Interactive dashboards | Free with limits | 8–9 |
| Looker Studio | Web dashboards with Google data | Free | 9 |
| SQLite | Lightweight database to practice SQL | Included with Python | 6 |

### Versions used to test this book

| Library | Tested version |
|---|---|
| pandas | 3.1.x |
| NumPy | 2.5.x |
| Matplotlib | 3.11.x |
| Seaborn | 0.13.x |
| Plotly | 7.x |
| scikit-learn | 1.10.x |
| Dash | 4.x |
| openpyxl | 3.1.x |

If a function behaves differently in your version, check the official documentation (Appendix C).

---

## Appendix C: Useful Links and Downloadable Resources

### Book resources

All files are in the project folder and in the GitHub repository:

https://github.com/yanzes/Descifrando-el-Mundo-de-los-Datos

| Resource | Path | Description |
|---|---|---|
| Book in Markdown | `libro/` | Editable source of the book, one file per part |
| Book in HTML | `libro/index.html` | E-book to read in the browser, with cover, linked table of contents, and chapters |
| Book in PDF | `libro/descifrando-el-mundo-de-los-datos.pdf` | E-book in 6 × 9 inch format, with cover, paginated table of contents, and page numbering |
| Book in EPUB | `libro/descifrando-el-mundo-de-los-datos.epub` | Version for e-readers (Kindle, Apple Books, Kobo, and others) |
| Dirty data | `datos/clientes_sucios.csv` | Cleaning case from chapter 4 |
| Monthly sales | `datos/ventas_mensuales.csv` | Charts for chapters 7, 8, and 9 |
| Daily sales | `datos/ventas.csv` | Statistics, EDA, and dashboard |
| Customers | `datos/clientes.csv` | Descriptive statistics and EDA |
| Churn customers | `datos/clientes_abandono.csv` | Predictive model and capstone project |
| SQLite database | `datos/tienda.db` | SQL practice from chapter 6 |
| Weekly sales | `datos/ventas_semanales/*.xlsx` | Automation from chapter 16 |
| Notebooks | `notebooks/` | One notebook per practical chapter |
| Dashboard | `dashboard/app.py` | Interactive dashboard with Dash |
| Scripts | `scripts/` | Data generation, verification, and automation |

### Notebooks by chapter

| Notebook | Chapters | What you practice |
|---|---|---|
| `notebooks/01_preguntas_y_datos.ipynb` | 2–3 | Asking questions and exploring a dataset |
| `notebooks/02_limpieza_datos.ipynb` | 4 | Cleaning `clientes_sucios.csv` |
| `notebooks/03_transformacion.ipynb` | 5 | Encoding, grouping, and scaling variables |
| `notebooks/04_sql_basico.ipynb` | 6 | Queries, aggregations, and joins with SQLite |
| `notebooks/05_visualizacion.ipynb` | 7–8 | Matplotlib, Seaborn, and Plotly |
| `notebooks/06_estadistica_descriptiva.ipynb` | 10 | Mean, median, dispersion, and correlation |
| `notebooks/07_eda.ipynb` | 11 | Complete EDA with `clientes.csv` and `ventas.csv` |
| `notebooks/08_analisis_predictivo.ipynb` | 12 | Logistic regression and Random Forest |
| `notebooks/09_proyecto_final.ipynb` | Appendix E | End-to-end capstone project |

### Official documentation

- Python: <https://docs.python.org/3/>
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

### Open data and practice

- Datos Abiertos Colombia: <https://www.datos.gov.co/>
- Spanish Government Open Data: <https://datos.gob.es/>
- European Union Open Data Portal: <https://data.europa.eu/>
- Kaggle (datasets and competitions): <https://www.kaggle.com/datasets>
- UCI Machine Learning Repository: <https://archive.ics.uci.edu/>
- Google Dataset Search: <https://datasetsearch.research.google.com/>
- Our World in Data: <https://ourworldindata.org/>

### Courses and communities

- Kaggle Learn: <https://www.kaggle.com/learn>
- DataCamp: <https://www.datacamp.com/>
- Coursera: <https://www.coursera.org/>
- Khan Academy (statistics): <https://www.khanacademy.org/math/statistics-probability>
- Towards Data Science: <https://towardsdatascience.com/>
- Stack Overflow: <https://stackoverflow.com/>

### Recommended books

- *The Art of Data Science*, Roger D. Peng and Elizabeth Matsui (open book: <https://bookdown.org/rdpeng/artofdatascience/>).
- *Python for Data Analysis*, Wes McKinney (3rd edition, O'Reilly).
- *Storytelling with Data*, Cole Nussbaumer Knaflic (Wiley).
- *Naked Statistics*, Charles Wheelan (W. W. Norton).
- *Data Science for Business*, Foster Provost and Tom Fawcett (O'Reilly).

---

## Appendix D: Solutions to Selected Exercises

The answers are suggestions. Many open questions admit more than one correct solution.

### Chapter 2: Asking the right questions

**Exercise 1.** Rewrite "How is the business doing?"

*Suggested solution:* "How did monthly sales vary over the last six months by channel (store and online) and which channel explains the largest drop?" It is specific (variable, period, segment) and can be answered with data.

**Exercise 2.** Predictive question.

*Suggested solution:* "Which customers are most likely not to renew their subscription next month?" Another option: "How many coffee units will be sold in December based on the last three years?"

**Exercise 3.** Exploratory questions with date, product, price, city, and channel.

*Suggested solutions:*

- Which product generates the most revenue in each city?
- Does the online channel sell more than the physical store in every month?
- How does the average price per product change over time?
- Which city has the highest average ticket?
- Are there months with sales drops in any channel?

### Chapter 3: Sources, types, and context

**Mini practical case.**

- *Type of data:* structured. Name, date, product, amount, channel, and department are columns with a defined format. Name and product are qualitative; amount is quantitative; date is temporal.
- *Likely source:* the company's sales or billing system (internal source).
- *Needed context:* does the amount include taxes? In what currency is it? Is the name the buyer's or the seller's? Are there returns? Is the channel always recorded? What period does it cover? Is there personal data that requires protection?

### Chapter 4: Data cleaning

**Exercise.** Clean `datos/clientes_sucios.csv` and answer: how many unique customers remain? What problems did you find?

*Solution:* the complete code is in chapter 4 and in `notebooks/02_limpieza_datos.ipynb`. Result: 3 unique customers remain (Laura Gómez, Pedro Duarte, and Juan Rodríguez). Problems: duplicates with different capitalization, city written in three ways, impossible age (300), dates in several formats, and empty ages.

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

print("Unique customers:", len(df))
df
```

### Chapter 5: Transformation

**Exercise.** With `datos/clientes.csv`, create an `grupo_edad` column (Young: 18–29, Adult: 30–49, Senior: 50 or older), convert `ciudad` into dummy variables, and normalize `total_compra` between 0 and 1.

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

### Chapter 6: SQL

**Exercise.** Answer the four questions of the practical case using `datos/tienda.db`.

```sql
-- 1. How many sales were made in total in February 2024?
SELECT COUNT(*) AS total_ventas
FROM ventas
WHERE fecha BETWEEN '2024-02-01' AND '2024-02-29';

-- 2. What was the best-selling product (by quantity)?
SELECT p.nombre, SUM(v.cantidad) AS unidades
FROM ventas v
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY p.nombre
ORDER BY unidades DESC
LIMIT 1;

-- 3. What is the total spending by city?
SELECT c.ciudad, SUM(v.cantidad * p.precio) AS gasto_total
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN productos p ON v.id_producto = p.id_producto
GROUP BY c.ciudad
ORDER BY gasto_total DESC;

-- 4. Which customers bought more than 5 times?
SELECT c.nombre, COUNT(*) AS numero_compras
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
GROUP BY c.nombre
HAVING COUNT(*) > 5
ORDER BY numero_compras DESC;
```

### Chapter 7: Visualization

**Guided exercise.** With `datos/ventas_mensuales.csv`:

- The **Online** channel sells more than Store in every month.
- Total sales grow from January to December, with a drop in April.
- The largest difference between channels occurs in December (70,000 vs. 98,000).

```python
import pandas as pd

ventas = pd.read_csv("datos/ventas_mensuales.csv")
pivote = ventas.pivot(index="mes", columns="canal", values="ventas")
pivote["diferencia"] = pivote["Online"] - pivote["Tienda"]
pivote
```

### Chapter 10: Descriptive statistics

**Exercise.** With `datos/clientes.csv`, calculate the mean and median of `total_compra` by city and answer: which city has the most consistent spending?

```python
import pandas as pd

clientes = pd.read_csv("datos/clientes.csv")
resumen = clientes.groupby("ciudad")["total_compra"].agg(["mean", "median", "std"])
resumen
```

*Solution:* the city with the lowest standard deviation (`std`) is the most consistent. Also compare the mean and median: if they are very different, there are extreme values pulling the mean.

### Chapter 11: EDA

**Exercise.** With `datos/ventas.csv`, answer: which product generates the most revenue? Which channel sells more? Are there outlier sales?

```python
import pandas as pd

ventas = pd.read_csv("datos/ventas.csv")
print(ventas.groupby("producto")["ventas"].sum().sort_values(ascending=False))
print()
print(ventas.groupby("canal")["ventas"].sum())
print()
print(ventas["ventas"].describe())
```

*Solution:* the product with the highest `ventas` sum is the one that generates the most revenue (normally the French press, due to its price). The channel with the highest sum sells more. To detect outliers, compare the maximum of `describe()` with the 75th percentile: if it is far above, review those rows with `ventas.nlargest(5, "ventas")`.

### Chapter 12: Predictive analysis

**Exercise.** Train a logistic regression with `datos/clientes_abandono.csv` using `frecuencia_compra`, `meses_activo`, and `reclamos`. Answer: which variable has the most weight?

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

*Solution:* the coefficient with the largest absolute value is the one that weighs the most. In this dataset, `frecuencia_compra` usually has a strong negative coefficient (more purchases → less churn) and `reclamos` has a positive coefficient (more complaints → more churn).

### Chapter 16: Automation

**Exercise.** Combine the four files in `datos/ventas_semanales/` and calculate total sales by product.

```python
import glob
import pandas as pd

archivos = glob.glob("datos/ventas_semanales/ventas_*.xlsx")
df = pd.concat([pd.read_excel(f) for f in archivos], ignore_index=True)
df.groupby("producto")["ventas"].sum().sort_values(ascending=False)
```

*Solution:* the product with the highest sum is the one that contributes the most revenue in the period. The complete pipeline, which also generates a chart and a report, is in `scripts/automatizacion/pipeline_reporte.py`.

---

## Appendix E: Guided Capstone Project

### Title: Which customers will churn? An end-to-end project

**Objective:** apply everything learned in a complete project: question, data, cleaning, EDA, model, evaluation, conclusions, and communication.

**Dataset:** [`datos/clientes_abandono.csv`](../datos/clientes_abandono.csv) (400 customers).

**Support notebook:** [`notebooks/09_proyecto_final.ipynb`](../notebooks/09_proyecto_final.ipynb).

### Step 1: Understand the problem and the decision

A services company wants to reduce customer loss. Management needs to know **which customers are most at risk of churning** to contact them before they leave.

- **Question:** which customer characteristics are related to churn and which customers are at highest risk?
- **Decision it enables:** prioritize a retention campaign with a limited budget.
- **Success:** detect most customers who churn (high recall), understand which variables are related to churn, and propose actionable recommendations. High accuracy with low recall is useless: it means the model lets many customers who actually leave slip away.

### Step 2: Know the data

| Column | Type | Description |
|---|---|---|
| `cliente_id` | Identifier | Unique customer number |
| `edad` | Numeric | Age in years |
| `frecuencia_compra` | Numeric | Purchases in the last year |
| `meses_activo` | Numeric | Time as a customer |
| `reclamos` | Numeric | Registered complaints |
| `canal` | Categorical | Store or Online |
| `abandono` | Binary | 1 = churned, 0 = still active |

```python
import pandas as pd

df = pd.read_csv("datos/clientes_abandono.csv")
print("Rows and columns:", df.shape)
print(df.dtypes)
df.head()
```

### Step 3: Review quality and clean

```python
print("Missing values per column:")
print(df.isnull().sum())
print("\nDuplicates:", df.duplicated().sum())
print("\nSummary:")
df.describe()
```

**Questions to document:** are there missing values? Are there duplicates? Are the ranges reasonable? Is the `abandono` variable balanced?

```python
df["abandono"].value_counts(normalize=True).round(3)
```

### Step 4: Exploratory analysis

```python
import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(x="abandono", data=df)
plt.title("Churn distribution (0 = active, 1 = churned)")
plt.show()
```

```python
sns.boxplot(x="abandono", y="frecuencia_compra", data=df)
plt.title("Purchase frequency by churn")
plt.show()
```

```python
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlations between numeric variables")
plt.show()
```

```python
df.groupby("canal")["abandono"].mean().round(3)
```

**Expected findings:** customers who churn usually have lower purchase frequency, fewer active months, and more complaints. The Online channel usually shows a higher churn rate.

> **Observe the imbalance:** approximately 1 in 3 customers in the dataset churned. A model that always predicts "active" would have high accuracy but a recall of 0 for churn. That is why you must look at precision, recall, and F1, not only accuracy.

### Step 5: Prepare the data and train models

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

# Version with balanced weights: improves recall of the minority class
logistica_bal = LogisticRegression(max_iter=1000, class_weight="balanced")
logistica_bal.fit(X_train, y_train)
pred_bal = logistica_bal.predict(X_test)

bosque = RandomForestClassifier(n_estimators=100, random_state=42)
bosque.fit(X_train, y_train)
pred_rf = bosque.predict(X_test)

print("Logistic regression:", round(accuracy_score(y_test, pred_log), 3))
print("Balanced logistic regression:", round(accuracy_score(y_test, pred_bal), 3))
print("Random Forest:", round(accuracy_score(y_test, pred_rf), 3))
```

> **Compare:** the balanced version usually lowers accuracy a little and raises recall for churning customers quite a bit. In a real case, decide which error costs you more: letting a customer go or over-contacting someone who was not leaving.

### Step 6: Evaluate and interpret

```python
print("Confusion matrix (logistic regression):")
print(confusion_matrix(y_test, pred_log))
print()
print(classification_report(y_test, pred_log, target_names=["Activo", "Abandona"]))
```

```python
for nombre, coef in zip(X.columns, logistica.coef_[0]):
    print(f"{nombre}: {coef:.3f}")
```

**Questions to answer in your conclusions:**

- Which model has better accuracy? Is accuracy enough to choose?
- What happens if the model does not detect customers who churn (false negatives)?
- Which variables increase or reduce risk?
- What limits does the analysis have? (synthetic data, a single snapshot in time, no satisfaction variables, etc.)

### Step 7: Turn findings into recommendations

Write 3 concrete recommendations. Example:

1. Contact customers with 3 or more complaints and low purchase frequency.
2. Review the Online channel experience, where the churn rate is higher.
3. Measure the campaign result with a control group to know if it really reduces churn.

### Step 8: Deliverables

- Documented notebook with the complete analysis.
- One-page executive summary with context, finding, recommendation, and limits.
- Optional: a dashboard with the main indicators.

### Evaluation rubric

| Criterion | Insufficient | Acceptable | Excellent |
|---|---|---|---|
| Question and context | No clear question | Clear question but no associated decision | Clear question, decision, and success criteria defined |
| Data quality | Does not review missing values or duplicates | Reviews and documents | Reviews, documents, and justifies each decision |
| EDA | Only shows charts | Charts with interpretation | Clear findings connected to the question |
| Model | Trains without evaluating | Trains and compares metrics | Compares, interprets errors, and explains limits |
| Communication | Results without conclusion | Clear conclusion | Actionable recommendations and honest limits |
| Reproducibility | Cannot be run | Runs with help | Runs end to end and is documented |

### Additional challenges

1. Add the `canal` variable to the model using `pd.get_dummies` and compare the result.
2. Try different values of `test_size` and `random_state`. Does accuracy change much?
3. Calculate the confusion matrix of the Random Forest and compare it with the logistic regression one.
4. Write a function that receives a new customer's data and returns their churn probability.
5. Create a dashboard in `dashboard/app.py` with the project indicators.

Congratulations! You completed a data project from start to finish. That is the kind of work you can show in your portfolio.
