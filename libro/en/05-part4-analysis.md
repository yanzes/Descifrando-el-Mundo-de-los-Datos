# Part IV – Exploratory and Predictive Analysis

---

## Chapter 10: Applied Descriptive Statistics

> "Statistics is not just numbers: it is the art of summarizing the world into patterns, without losing context."

### What is descriptive statistics?

**Descriptive statistics** is the set of techniques used to **summarize, organize, and describe** a dataset. It is the first step when we open a dataset, long before modeling or predicting.

It is used to:

- Understand the general characteristics of the data.
- Identify trends, averages, and variations.
- Detect extreme values.
- Compare variables with each other.
- Generate hypotheses for later analysis.

It is the magnifying glass that helps you read between the lines of a spreadsheet.

### Why is it important?

In any serious analysis, you cannot skip this step. A chart without statistical analysis may look good, but it can **hide anomalies, misleading averages, or critical dispersion**.

**Classic example:** two products have average sales of $100,000.

- Product A: sells exactly $100,000 every day.
- Product B: one day sells $400,000 and the other three days sells nothing.

Without descriptive statistics, we would think they are the same. But dispersion, deviation, and range tell us another story.

### Measures of central tendency

Measures of central tendency summarize the **"typical"** or representative value of a variable.

**Mean (average).** The sum of all values divided by the number of elements.

```python
import pandas as pd

df = pd.read_csv("datos/ventas.csv")
df["ventas"].mean()
```

Example: weekly sales `[100, 100, 100, 100]` → mean 100. Sales `[0, 0, 0, 400]` → mean 100 as well… but is it representative?

*Advantage:* easy to calculate. *Disadvantage:* very sensitive to extreme values.

**Median.** The central value when the data is sorted. Much more **robust** against outliers.

```python
df["ventas"].median()
```

Example: sales `[0, 0, 0, 400]` → median 0. Sales `[100, 200, 300]` → median 200.

*Advantage:* good for skewed distributions. *Common use:* income, property prices, user age.

**Mode.** The value that appears most often in a set.

```python
df["producto"].mode()
```

Example: products `["A", "A", "B", "C", "A"]` → mode "A". *Useful for:* categorical data or identifying star products.

### Measures of dispersion

Measures of dispersion indicate **how much the data varies** with respect to the mean or among themselves. They tell us whether the data is "consistent" or "unstable."

**Range.** Difference between the maximum and minimum value.

```python
df["ventas"].max() - df["ventas"].min()
```

*Caution:* it is based on only two values and is sensitive to outliers.

**Variance.** Average of the squared differences with respect to the mean. It is not very intuitive, but it is needed for later calculations.

```python
df["ventas"].var()
```

**Standard deviation.** Square root of the variance. It represents variation in the original unit.

```python
df["ventas"].std()
```

- Deviation = 0 → all values are equal.
- High deviation → values fluctuate a lot.

If the mean is 100 customers and the standard deviation is 30, visits usually move around 70 to 130 (approximately one standard deviation below and above the mean). It is a useful reference, not an exact rule for all data.

### Distributions: how data behaves

A **distribution** is the way the values of a variable are spread out. They can be:

- **Symmetric:** distribution similar on both sides of the mean. Example: height of adult people.
- **Right-skewed (positive):** many small values and a few very large ones. Example: income, online sales, advertising clicks.
- **Left-skewed (negative):** many high values and a few very low ones. Example: retirement age, number of children in some countries.

Using histograms and boxplots helps detect this visually.

### Correlation: are your variables related?

**Correlation** is a statistical measure that indicates **the strength and direction of the relationship** between two numeric variables.

```python
df[["precio_unitario", "ventas"]].corr()
```

| Correlation value | Interpretation |
|---|---|
| 0.9 to 1.0 | Very strong positive correlation |
| 0.5 to 0.9 | Moderate to strong positive correlation |
| 0.3 to 0.5 | Weak positive correlation |
| -0.3 to 0.3 | No correlation or very weak correlation |
| -0.5 to -0.3 | Weak negative correlation |
| -0.9 to -0.5 | Moderate to strong negative correlation |
| -1.0 to -0.9 | Very strong negative correlation |
| 1.0 / -1.0 | Perfect positive / negative correlation |

Example:

- More advertising → more sales → positive correlation.
- More price → fewer sales → negative correlation.

> **Watch out:** correlation does not imply causation. Just because two variables move together does not mean one causes the other.

### Recommended statistical visualizations

| Goal | Visualization |
|---|---|
| See distribution of a variable | Histogram, boxplot |
| Compare average by category | Bar chart with error bars |
| Relationship between two variables | Scatter plot |
| See correlations | Heatmap |

### Practical case

Suppose you have a customer dataset with these columns: `edad`, `gasto_promedio_mensual`, `ciudad`, `nivel_educativo`. In the repository we use [`datos/clientes.csv`](../datos/clientes.csv), with `total_compra` and `frecuencia_mensual`.

Questions you can answer with descriptive statistics:

1. What is the average age of customers?
2. Are there many age differences between cities?
3. Which city has more consistent spending customers?
4. Are there correlations between age and average spending?

All of that can be solved with `.mean()`, `.std()`, `.groupby()`, `.corr()`, and a couple of well-chosen charts.

```python
clientes = pd.read_csv("datos/clientes.csv")
clientes.describe()
```

```python
clientes.groupby("ciudad")["total_compra"].agg(["mean", "median", "std"])
```

### Best practices and common mistakes

**Best practices:**

- Always analyze the median alongside the mean.
- Use histograms before assuming "normality."
- Compare between groups with `groupby()` + statistics.
- Use `.describe()` in pandas as a quick summary.

**Common mistakes:**

- Blindly trusting the mean without understanding the extremes.
- Assuming correlation is causation.
- Not validating with visualization what the numbers say.

> **Practice:** open [`notebooks/06_estadistica_descriptiva.ipynb`](../notebooks/06_estadistica_descriptiva.ipynb).

### Questions for reflection

1. Have you ever made a decision using only an average without seeing the dispersion?
2. What variable in your life could you analyze with mean, median, and standard deviation?
3. Have you seen false relationships just because two variables "seemed" to go together?

### Chapter close

Descriptive statistics is the foundation of any serious analysis. Before modeling, predicting, or presenting, you need to understand what your dataset is saying.

> "Knowing statistics is not knowing formulas; it is knowing when something makes no sense."

In the next chapter you will learn how to explore patterns, detect anomalies, make advanced visualizations, and start generating real hypotheses with real data.

---

## Chapter 11: Exploratory Data Analysis (EDA)

> "Before modeling, predicting, or automating… explore. Because data does not only answer: it also surprises."

### What is Exploratory Data Analysis?

**Exploratory Data Analysis** (EDA) is the process of examining, visualizing, and understanding a dataset before making any inference, prediction, or model. Its purpose is to:

- Know the structure of the dataset.
- Discover patterns, trends, or correlations.
- Detect errors, outliers, or missing data.
- Formulate questions and generate hypotheses.
- Prepare the ground for deep or predictive analysis.

EDA is like being a data archaeologist: you dig with curiosity, looking for clues that tell you a story.

### Why is it so important?

Because **data never comes "ready" to analyze**. Even if you clean and transform it, it remains a box of surprises. EDA helps you:

- Avoid interpretation errors.
- Identify biases and quality problems.
- Build intuition about the variables.
- Choose the right model in later stages.
- Make data "speak to you" before imposing an objective on it.

### Tools to do EDA

In Python, EDA can be done with several libraries:

| Tool | What is it for? |
|---|---|
| pandas | Statistical description, filtering, groupings |
| seaborn | Statistical visualizations |
| matplotlib | Base visualization |
| plotly | Interactive charts |
| ydata-profiling | Automatic EDA reports (it used to be called `pandas_profiling`) |
| sweetviz | Comparative dataset exploration |

> **Note:** `ydata-profiling` and `sweetviz` are optional. Install them only if you want automatic reports: `pip install ydata-profiling sweetviz`.

### Step-by-step EDA

**1. Know your dataset**

```python
import pandas as pd

df = pd.read_csv("datos/clientes.csv")
print(df.shape)        # Size: rows and columns
print(df.dtypes)       # Data types
print(df.columns.tolist())  # Column names
df.head()              # First rows
```

```python
df.tail()              # Last rows
```

Ask yourself:

- How many rows and columns are there?
- What type of variables do I have (numeric, categorical, dates)?
- Are there columns that seem irrelevant or duplicated?

**2. Basic statistics and missing values**

```python
df.describe(include="all")
```

```python
df.isnull().sum()
```

```python
df.duplicated().sum()
```

Keys to observe:

- Does any column have null values exceeding 10 %?
- Are the minimum or maximum values reasonable?
- Are there duplicate records?

**3. Univariate distributions.** One variable at a time: how does it behave?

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

This helps you see skewness, data concentration, outliers or extreme values, and whether the variable is "well distributed."

**4. Bivariate crosses (one variable against another).** How does one variable relate to another?

```python
sns.scatterplot(x="edad", y="total_compra", data=df)
plt.show()
```

```python
sns.boxplot(x="ciudad", y="total_compra", data=df)
plt.show()
```

Key questions:

- As age increases, is there more or less spending?
- Which city has more variation in sales?

**5. Multivariate relationships.** When you have more than two variables in play, you need more visual ways to explore them.

```python
sns.pairplot(df[["edad", "total_compra", "frecuencia_mensual"]])
plt.show()
```

This lets you see all possible combinations of variables and look for correlations, clusters, or oddities.

**6. Correlations**

```python
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.show()
```

A correlation matrix is like a map of relationships: it shows you which variables move together. Caution: correlation is not causation.

<figure class="figura">
<img src="assets/fig-heatmap-correlacion.png" alt="Heatmap of correlations between numeric variables of datos/clientes.csv" />
<figcaption><strong>Figure 11.1.</strong> Correlation heatmap (<code>df.corr(numeric_only=True)</code>) of <code>datos/clientes.csv</code>. Red indicates positive correlation and blue indicates negative correlation. The diagonal is 1.00 because each variable is correlated with itself; outside it, values are low and there are no strong relationships between the numeric variables.</figcaption>
</figure>

**7. Segmentation with `groupby()`.** You can compare averages, totals, or counts between groups:

```python
df.groupby("ciudad")["total_compra"].mean()
```

```python
df.groupby("canal")["total_compra"].std()
```

This is vital for analyzing differences by category, region, product, etc.

### Practical case: EDA with a sales dataset

Columns of [`datos/ventas.csv`](../datos/ventas.csv): `id_venta`, `fecha`, `producto`, `categoria`, `ciudad`, `canal`, `cantidad`, `precio_unitario`, `ventas`.

Exploratory questions you can ask:

1. What is the distribution of sales?
2. Are there differences in sales between store and online?
3. Which product generates the most revenue?
4. Which city has the highest number of sales?
5. Are there sales that are far from the average?

Visually you can use `histplot` for sales, `boxplot` for sales by channel, `barplot` for products, and `heatmap` for correlations.

```python
ventas = pd.read_csv("datos/ventas.csv")
ventas.groupby("producto")["ventas"].sum().sort_values(ascending=False)
```

```python
sns.boxplot(x="canal", y="ventas", data=ventas)
plt.title("Ventas por canal")
plt.show()
```

### Tips for effective EDA

- Explore with curiosity, but do not overload yourself with charts.
- Use visualization and statistics together.
- Document findings: patterns, anomalies, suspicions.
- Do not just look to confirm ideas: let the data surprise you.
- Use temporary dashboards if you need to share results.

### Common EDA mistakes

- Making many charts without interpreting anything.
- Ignoring outliers without understanding why they exist.
- Forgetting to segment: what applies to everyone sometimes applies to no one.
- Relying only on averages without looking at dispersion.

> **Practice:** open [`notebooks/07_eda.ipynb`](../notebooks/07_eda.ipynb) and complete the guided EDA with `clientes.csv` and `ventas.csv`.

### Questions for reflection

1. What unexpected discoveries have you made when exploring a dataset for the first time?
2. Have you validated your intuitions with an EDA, or do you only go by "instinct"?
3. Which real-world variable would you like to explore with this approach?

### Chapter close

EDA is not just a phase of analysis: it is an **exploratory mindset** that you should always apply. It is your opportunity to see what others do not see, to formulate hypotheses, and to discover the true potential of data before applying models or making decisions.

> "Analysis does not begin when you model, but when you ask yourself questions. And EDA is where those questions become visible."

In the next chapter you will take the step into the fascinating world of **predictive models**. You will learn how historical data can help you anticipate the future, detect risks, segment users, and much more.

---

## Chapter 12: Introduction to Predictive Analysis

> "Descriptive analysis tells you what happened. Predictive analysis shows you what could happen. The difference between looking in the rearview mirror… and looking ahead."

### What is predictive analysis?

**Predictive analysis** is a branch of data science and statistics that uses **historical data, patterns, and mathematical models** to foresee future events or estimate unknown values.

It is not about guessing or using a crystal ball: it is about using logic, mathematics, and prior data to anticipate future behaviors or outcomes.

### Why is it useful?

Because time is a valuable resource, and anticipating events makes the difference between reacting or leading.

- **In business:** forecast demand to avoid producing too much or too little.
- **In health:** anticipate disease risks based on clinical factors.
- **In education:** detect students at risk of dropping out.
- **In logistics:** optimize routes based on historical delivery patterns.
- **In marketing:** identify customers most likely to buy or churn.

Data from the past does not guarantee the future… but it can offer a very useful window to prepare ourselves.

### When to apply predictive analysis?

Ask yourself:

- Do I have historical data?
- Is there an outcome I want to estimate?
- Does that outcome depend (or can it depend) on other variables?
- Can that outcome be measured (is it quantifiable or classifiable)?

If you answer yes, you can probably apply predictive techniques.

| Problem | Type of prediction |
|---|---|
| How many units will be sold next month? | Regression (continuous value) |
| Will this customer leave the service? | Binary classification (Yes / No) |
| Which product category will a user buy? | Multiclass classification |
| What will the future price of this asset be? | Time series (temporal regression) |

### Most common predictive models

**1. Linear regression.** Estimates a continuous variable based on other numeric variables. Example: predicting the price of a home based on its size, location, and age.

General formula: `Y = a + bX + ε`

- `Y` = target variable (price)
- `X` = predictor variable (size)
- `a` = intercept
- `b` = coefficient or slope
- `ε` = error

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
# model.fit(X_train, y_train)
# pred = model.predict(X_test)
```

**2. Logistic regression.** Used when the outcome is binary (yes/no, 0/1, win/lose). Example: will a student pass the final exam or not?

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
# model.fit(X_train, y_train)
```

The output is the probability that the event occurs (for example, `P(Pass) = 0.83`).

**3. Decision trees and Random Forest.** Algorithms that divide the data into logical branches, like a "decision diagram," and allow both regression and classification. Example: predicting whether a customer will renew their subscription considering age, contact channel, last purchase, etc.

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier()
# model.fit(X_train, y_train)
```

*Advantages:* they do not require normalization and capture non-linear relationships. *Disadvantages:* they can overfit if not controlled; an individual tree is easy to interpret, but a complete forest is harder to explain.

**4. K-Nearest Neighbors (KNN).** Classifies an observation based on the closest "neighbors" in the training set. Example: predicting a user's favorite music genre based on their listening habits.

**5. Neural networks / Deep Learning.** Powerful models that simulate how the brain works. Very useful for large volumes of data, image, voice, and text processing. Example: classification of medical images or prediction of complex time series. In this book we only mention them; they are the next step after mastering basic models.

### Predictive analysis workflow

1. **Define the problem.** What do you want to predict? How is that outcome measured?
2. **Collect and prepare the data.** Clean dataset with relevant variables. Split into independent variables (`X`) and dependent variable (`y`).
3. **Split into training and test.**

<!-- omitir-verificacion -->
```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

4. **Select the right model.**
5. **Train the model.**

<!-- omitir-verificacion -->
```python
modelo.fit(X_train, y_train)
```

6. **Evaluate the model.** For regression: MAE, RMSE, R². For classification: accuracy, precision, recall, F1 score, confusion matrix.
7. **Interpret results and adjust.**
8. **Apply the model to new data.**

### Metrics to evaluate models

**For regression:**

- **MAE (mean absolute error):** average of errors in absolute value.
- **RMSE (root mean squared error):** penalizes large errors.
- **R² (coefficient of determination):** proportion of variability explained by the model.

**For classification:**

- **Accuracy:** total percentage of correct predictions.
- **Precision:** of all predicted positives, how many were true?
- **Recall (sensitivity):** of all true positives, how many did we detect?
- **F1 Score:** harmonic mean between precision and recall.

```python
from sklearn.metrics import confusion_matrix

# confusion_matrix(y_test, pred)
```

The confusion matrix shows true positives, false positives, false negatives, and true negatives.

### Practical case

Suppose you have a dataset with `edad`, `frecuencia_compra`, `meses_activo`, `reclamos`, `canal`, and `cliente_activo` (1 = yes, 0 = no). In the repository we use [`datos/clientes_abandono.csv`](../datos/clientes_abandono.csv), where the column is called `abandono` (1 = churned, 0 = still active).

Goal: predict whether a customer will leave the service.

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

> **Practice:** open [`notebooks/08_analisis_predictivo.ipynb`](../notebooks/08_analisis_predictivo.ipynb). There you will compare both models and see how to interpret the metrics.

### Ethical and technical care

- **Avoid overfitting:** do not memorize the training data.
- **Cross-validation:** evaluate on multiple partitions.
- **Bias in data:** if historical data has biases, the model will repeat them.
- **Explainability:** do not use "black box" models without understanding their logic.

> The responsibility of a model is not only to be accurate. It is also to be fair, useful, and understandable.

### Questions for reflection

1. In what part of your life or work would you like to anticipate an outcome?
2. What decisions would you change if you could predict with 80 % certainty what will happen?
3. How would you guarantee that a model is useful and not just "accurate on paper"?

### Chapter close

Predictive analysis is a **powerful but delicate** tool. It is not about being right all the time, but about improving our ability to make decisions based on real data and statistical logic.

> "A good model does not tell you the future with certainty, but it prepares you better to make smart decisions today."

In the next chapter you will learn how to build and organize **data science projects from start to finish**, with structure, order, and professional best practices.
