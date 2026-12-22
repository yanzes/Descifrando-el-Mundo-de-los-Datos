# Part II – Data Preparation and Cleaning

---

## Chapter 4: The Messy Reality of Data

> "Perfect data does not exist. And if it does… be suspicious."

### Why clean data?

Imagine you are going to cook with ingredients that have been out of the fridge for days, others are expired, and some you do not even know what they are. Would you risk making dinner with that? Probably not.

That is how most **data in its natural state** looks: incomplete, duplicated, messy, with spelling errors, inconsistent formats, and values that make no sense. Welcome to the real 80 % of an analyst's time: cleaning, reviewing, correcting, and getting data into decent shape to work with.

Why is it so important? Because an analysis is only as good as the data that feeds it.

> Dirty data → misleading models → wrong decisions.

### Common data problems (and how to detect them)

These are the classic "villains" of the analysis world:

**1. Missing values (NaN, NULL, empty).** Fields that should have information… and do not. For example, an age column with empty cells or dashes.

- Delete rows if there are few and they do not represent an important group.
- Impute (fill) with means, median, or a special category such as "Unknown".
- Investigate the cause: was it a data entry error or something systematic?

**2. Duplicate data.** Repeated records that inflate the analysis without providing information. For example, the same purchase recorded twice in the sales database.

- Use `.drop_duplicates()` in pandas.
- Validate whether the duplicate has subtle differences.

**3. Outliers or anomalies.** Values that escape completely from the rest. They are not always errors, but they can be. For example, a customer who bought 400 shoes in one day: wholesaler or data entry error?

- Visualize with boxplots or histograms.
- Confirm with the team whether they are real.
- Decide whether to exclude or handle them separately.

**4. Format and spelling errors.** Badly written dates, names with or without accents, "Bogotá" written as "bogota", "BOGOTA", "Bgta", etc. For example, a date column with formats "01/01/2023", "2023-01-01", and "January 1, 2023".

- Standardize with functions like `pd.to_datetime()`.
- Convert text to uppercase or lowercase.
- Use replacement functions or regular expressions.

### Data cleaning tools

These are your brooms, vacuum cleaners, and special cleaners:

| Tool | What is it for? |
|---|---|
| Pandas (Python) | Cleaning, imputation, removing duplicates, transforming columns |
| Excel | Quick manual review, filters, visual validation |
| SQL | Detection of nulls, duplicates, and data entry errors in databases |
| OpenRefine | Powerful visual tool to detect errors in large volumes of text |

### Practical case: cleaning step by step

Suppose you have this customer dataset in [`datos/clientes_sucios.csv`](../datos/clientes_sucios.csv):

| nombre_cliente | edad | ciudad | fecha_registro |
|---|---|---|---|
| Laura Gómez | 28 | Bogotá | 2022/05/25 |
| Pedro Duarte | *(vacío)* | bgta | 05-01-2022 |
| laura gomez | 28 | BOGOTÁ | 25.05.2022 |
| JUAN RODRIGUEZ | 300 | Medellín | 2022/04/15 |
| Pedro Duarte | *(vacío)* | Bgta | 05/01/2022 |

**Detected problems:**

- Pedro duplicates (same person, same date, different spelling).
- Capitalization and accent errors ("Laura Gómez" vs. "laura gomez").
- Inconsistent city (Bogotá, bgta, BOGOTÁ…).
- Juan's age = 300 (impossible).
- Dates with multiple formats.
- Potential Laura duplicate with a differently written name.

**First, explore the file:**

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

**Now clean step by step:**

```python
import unicodedata


def sin_acentos(texto):
    return "".join(
        c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c)
    )


# 1. Names in uppercase, without extra spaces and without accents
df["nombre_cliente"] = df["nombre_cliente"].str.strip().str.upper().map(sin_acentos)

# 2. Unify the city with a replacement dictionary
mapa_ciudades = {"BGTA": "BOGOTÁ", "BOGOTA": "BOGOTÁ", "BOGOTÁ": "BOGOTÁ"}
df["ciudad"] = df["ciudad"].str.strip().str.upper().replace(mapa_ciudades)

# 3. Convert age to number and flag out-of-range values (0 to 110)
df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
df.loc[(df["edad"] < 0) | (df["edad"] > 110), "edad"] = pd.NA

# 4. Convert dates with mixed formats (day first: 05-01-2022 = January 5)
df["fecha_registro"] = pd.to_datetime(df["fecha_registro"], format="mixed", dayfirst=True)

# 5. Remove exact duplicates
df = df.drop_duplicates().reset_index(drop=True)
df
```

**Result:** three unique customers remain (Laura, Pedro, and Juan). Juan's age is left empty to review with the team, Pedro's remains empty because it was not in the file, and duplicates are gone. Every cleaning decision should be documented in the notebook.

<figure class="figura">
<img src="assets/fig-clientes-antes-despues.png" alt="Comparative table: before and after cleaning datos/clientes_sucios.csv" />
<figcaption><strong>Figure 4.1.</strong> Before and after cleaning <code>datos/clientes_sucios.csv</code>. In red, the cells with problems: duplicates, names and cities not unified, an impossible age, and dates with mixed formats. On the right is the clean table: three unique customers and Juan's age left empty for review.</figcaption>
</figure>

> **Practice:** open [`notebooks/02_limpieza_datos.ipynb`](../notebooks/02_limpieza_datos.ipynb). There you will find this case step by step and an additional exercise.

### Key chapter tips

- Do not get frustrated: cleaning data is normal (and even therapeutic).
- Document the changes you make: that is called **reproducibility**.
- Always visualize before and after cleaning.
- Cleaning is also analysis!

### Questions for reflection

1. What data errors have you seen most often in your job or studies?
2. What decisions could have been affected by dirty data without you knowing?
3. Would you dare to clean a dataset like this yourself with Python or Excel?

You survived the first cleaning! In the next chapter you will learn to **transform and standardize** that freshly cleaned data, so it is ready for analysis, models, or visualizations.

---

## Chapter 5: Transformation and Standardization

> "Cleaning data is like washing clothes; transforming it is like ironing, folding, and organizing it by color. Everything looks better, and it is more useful."

### What is transforming data?

Transforming data is like preparing ingredients before cooking: they must not only be clean; they must also be **cut, organized, and ready for action**.

In practical terms, it means converting columns, adjusting scales, grouping categories, converting formats, and preparing variables so they speak the same language.

### Encoding categorical variables

Models and many visualizations need **categories to be transformed into numbers**. Why? Because a model does not understand "Bogotá", "Medellín", or "Cali", but it can work with 0, 1, 2.

| Technique | What does it do? | Example |
|---|---|---|
| Label Encoding | Assigns an integer to each category | "Bogotá" → 0, "Cali" → 1 |
| One-Hot Encoding | Creates a binary column for each category | "Ciudad_Bogotá" → 1 or 0 |

In Python you can use `scikit-learn`:

```python
from sklearn.preprocessing import OneHotEncoder
```

Or something simpler with pandas:

```python
import pandas as pd

df = pd.DataFrame({"ciudad": ["bogotá", "medellín", "cali"]})
pd.get_dummies(df["ciudad"])
```

> **Note:** in pandas 2.x and 3.x, `pd.get_dummies` returns boolean columns (`True`/`False`). If you need 0 and 1, add `dtype=int`: `pd.get_dummies(df["ciudad"], dtype=int)`.

### Normalization and data scaling

Not all numeric variables are on the same scale, and that **can bias the analysis or the model**.

- **Normalize:** bring values to a range between 0 and 1.
- **Standardize:** transform values so they have mean 0 and standard deviation 1.

Example:

| Age | Income |
|---|---|
| 25 | 3,000,000 |
| 45 | 15,000,000 |

Without scaling, some models may give more weight to income just because it has larger numbers.

In Python:

```python
from sklearn.preprocessing import MinMaxScaler, StandardScaler
```

> **Important:** scalers are fitted (`fit`) with the training data and applied (`transform`) to new data. This prevents information from the test set from leaking into training.

### Grouping and categorizing numeric variables

Sometimes we want to **convert numeric variables into ranges or categories**, such as:

- Age → young, adult, senior
- Income → low, medium, high

Example in pandas:

```python
import pandas as pd

df = pd.DataFrame({"edad": [28, 47, 19]})
df["rango_edad"] = pd.cut(
    df["edad"], bins=[0, 25, 45, 100], labels=["Joven", "Adulto", "Mayor"]
)
df
```

### Step-by-step transformation example

You have this dataset:

| name | age | income | city |
|---|---|---|---|
| Laura | 28 | 3,000,000 | bogotá |
| Pedro | 47 | 9,000,000 | Medellín |
| Ana | 19 | 1,500,000 | cali |

Goals:

- Unify city
- Convert city to dummy variables
- Group ages
- Scale income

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

# 1. Unify city
df["ciudad"] = df["ciudad"].str.lower()

# 2. One-hot encoding
df = pd.get_dummies(df, columns=["ciudad"], dtype=int)

# 3. Group age
df["grupo_edad"] = pd.cut(
    df["edad"], bins=[0, 25, 45, 100], labels=["Joven", "Adulto", "Mayor"]
)

# 4. Scale income
scaler = MinMaxScaler()
df["ingresos_norm"] = scaler.fit_transform(df[["ingresos"]])

df
```

**Result:** clean, coherent data ready to analyze, visualize, or model.

### Key tools for transforming

| Tool | What does it do well? |
|---|---|
| Pandas | Simple and fast transformations |
| NumPy | Advanced mathematical operations |
| Scikit-learn | Scaling, encoding, and model preparation |
| OpenRefine | Mass categorization and cleaning with a graphical interface |

### Key chapter tips

- Do not transform everything "just because": have a clear purpose.
- Save transformed changes for reproducibility.
- Apply transformations in documented notebooks.
- Check the before and after with `.head()` or visualizations.

> **Practice:** open [`notebooks/03_transformacion.ipynb`](../notebooks/03_transformacion.ipynb) and work with [`datos/clientes.csv`](../datos/clientes.csv).

### Questions for reflection

1. Have your data ever had such different values that a chart came out distorted?
2. Have you ever had to group data into ranges (for example, by age or income)?
3. Did you know that transforming badly can alter the final result of an analysis?

You already have your data clean and transformed! In the next chapter you will learn to work with **relational databases**, where most data lives and waits to be queried with elegance (and SQL).

---

## Chapter 6: Basic Database Handling

> "If data were gold, databases would be the mines. And SQL, your pickaxe and shovel."

### What is a relational database?

Think of a relational database as a **big file with multiple connected spreadsheets**. Each sheet is a **table**, and all of them are organized in rows and columns, and can relate to each other.

Example of tables in a sales system:

- Customers
- Products
- Sales
- Employees

A customer can have several purchases. A product can be sold many times. That is where the magic of **relationships between tables** comes in.

### Why learn SQL?

Because the vast majority of real-world data lives in databases… and you cannot always download it into Excel! SQL (*Structured Query Language*) is the universal language to:

- Query data
- Filter records
- Summarize and group
- Join tables
- Create real-time reports

Learning SQL is like learning to read and write in the native language of business data.

### Basic structure of a table

```text
Tabla: clientes
| id_cliente | nombre      | ciudad   | edad |
|------------|-------------|----------|------|
| 1          | Laura Gómez | Bogotá   | 28   |
| 2          | Pedro Ruiz  | Medellín | 45   |
| 3          | Ana Torres  | Cali     | 19   |
```

Each row is a record. Each column, an attribute. And the **primary key** (for example, `id_cliente`) uniquely identifies each row.

### Basic SQL queries

**1. Select all data**

```sql
SELECT * FROM clientes;
```

Shows all records and columns of the table.

**2. Filter with conditions**

```sql
SELECT * FROM clientes WHERE ciudad = 'Bogotá';
```

Returns only customers who live in Bogotá.

**3. Select specific columns**

```sql
SELECT nombre, edad FROM clientes;
```

Ideal for working with what you need (and no more!).

**4. Sort results**

```sql
SELECT * FROM clientes ORDER BY edad DESC;
```

Sorts from oldest to youngest by age.

**5. Count records**

```sql
SELECT COUNT(*) FROM clientes;
```

Perfect for knowing how many records are in a table.

### Aggregations and groupings

SQL is also useful for basic analysis: summing, averaging, counting, etc.

```sql
SELECT ciudad, AVG(edad) AS edad_promedio
FROM clientes
GROUP BY ciudad;
```

**Result:** the average age by city.

### Joins: combining tables like an expert

Here is where SQL shines: you can combine data from different related tables. Suppose you have these two tables:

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

To know how much each customer spent:

```sql
SELECT c.nombre, v.total
FROM clientes c
JOIN ventas v ON c.id_cliente = v.id_cliente;
```

### Basic practical case

Suppose you are given access to this database:

- `productos(id_producto, nombre, categoria, precio)`
- `ventas(id_venta, id_cliente, id_producto, cantidad, fecha)`
- `clientes(id_cliente, nombre, ciudad)`

Questions you could answer with SQL:

1. How many sales were made in total this month?
2. What was the best-selling product?
3. What is the total spending by city?
4. Which customers bought more than 5 times?

And all without leaving your SQL editor!

> **Practice:** open [`notebooks/04_sql_basico.ipynb`](../notebooks/04_sql_basico.ipynb). There the database [`datos/tienda.db`](../datos/tienda.db) is loaded (created from `clientes_sql.csv`, `productos_sql.csv`, and `ventas_sql.csv`) and these four questions are solved step by step.

### Tools to practice SQL

| Tool | Ideal for… |
|---|---|
| SQLite | Small projects, without installing anything |
| MySQL / PostgreSQL | Professional use, robust databases |
| BigQuery | Queries over big data in the cloud |
| Mode / DataCamp | Learning with real datasets, online |
| Jupyter + SQLite3 | Using SQL inside Python notebooks |

### Key chapter tips

- SQL is a declarative language: you say **what** you want, not **how** to do it.
- Learn `SELECT`, `WHERE`, `GROUP BY`, and `JOIN` first.
- Practice with real data! There are many public databases available.
- Try to build your own queries for your own questions.

### Questions for reflection

1. Where does the data you use most live? In Excel, SQL, the cloud?
2. Have you ever needed to combine tables or files manually?
3. What question would you like to answer if you could access your company's or institution's database?

Now that you know how to **access and query data like a professional**, you are ready to begin the most visual, creative, and powerful part of data analysis: **turning numbers into visual stories that everyone understands**.
