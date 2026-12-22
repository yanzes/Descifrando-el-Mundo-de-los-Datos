# Deciphering the World of Data

## A practical, visual guide to analyzing with common sense

*Revised and expanded edition*

---

**What this book is.** A guide to learning how to read, interpret, transform, and communicate data clearly. You do not need to be an engineer, mathematician, or scientist to start. You only need curiosity, a desire to learn, and a willingness to observe the world with new eyes.

**What this edition includes.**

- 18 chapters organized in 5 progressive parts.
- Examples with Python, Pandas, SQL, Seaborn, Plotly, and Jupyter Notebooks.
- Practical exercises with solutions in Appendix D.
- A guided capstone project in Appendix E.
- A repository with datasets, notebooks, and ready-to-run scripts.

---

## Contents

**Introduction**

1. Why analyze data?
2. What you will find in this book
3. How to use this book: suggested learning path
4. Before you start: install your tools

**Part I – Foundations of Analytical Thinking**

- Chapter 1: The Art of Data Science
- Chapter 2: Asking the Right Questions Is Half the Analysis
- Chapter 3: Sources, Types, and Context of Data

**Part II – Data Preparation and Cleaning**

- Chapter 4: The Messy Reality of Data
- Chapter 5: Transformation and Standardization
- Chapter 6: Basic Database Handling

**Part III – Visualization: Telling Stories with Data**

- Chapter 7: Fundamentals of Data Visualization
- Chapter 8: Visualization Tools
- Chapter 9: Dashboards and Interactive Reports

**Part IV – Exploratory and Predictive Analysis**

- Chapter 10: Applied Descriptive Statistics
- Chapter 11: Exploratory Data Analysis (EDA)
- Chapter 12: Introduction to Predictive Analysis

**Part V – Skills of the 21st-Century Analyst**

- Chapter 13: Structure and Development of Data Science Projects
- Chapter 14: Working with Jupyter Notebooks and Best Practices
- Chapter 15: Effective Communication and Data Storytelling
- Chapter 16: Automation and Productivity in Data Analysis
- Chapter 17: Ethics, Bias, and Responsibility in Data Science
- Chapter 18: The Analyst's Path – Closing, Tips, and Next Steps

**Appendices**

- Appendix A: Glossary of Terms
- Appendix B: Recommended Tools and Libraries
- Appendix C: Useful Links and Downloadable Resources
- Appendix D: Solutions to Selected Exercises
- Appendix E: Guided Capstone Project

---

# Introduction: Welcome to the World of Data

We live in the age of data. From the moment we open an app on our phone, browse an online store, or walk through a city with smart cameras, we are constantly generating and consuming data. This reality turned **data analysis** into a valuable skill and an essential competency of the 21st century.

But what does analyzing data really mean? Does it imply knowing how to program? Is it only about using sophisticated tools or making flashy charts? The answer is simpler and more powerful: **analyzing data is a way of thinking**, a way to understand the world with logic, evidence, and common sense.

This book was born with a clear purpose: **to bring data analysis closer to everyone**, regardless of prior background. You do not need to be an engineer, mathematician, or scientist to begin this path. You only need **curiosity**, **a desire to learn**, and the willingness to observe the world with new eyes.

Here you will find a **practical, visual, and accessible guide**, designed to accompany you step by step in becoming someone able to **read, interpret, transform, and communicate data clearly**. It is not a cold technical manual or a theoretical treatise: it is a tool for learning by doing, with real examples, guided exercises, and simple but deep explanations.

## Why analyze data?

Because data is like a superpower hidden in everyday things. Have you felt that something does not make sense? That decisions at your job seem based on hunches or vague assumptions? Data analysis is that filter that turns chaos into clarity.

Analyzing data **is not just making pretty charts or using complex formulas**. It is like holding a flashlight in the dark: it lets you see patterns where others see noise, find errors before they become disasters, and discover opportunities where nobody else is looking.

It is what scientists studying climate change use, and also entrepreneurs selling coffee on Instagram. Data is behind the GPS that guides you home, the algorithm that recommends your next favorite movie, and the report that decides whether a million-dollar project is approved. **It is everywhere!**

But there is something even better: **data does not discriminate**. It does not matter if you come from design, health, engineering, education, or art. If you know how to read, understand, and tell data clearly, you can make better decisions, solve real problems, and make a difference. It is like learning to speak a universal language that opens doors in any industry, team, or country. And the best part: **it is a language you learn by practicing, playing, making mistakes, and trying again**.

So… do you want to discover how a simple table can save a company from bankruptcy? Or how a few numbers can reveal the hidden story behind a social phenomenon? Then get ready, because data analysis is not only for math geniuses: it is for curious people like you, who want to understand the world with better questions and answers.

## What you will find in this book

- Foundations of analytical thinking and the data analysis lifecycle.
- Techniques for cleaning, transforming, and visualizing real data.
- Statistical principles applied without unnecessary mathematical complications.
- Introduction to exploratory analysis and predictive models.
- Practical tools such as **Python, Pandas, SQL, Seaborn, and Jupyter Notebooks**.
- Step-by-step exercises, useful tips, and common mistakes to avoid.
- Boxes with tips, best practices, and visual explanations.
- Additional resources: datasets, templates, useful links, and a capstone project.

## How to use this book

The e-book is organized into **progressive parts**. You can read it linearly or jump to the section that interests you most. Each chapter ends with reflective questions and, in many cases, exercises to apply what you learned. If you already have knowledge, you can consolidate it. If you are starting, you will advance with confidence.

We recommend following the **suggested path**, practicing with the included datasets, and consulting the repository with notebooks and resources.

### Suggested learning path

| Stage | Chapters | What you will achieve |
|---|---|---|
| 1. Think like an analyst | 1–3 | Ask good questions and understand data |
| 2. Prepare the data | 4–6 | Clean, transform, and query data |
| 3. Communicate with visualizations | 7–9 | Choose charts and build dashboards |
| 4. Analyze and predict | 10–12 | Summarize, explore, and model |
| 5. Work like a professional | 13–18 | Organize projects, document, communicate, automate, and act ethically |
| 6. Apply what you learned | Appendix E | Complete an end-to-end capstone project |

## Before you start: install your tools

The first chapters do not need code. From chapter 4 onward you will use Python. Install it before you get there.

**Option 1: Anaconda (recommended to start)**

1. Download Anaconda from <https://www.anaconda.com/download>.
2. Install it on Windows, macOS, or Linux.
3. Open **Anaconda Navigator** and select **Jupyter Notebook**.
4. A tab will open in your browser.

**Option 2: Python + pip**

1. Install Python 3.10 or higher from <https://www.python.org/downloads/>. On Windows, check **"Add Python to PATH"**.
2. Open a terminal and run:

```bash
pip install notebook pandas numpy matplotlib seaborn plotly scikit-learn openpyxl dash
```

3. Start Jupyter:

```bash
jupyter notebook
```

It will open at `http://localhost:8888`.

**Check that everything works.** Create a notebook and run:

```python
import pandas as pd
import seaborn as sns
import sklearn

print("pandas", pd.__version__)
print("seaborn", sns.__version__)
print("scikit-learn", sklearn.__version__)
```

If you see the versions without errors, you are ready.

> **Note:** versions change over time. The code in this book was tested with pandas 3.1, seaborn 0.13, plotly 7, and scikit-learn 1.10. If a function behaves differently, check the official documentation (links in Appendix C).

## The book repository

All datasets, notebooks, and scripts for this book are in the project folder and in the GitHub repository:

https://github.com/yanzes/Descifrando-el-Mundo-de-los-Datos

```text
Descifrando-el-Mundo-de-los-Datos/
├── libro/        → this book in Markdown and HTML (Spanish edition)
├── datos/        → CSV and Excel datasets and the SQLite database
├── notebooks/    → one notebook per practical chapter
├── dashboard/    → sample dashboard with Dash
└── scripts/      → data generation, verification, and automation
```

Each practical chapter states which file to open. To run a notebook:

1. Open a terminal at the project root.
2. Run `jupyter notebook`.
3. Enter the `notebooks/` folder and open the indicated file.
4. Run the cells in order with **Shift + Enter**.

If you want to regenerate the data from scratch:

```bash
python scripts/generar_datos.py
```

Welcome to this journey. **Deciphering the world of data is not only learning tools: it is learning to think better.**

---

# Part I – Foundations of Analytical Thinking

---

## Chapter 1: The Art of Data Science

> "Data science is not just math and programming: it is asking the right questions, understanding the context, and turning numbers into decisions that matter."

### What is data science?

Imagine you are a 21st-century detective. But instead of a magnifying glass and a trench coat, you have a keyboard, a database, and a notebook full of questions. That is, in essence, what a data scientist does.

Data science is the discipline that combines statistical skills, business knowledge, and programming to turn raw data into **useful and actionable information**. It is a mix of art and science, where you analyze what others ignore, see hidden patterns, and tell stories that impact decisions.

It is not only about sophisticated algorithms or predictive models. It is about having the curiosity and critical thinking to ask the right question, gather the right information, clean it, analyze it, visualize it, and communicate it.

### Data analysis lifecycle

Just as a plant needs several stages to grow, a successful data analysis follows a lifecycle. Skipping steps can lead to confusing results or, worse, wrong decisions.

1. **Ask the right question.** Everything starts with a doubt: why have sales dropped? Who are our best customers? Where are costs being generated? Without a good question, data has no direction.
2. **Data collection.** From surveys, internal databases, Excel sheets, APIs, or sensors. The raw material of analysis is diverse. Here the dirty and fascinating work begins.
3. **Data cleaning and preparation.** Most of the work is here (people often mention 70–80 %). Incomplete data, human errors, duplicates… chaos! With patience and tools like Pandas, everything gets organized.
4. **Exploratory analysis and modeling.** Charts, tables, relationships between variables. Here patterns are revealed and ideas are born. If needed, we apply predictive or segmentation models.
5. **Visualization and communication.** Understanding the data is not enough: you have to tell it well. With clear charts and good storytelling, you convince and explain.
6. **Decision-making.** Every analysis seeks to generate action: change a strategy, optimize a process, design a new product.

The cycle is not always linear. Many times you go back to the initial question or to cleaning when you discover something new.

### Roles in the world of analysis

The data world is diverse and several profiles complement each other:

| Role | What does it do? |
|---|---|
| Data Analyst | Interprets data, creates dashboards, and answers specific questions. |
| Data Scientist | Develops predictive models, works with big data and experimentation. |
| BI Analyst | Creates executive reports and extracts business insights with visual tools such as Power BI or Tableau. |

All of them share a common base: **analytical thinking, mastery of tools, and the ability to communicate**. You do not need to choose one right now: you can explore them all and adapt according to the project or company.

### Common tools in data analysis

A good analyst's toolkit includes:

- **Python:** ideal for automating, cleaning, modeling, and visualizing.
- **Pandas and NumPy:** the workhorses for manipulating data.
- **SQL:** the universal language for extracting information from databases.
- **Excel:** yes, it is still useful, especially for quick visualization or validation.
- **Seaborn and Plotly:** for beautiful and understandable charts.
- **Jupyter Notebooks:** to mix code, explanation, and visualization in one place.

You do not need to master them all immediately. This book will guide you through them little by little, with clear examples.

### Inspiration: The Art of Data Science

This chapter is inspired by the work *The Art of Data Science* by Roger D. Peng and Elizabeth Matsui, who propose viewing data analysis as a narrative, iterative, and deeply human process. They do not only talk about mathematical models, but about the journey of understanding a question, diving into the data, and telling the story behind it. And that is what you will do here. Step by step.

### Chapter tips

- Asking well is more important than modeling fast.
- Never underestimate the power of cleaning data.
- The best chart is not the most colorful one, but the one that is understood.
- Making mistakes is part of learning. Experiment without fear!

### Questions for reflection

1. What real problem would you like to solve using data?
2. Do you know a situation in your environment where decisions are made without evidence?
3. Which role in the data world catches your attention the most?

Ready to train your critical thinking? Let's go to **Chapter 2: Asking the Right Questions Is Half the Analysis**, where you will learn that every good answer begins with a powerful question.

---

## Chapter 2: Asking the Right Questions Is Half the Analysis

> "A bad analysis with a good question can still teach you something. But a great model with a bad question… will only lead you to useless conclusions."

### The importance of asking good questions

Before opening an Excel file or writing a single line of code, you need something much more powerful: **a clear, specific, and useful question**.

Analyzing data is not looking "to see what we find." It is like being an explorer: you need to know **where you are going**, what you are looking for, and what you will do when you find it. Data does not speak by itself. It needs questions that wake it up.

A good question guides the entire analysis:

- What data to collect?
- How to prepare it?
- What kind of visualization to use?
- What models to apply?
- To whom to communicate the results?

That is why **knowing how to ask is one of the most valuable skills of any analyst**.

### Types of questions in data analysis

Not all questions are the same. Depending on the goal, we can classify them as:

| Type of question | Example | Main objective |
|---|---|---|
| Exploratory | Which variables are related to satisfaction? | Discover patterns or behaviors |
| Descriptive | How many sales were generated by region this month? | Summarize and understand what happened |
| Diagnostic | Why did revenue drop last quarter? | Look for causes behind a phenomenon |
| Predictive | Which customers might stop buying next month? | Anticipate future events |
| Prescriptive | What promotions should we offer to retain customers? | Suggest decisions based on data |
| Causal | Did this campaign really increase sales? | Evaluate cause-and-effect relationships |

> **Fact:** many mistakes in data projects come from not knowing what type of question we are trying to answer.

### Common mistakes when asking questions

1. **Questions that are too broad or vague.**
   - Bad: "What is happening with customers?"
   - Good: "What was the monthly retention rate over the last six months and how does it vary by segment?"
2. **Asking without context.** Before asking, understand the business or reality behind the data. Analyzing ice cream sales in Bogotá is not the same as in Barranquilla.
3. **Asking questions that the data cannot answer.** If your data does not include ages, you cannot answer: "Which age group buys the most?" Solution: redefine the question or look for new sources.
4. **Seeking to confirm beliefs instead of discovering.** Beware of biases. Analyzing to "prove you were right" is the shortest path to self-deception.

### How to ask a good analytical question

This is a simple recipe:

1. **Define the context:** what are you trying to understand? Who is the analysis for?
2. **Be specific:** which variable or phenomenon interests you? In what period?
3. **Make sure it is measurable:** do you have enough data to answer it?
4. **Align it with a decision or action:** what will change if you have a good answer?

### Practical exercises (do them yourself!)

**Exercise 1.** Rewrite this question to make it more useful for an analysis: "How is the business doing?"

**Exercise 2.** Think of a predictive question you could ask in your job, studies, or business.

**Exercise 3.** Given this dataset:

- Purchase date
- Product sold
- Price
- City
- Sales channel (online / physical store)

What exploratory questions could you ask?

> Suggested solutions are in **Appendix D**. You can also practice with the notebook [`notebooks/01_preguntas_y_datos.ipynb`](../notebooks/01_preguntas_y_datos.ipynb) and the dataset [`datos/ventas.csv`](../datos/ventas.csv).

### Chapter tip

> "A good question can save weeks of pointless analysis."

You do not need to know complex statistical models to start thinking like an analyst. You only need **structured curiosity** and **questions with purpose**.

### Questions for reflection

1. Do you usually ask concrete or broad questions when you need data?
2. Have you ever made decisions without clear evidence?
3. Can you think of a question that changed how you saw a problem?

Ready to start understanding which data to use and where to get it? See you in **Chapter 3: Sources, Types, and Context of Data**.

---

## Chapter 3: Sources, Types, and Context of Data

> "Before analyzing data… you have to find it, understand it, and respect it."

### Different types of data: what are we working with?

Data does not come in a single format or speak the same language. Some is ordered like an Excel sheet; some is messy like a WhatsApp conversation. Knowing what kind of data you have in your hands is key to analyzing it successfully.

**By nature:**

| Type | Example | What makes it special? |
|---|---|---|
| Quantitative | Price, age, number of sales | They are numerically measurable |
| Qualitative | Product color, customer opinion | They represent categories or descriptions |

**By structure:**

| Type | Example | Main characteristic |
|---|---|---|
| Structured | Database with defined columns | Organized, easy to query with SQL |
| Semi-structured | JSON or XML files | Not a table, but with a recognizable shape |
| Unstructured | Images, audio, emails, comments | Disorganized, require special processing |

### Internal and external data sources

A good analytical question needs to be fed by **good sources**. Some are within reach; others must be sought out.

**Internal sources:** data that already exists inside your organization or project.

- Historical sales
- Customer surveys
- Attendance records
- Employee database
- Website traffic

*Advantage:* they are usually aligned with the business. *Risk:* they may contain errors or be incomplete.

**External sources:** data that comes from outside, whether public or third-party.

- Government open data (for example, <https://www.datos.gov.co>)
- Public APIs (weather, currencies, news)
- Social media
- Web scraping (extracting information from web pages)
- Purchased or market research data

*Advantage:* they let you compare, enrich, or validate. *Risk:* you must evaluate their quality, license, and reliability.

### Introduction to APIs, databases, and web scraping

There are three modern ways to get data without downloading files manually:

1. **APIs (Application Programming Interfaces).** They are like "windows" that other systems open to give you data in real time. A weather API can give you the current temperature of any city with a single request. They are used with Python and libraries such as `requests`.
2. **Databases.** Systems like MySQL, PostgreSQL, or SQL Server store large amounts of structured data. A supermarket database can have millions of records of products, sales, and customers. They are queried with SQL to extract exactly what you need.
3. **Web scraping.** When there is no API or database, we use code to "read" websites and extract content. For example, extracting product prices from an online store to compare them. It is done with Python and tools like BeautifulSoup or Selenium.

> **Watch out:** not all sites allow scraping. Check their policies and terms of use before doing it.

### The context behind the data: do not skip this part!

Having data is not the same as understanding it. Where does it come from? Who collected it? For what purpose? Are there biases? Is data missing? How was it measured?

For example: if you analyze salaries but do not know whether they are monthly, biweekly, or gross versus net, your analysis could be a disaster.

Knowing the context is more important than applying a complex model.

### Mini practical case

You have access to this data:

- Customer name
- Purchase date
- Product purchased
- Total amount
- Channel (online / physical store)
- Department of the country

Questions:

- What type of data is it?
- What source could it have?
- What context would you need to analyze it well?

> Suggested solution in **Appendix D**. To explore a real dataset of this type, open [`notebooks/01_preguntas_y_datos.ipynb`](../notebooks/01_preguntas_y_datos.ipynb) with [`datos/ventas.csv`](../datos/ventas.csv).

### Key chapter tips

- Not all data is the same. Learn to classify it.
- The best sources are sometimes already in your organization.
- Use APIs and scraping to keep your data fresh, always within what is allowed.
- Understanding the **why** and the **how** of data collection is as important as the data itself.

### Questions for reflection

1. What type of data do you handle in your day-to-day work?
2. Do you know its source and reliability?
3. What would you do differently if you understood the context of that data better?

Now that you know what types of data exist and where to find them, in the next chapter you will discover what to do with them when they come dirty, incomplete, or full of errors: get ready to enter the jungle of data cleaning!

---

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

---

# Part III – Visualization: Telling Stories with Data

---

## Chapter 7: Fundamentals of Data Visualization

> "A good chart does not just decorate: it reveals. It is the bridge between data and action."

### Why visualize data?

Humans are visual creatures. We can analyze a spreadsheet for hours and notice nothing… but when we see a bar chart, a timeline, or a heatmap, **suddenly the invisible becomes obvious**.

Visualizing data is not a "decorative stage" of analysis. It is a fundamental part of the process of thinking clearly. A well-designed chart can help you:

- Detect hidden patterns
- Communicate complex findings in seconds
- Compare elements easily
- Identify errors or inconsistencies
- Make decisions with more confidence and support

> "Well-visualized data is like a map: it does not tell you where to go, but it clearly shows you where you are."

### A visual story: the case of Florence Nightingale

In 1858, Florence Nightingale revolutionized public health not with boring statistics, but with a visualization. She used a special circular chart — the *coxcomb chart* — to show that most deaths of British soldiers were not from battle wounds, but from preventable diseases. That visualization impacted the British government and saved thousands of lives.

That is the power of visualization: **changing decisions with clarity and evidence**.

### Principles of effective design

Like any language, visualization has its **grammatical rules**. These are the most important principles:

**1. Clarity over aesthetics.** Although it is tempting to use flashy colors and styles, the goal is understanding, not visual applause.

- Bad example: 3D pie chart with 10 categories, all the same color, and tilted text.
- Good example: horizontal bar chart, contrasting colors, clear labels, sorted from largest to smallest.

**2. Each chart answers a question.** Do not use charts just to use them. Think: what do I want to show?

| Goal | Ideal chart type |
|---|---|
| Compare values | Bars, columns |
| Show evolution over time | Lines, areas |
| See distribution | Histograms, boxplots |
| Show relationships | Scatter plot, heatmaps |
| See proportions | Pie or donut charts (in moderation) |

A poorly chosen chart can hide a truth that the data wanted to tell.

**3. Reduce visual noise.** Use the minimum number of visual elements necessary. Less is more: remove unnecessary borders, shadows, decorative fills, hard-to-read fonts, and confusing legends.

> "Your chart is not a concert poster: it is a thinking tool."

**4. Make reading easy.**

- Use descriptive titles ("Sales by region in the last quarter" instead of "Sales").
- Label values directly when possible.
- Sort axes logically.
- Use an accessible color palette (for example, for people with color blindness).

### Chart types and their uses

**Bar chart.** Ideal for comparing quantities between categories. Example: comparing sales by channel (physical store vs. online).

```python
import seaborn as sns
import matplotlib.pyplot as plt

sns.barplot(x=["Tienda", "Online"], y=[50000, 85000])
plt.title("Ventas por canal")
plt.show()
```

*Advantages:* easy to understand, good for executive reports. *Avoid:* many categories (more than 10), using 3D, and similar colors.

**Line chart.** Shows how values change over time. Example: monthly revenue evolution during the year.

```python
sns.lineplot(x=["Ene", "Feb", "Mar", "Abr"], y=[10000, 12000, 11000, 13000])
plt.title("Evolución mensual de ingresos")
plt.show()
```

*Advantages:* perfect for time series, detects trends and seasonality. *Avoid:* zigzag lines from too many poorly grouped points.

**Boxplot.** Shows the distribution, outliers, and median of a set. Example: comparing income between cities.

```python
import pandas as pd

df = pd.read_csv("datos/clientes.csv").rename(columns={"total_compra": "ingresos"})
sns.boxplot(x="ciudad", y="ingresos", data=df)
plt.show()
```

*Advantages:* quickly detects extreme values and summarizes large volumes of data well. *Avoid:* using it if the audience is not familiar with it, without prior explanation.

**Heatmap.** Shows relationships or intensity between variables. Example: correlation matrix between numeric variables.

```python
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()
```

*Advantages:* very useful for exploratory analysis, intuitive when combined with labels and scales. *Avoid:* using too many colors or ungrouped data.

> **Note:** in pandas 2.x and 3.x, `df.corr()` fails if the DataFrame has text columns. Use `df.corr(numeric_only=True)`.

### Guided exercise: visualization in action

Suppose you have this sales dataset in [`datos/ventas_mensuales.csv`](../datos/ventas_mensuales.csv):

| Month | Channel | Sales |
|---|---|---|
| Jan | Store | 50,000 |
| Jan | Online | 65,000 |
| Feb | Store | 48,000 |
| Feb | Online | 70,000 |

Questions you could answer visually:

1. Which channel sold more each month? → Grouped bar chart.
2. How did total sales evolve? → Line chart.
3. Which month had the biggest difference between channels? → Stacked column chart.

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
<img src="assets/fig-boxplot-ventas-canal.png" alt="Boxplot of daily sales by channel, store and online" />
<figcaption><strong>Figure 7.1.</strong> Boxplot of daily sales by channel, made with <code>datos/ventas.csv</code>. The box shows the range where 50 % of sales are concentrated, the center line is the median, and each point is an outlier sale. Online sells more than Store, although both channels have occasional high sales (for example, the French press).</figcaption>
</figure>

> **Practice:** open [`notebooks/05_visualizacion.ipynb`](../notebooks/05_visualizacion.ipynb) to see these charts and other examples with [`datos/ventas.csv`](../datos/ventas.csv).

### Good practice recommendations

| Good habit | Why does it matter? |
|---|---|
| Use complete titles | Avoids ambiguity and gives context |
| Purposeful colors | Do not use colors for aesthetics, but for contrast or emphasis |
| Clear and nearby legends | If the chart needs instructions, it is not good |
| Compare only when it makes sense | Do not mix apples and oranges |
| Validate with others | A chart that is clear to you may be confusing to others |

### Questions for reflection

1. Have you ever seen a chart that seemed to say something, but later turned out to be confusing or misleading?
2. What type of chart do you use most often? Do you think it is the most appropriate for what you do?
3. How can you improve the next time you need to present data?

### Chapter close

Visualizing data is much more than "making charts." It is an **act of translation**: you turn numbers into images, and those images into decisions. Learning to visualize well is a way to think better, communicate with power, and generate impact.

In the next chapter you will learn to use the **specific tools** that let you create these charts in Python, without needing to be a design expert!

---

## Chapter 8: Visualization Tools

> "You do not need to be a graphic designer to create memorable charts. You only need the right tools and a good story to tell."

### Why learn to use visualization tools?

Imagine you have a brilliant analysis, you discovered a valuable pattern, you found something that can change decisions… and it all stays in a table.

- Without visualization, nobody will likely understand it.
- Without the right tool, it will take you longer than necessary.
- With the right tools, you can build charts, dashboards, and dynamic reports that speak for themselves.

Today companies do not only look for analysts who understand data, but **analysts who know how to communicate with clarity and conviction**. The tools you will see here are the most used by analysts, data scientists, and business intelligence professionals in the real world.

### Visualization in Python

Python is not only a powerful language for manipulating data. It also offers several libraries to create professional, interactive, and customizable visualizations.

#### 1. Matplotlib: "the respected grandfather of Python visualizations"

It is the base visualization library in Python. All the others are built on top of it or use it internally.

*Ideal for:* quick and basic visualizations, total control over each chart element, and high-quality export for reports.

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

*Advantages:* total customization, compatible with everything. *Disadvantages:* verbose (a lot of code for simple charts) and less aesthetic by default.

#### 2. Seaborn: "statistics and elegance in one package"

It is a library based on Matplotlib, but with a more visual, modern, and automated approach.

*Ideal for:* statistical visualizations, exploratory data analysis, and scatter plots, regression, boxplots, and heatmaps.

```python
import pandas as pd
import seaborn as sns

df = pd.read_csv("datos/ventas.csv")
sns.boxplot(x="ciudad", y="ventas", data=df)
```

*Advantages:* modern aesthetics by default, functions optimized for DataFrames, easy to use. *Disadvantages:* less detailed control than Matplotlib and less useful for highly customized charts.

#### 3. Plotly: "interactivity without complications"

It is a library for **interactive** charts for Python (also available in R and JavaScript).

*Ideal for:* interactive dashboards, dynamic charts for the web, and data exploration with non-technical users.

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

*Advantages:* web-ready charts, interactivity (zoom, tooltip, filters) without effort, and compatibility with Dash to create dashboards. *Disadvantages:* interactive charts are heavier in static documents and require a connection for some features.

### Quick comparison between libraries

| Criterion | Matplotlib | Seaborn | Plotly |
|---|---|---|---|
| Ease of use | Medium | High | High |
| Default aesthetics | Basic | Modern | Modern |
| Customization | High | Medium | Medium |
| Interactivity | None | None | Excellent |
| Ideal cases | Static reports | Exploration | Dashboards and apps |

### No-code tools (optional)

Although in this book we focus on Python, it is useful to know other tools used in business and corporate environments.

**Tableau.** "Visualizations with clicks, not code." It is a professional platform for interactive data visualization, widely used in Business Intelligence (BI) areas.

- *Ideal for:* companies that require dashboards, non-technical users, and updatable executive reports.
- *Advantages:* fast to build dashboards, live connection to databases, interactivity, and easy filtering.
- *Disadvantages:* paid license (the public version is free but limited) and less flexible than programming with code.

**Power BI (bonus).** Microsoft's tool for BI and visualization. Ideal if you already work in Excel, SQL Server, or Microsoft 365 environments. Widely used in companies of all sizes.

### How to choose the right tool?

The tool is not everything. What matters is **knowing what you need to communicate and to whom**. Here is a small guide:

| Situation | Recommended tool |
|---|---|
| You need a quick chart for exploration | Seaborn |
| You are preparing a report to print | Matplotlib |
| Your audience wants to explore the data | Plotly or Tableau |
| You will work in the cloud with dashboards | Plotly + Dash, Tableau, Power BI |
| You want to program with total freedom | Matplotlib |

### Practical chapter tips

- Do not marry a single tool: learn the essentials of several.
- You do not need to master them all: start with one and build up.
- The most important thing is the intention of the chart, not the technology.
- You can combine tools: for example, use pandas + seaborn for exploration and Plotly for presentation.

> **Practice:** open [`notebooks/05_visualizacion.ipynb`](../notebooks/05_visualizacion.ipynb) and compare the three libraries with the same data.

### Questions for reflection

1. Which tool seems most attractive to you for what you currently do?
2. Which one would you dare to experiment with for the first time?
3. Have you used charts without knowing whether they were really appropriate for your audience?

### Chapter close

You are no longer limited to cold tables or text reports. With the tools you now know, you can build powerful, accessible, and effective visual narratives. Visualizations are not just pretty drawings: **they are decisions that speak**.

In the next chapter you will learn how to take all this to the next level: **creating dashboards and interactive reports**, where users do not only read… they interact!

---

## Chapter 9: Dashboards and Interactive Reports

> "If data is the language of business, the dashboard is the translator that turns figures into decisions."

### Why are dashboards essential?

For years, traditional reports were lengthy documents full of numbers and plain text. They were made in Excel, Word, or even on paper. They were shared by email or in meetings… and many times nobody read them.

Today, in an environment where time is limited and decisions are urgent, we need **clear, visual, and easy-to-explore summaries**. That is why dashboards were born.

A well-built dashboard lets you:

- See the **current state** of a system, company, or process in seconds.
- Detect **anomalies or risks** immediately.
- Facilitate **analysis** by non-technical users.
- **Automate** the updating of key information.
- Make **informed decisions** without having to go to the raw file.

In practice, dashboards are **living windows into data**. If the data changes, the dashboard changes. And if it is well designed, it can reduce meetings, speed up responses, and improve productivity.

### What is a dashboard? And what is it not?

**It is:**

- A visual interface with key indicators and interpretable charts.
- A strategic summary with interactive filters and segmentation.
- A monitoring tool that can be checked daily or in real time.

**It is not:**

- A place to show all raw data.
- A file that is opened only when there is a problem.
- A random collection of charts with no connection to each other.

> "A good dashboard should not explain the data. It should show what is necessary for the data to explain itself."

### Types of dashboards according to their purpose

1. **Strategic dashboard.** Shows high-level KPIs. Audience: executives and general managers. Examples: revenue, growth, margin, expansion.
2. **Operational dashboard.** Shows day-to-day metrics. Audience: team leaders and supervisors. Examples: daily sales, production per shift, reported incidents.
3. **Analytical dashboard.** Allows exploring, comparing, and deepening into the data. Audience: analysts and data scientists. Examples: customer segmentation, cohort analysis, trend exploration.
4. **Tactical dashboard.** Supports short-term decisions and tracking of specific actions. Audience: product, marketing, and logistics teams. Examples: campaign performance, inventory turnover, customer service.

Many dashboards combine more than one approach, but it is important to know which type it belongs to in order to avoid unnecessary overload.

### Essential elements of an effective dashboard

| Element | Function |
|---|---|
| Highlighted KPIs | They should be at the top, with context and historical comparison |
| Well-chosen charts | Each one must answer a specific question |
| Interactive filters | They allow customizing the view by dates, regions, categories |
| Narrative context | Clear titles, descriptions, and legends |
| Alert system (optional) | Draw attention to sudden changes or unmet goals |
| Clean and consistent design | Clear color palette, legible typography, visual hierarchy |

**Practical tip:** use the **5-second rule**. Any user should understand 80 % of the dashboard just by looking at it for 5 seconds.

### Tools to create dashboards

#### Dash + Plotly (Python)

Dash is one of the most powerful Python libraries for building fully interactive web dashboards.

- You can integrate charts with Plotly.
- It supports *callbacks* (dynamic responses to user events).
- It allows deploying dashboards on the internet, intranets, or private servers.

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

> **Note:** in recent versions of Dash, `app.run_server()` is deprecated. Use `app.run()`. The complete example, with interactive filters, is in [`dashboard/app.py`](../dashboard/app.py).

<figure class="figura">
<img src="assets/fig-dashboard-ventas.png" alt="Screenshot of the running sales dashboard with filters, indicators, and three charts" />
<figcaption><strong>Figure 9.1.</strong> The sample dashboard (<code>dashboard/app.py</code>) running with <code>datos/ventas.csv</code>. At the top are the city and channel filters and the indicator cards (total sales, transactions, average ticket, and units sold). Below, sales by month and channel, by product, and by city.</figcaption>
</figure>

*Ideal for:* developers, technical analysts, and custom projects. *Requires:* Python knowledge and minimal web logic.

#### Tableau

Professional platform focused on building business dashboards. Widely used in Business Intelligence, marketing, finance, and operations.

- Connects easily with multiple data sources.
- Allows filters, parameters, calculations, and shareable dashboards.
- Has a free public version and professional versions.

*Ideal for:* non-technical users, management, and multidisciplinary teams. *Requires:* a Tableau license or Tableau Public account.

#### Power BI

Microsoft product that lets you create dashboards integrated with Excel, SQL Server, SharePoint, etc.

- Widely used in companies that already work with the Microsoft ecosystem.
- Allows automating updates and publishing dashboards to the cloud.

*Ideal for:* Excel users and corporate environments. *Requires:* intermediate knowledge of Power BI Desktop.

#### Google Looker Studio (formerly Google Data Studio)

Free Google tool for building dashboards connected to Google Sheets, BigQuery, Analytics, etc.

- Web-based.
- Integration with Gmail, Google Ads, and Search Console.

*Ideal for:* digital marketing, startups, and freelancers. *Requires:* a Google account.

### Real cases of impactful dashboards

**Case 1: Public health dashboard.** A local government implemented a dashboard with vaccination data, ICU beds, active cases, and COVID-19 deaths. *Impact:* it allowed citizens and decision-makers to monitor the pandemic in real time, by neighborhood and age range.

**Case 2: Digital product dashboard.** A technology startup created a dashboard for usage of its mobile app: daily active users, retention rate, and conversion funnels. *Impact:* the team detected where users abandoned the process and redesigned that part of the app.

**Case 3: Educational dashboard.** A public university created a dashboard to monitor attendance, performance, and dropout by faculty and semester. *Impact:* it made it possible to identify high-risk programs and prioritize interventions.

### Design and maintenance best practices

- Design for a specific audience, not for everyone.
- Test readability with real users.
- Use colors functionally, not decoratively.
- Avoid redundant or confusing charts.
- Document the metrics: what is "active customer"? How is it calculated?
- Update data frequently and automate if possible.
- Measure dashboard usage: if nobody uses it, something is not working.

### Checklist for your first dashboard

- Does it have a clear purpose?
- Is the data up to date?
- Does each visualization answer a question?
- Does it have useful interactive filters?
- Is it adapted to the final audience?
- Is it clear, accessible, understandable, and usable?

> **Practice:** run the sample dashboard from the project root with `python dashboard/app.py` and open it at <http://127.0.0.1:8050>.

### Questions for reflection

1. What decisions in your life or work would benefit from a real-time dashboard?
2. Could you build a simple one with the data you already have?
3. What is the most important metric you should monitor daily?

### Chapter close

Dashboards do not replace analysis, but **they make it visible, actionable, and shareable**. They are lighthouses in the sea of data: they help you see where you are going and how to adjust course.

> "A good dashboard is not measured by the number of charts, but by how many correct decisions it helped make."

In the next chapter you will learn to **interpret data with the rigor of statistics**, but without intimidating formulas. I will teach you to understand variation, distributions, and numerical summaries like a true analyst.

---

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

---

# Part V – Skills of the 21st-Century Analyst

---

## Chapter 13: Structure and Development of Data Science Projects

> "A data project without structure is like an expedition without a map. You can move forward, but you will get lost."

### What is a data science project?

A data science project is a **practical investigation aimed at solving a real problem or answering a specific question using data**. It involves multiple stages, disciplines, and tools, and combines the best of statistics, programming, business logic, and communication.

It is a mix of explorer, engineer, scientist, and storyteller. And all of that must work together.

### When to start a project?

Whenever three basic conditions are met:

- There is a **real problem** that needs an answer or improvement.
- There is access (or the possibility of access) to **relevant data**.
- **Decisions** are expected to be made based on the analysis results.

| Situation | Possible data project |
|---|---|
| Company with falling sales | Trend analysis, customer segmentation |
| School with high dropout | Dropout prediction based on academic history |
| NGO with many inactive donors | Reactivation model and behavior segmentation |
| Hospital with care delays | Analysis of waiting times and bottlenecks |

### Phases of a data science project

**1. Understanding the problem.** Before opening Jupyter or importing pandas, you need to understand:

- What is the specific problem to solve?
- Who needs the solution? Why is it important?
- What type of decisions will be made with the results?
- How is success defined?

Without this, any analysis risks being irrelevant or useless.

**2. Data collection and understanding.** Here you begin to explore the sources:

- What data currently exists?
- What systems does it come from? In what format is it?
- Does it have the minimum necessary quality?

This phase may involve talking with business experts, reviewing data dictionaries, and understanding where each variable comes from.

**3. Data cleaning and preparation.** 70–80 % of the real time of a project goes here. It involves handling null values, standardizing formats, correcting data entry errors, converting categorical variables into dummies, and normalizing or scaling numeric data. Tools: `pandas`, `numpy`, OpenRefine, SQL.

**4. Exploratory analysis (EDA).** A critical phase for formulating hypotheses, discovering patterns, and understanding the dynamics of the data. Here you will use visualizations, descriptive statistics, variable crosses, segmentations, and outlier detection.

**5. Modeling (if applicable).** If the problem is predictive, here one or more models are trained: regressions, trees, clustering, etc. Cross-validation, hyperparameter tuning, and metric comparison are used. But watch out! Not all projects require modeling. Sometimes exploratory or descriptive analysis is enough.

**6. Interpretation of results.** A fundamental part that many neglect. Here you must extract clear conclusions, compare with the initial hypotheses, evaluate the potential impact, and highlight limitations and risks. A good project does not end with a chart or an accuracy score: it ends with a well-founded recommendation.

**7. Presentation of the project.** This is when your project comes to life in front of others. You can deliver an interactive dashboard, an executive report (PDF or presentation), reproducible notebooks, or a GitHub repository. Adapt the level of detail to the audience: presenting to an executive is not the same as presenting to a technical team.

**8. Implementation and monitoring (if applicable).** If your project becomes a product (model, alert system, visualization app), you will need to automate the data flow, set up updates, measure real performance, and adjust over time. Data projects do not always end with delivery: sometimes they only begin there.

### Typical folder structure for a professional project

```text
mi_proyecto/
├── data/              # Original, intermediate, and final data
│   ├── raw/
│   └── processed/
├── notebooks/         # Exploratory and working notebooks
├── scripts/           # Python code: functions, cleaning, modeling
├── models/            # Saved models (pickle, joblib, etc.)
├── reports/           # Charts, PDF, presentations, dashboards
├── requirements.txt   # Required libraries
├── README.md          # Project description
└── .gitignore
```

Maintaining this structure lets you work in an orderly, professional, and reproducible way.

### Practical case: school dropout prediction project

**Problem:** high dropout rate at an educational institution.

**Phases:**

1. **Understanding:** which students drop out? In which semester?
2. **Collection:** grades, attendance, age, scholarships, climate surveys.
3. **EDA:** are there patterns by program, age, or grades?
4. **Modeling:** logistic regression to predict `abandona = 1`.
5. **Interpretation:** students with low attendance + low average + no support → higher risk.
6. **Delivery:** executive report with dashboard + notebook with the model.
7. **Impact:** the university creates a preventive program with early alerts.

### Best practices

- Document each step (column names, assumptions, decisions).
- Version your work: use Git or save intermediate versions.
- Communicate continuously with stakeholders.
- Define success metrics from the start.
- Be honest about the limits of the analysis.
- Automate only after validating your entire flow.

### Common mistakes

- Starting to model without understanding the business.
- Working with data without evaluating its quality.
- Doing everything in a single messy notebook.
- Ignoring the interpretability of results.
- Presenting too many charts without a guiding thread.
- Not evaluating the impact of the project in reality.

### Questions for reflection

1. Have you ever tried to develop a complete data project on your own?
2. Which part do you find most difficult: cleaning, modeling, or presenting?
3. Could you apply this structure to your own work, study, or business environment?

### Chapter close

Data alone changes nothing. It is the project — well structured, clear, honest, and useful — that transforms information into value.

> "Knowledge is not in the data. It is in what you do with it."

In the next chapter you will learn about one of the most powerful tools for telling stories with data in an interactive, reproducible, and professional way: **Jupyter Notebooks**.

---

## Chapter 14: Working with Jupyter Notebooks and Presenting Results

> "Having a good analysis is not enough: you have to explain it, demonstrate it, and share it. And for that, Jupyter is your best ally."

### What is a Jupyter Notebook?

A **Jupyter Notebook** is an interactive environment that lets you write and run code in blocks, combine it with explanatory text, visualizations, and mathematical formulas, all in the same document.

Imagine a worksheet where you can:

- Write Python code.
- See the result immediately.
- Add formatted text.
- Insert charts.
- Document your process step by step.

The file extension is `.ipynb`. It is compatible with Python, R, Julia, and other languages depending on the configuration.

### Why use notebooks?

Because not all analysis is only about code, and notebooks let you work in a:

| Advantage | Why does it matter? |
|---|---|
| Documented | You can explain what you do, how, and why |
| Visual | Charts and results appear next to the code |
| Reproducible | Another user can follow your logic step by step |
| Shareable | They can be exported to HTML, PDF, or uploaded to GitHub |
| Ideal for experimentation | You can test ideas quickly without breaking anything |

In professional data science, notebooks are like a scientist's **lab notebook**: there is the entire record of the process.

### How to install and open Jupyter

The full installation is in the **Introduction** of this book. In short:

- **Option 1:** install Anaconda and open Jupyter Notebook from Anaconda Navigator.
- **Option 2:** run `pip install notebook` and then `jupyter notebook` in a terminal.

A tab will open in the browser at `http://localhost:8888`.

### Structure of a notebook

A notebook is made up of **cells**, which can be of two types:

**Code cell.** This is where you write Python code (or another compatible language).

```python
import pandas as pd

df = pd.read_csv("datos/ventas.csv")
df.head()
```

When you run it (**Shift + Enter**), the result appears below.

**Text cell (Markdown).** It is used to document, write headings, insert images, or formulas.

```markdown
### Sales distribution analysis

Let's plot a histogram of the `ventas` variable.
```

You can include headings (`#`, `##`, `###`), lists, bold and italic (`**text**`, `*text*`), mathematical formulas with LaTeX, images, and links.

> A good practice is to **alternate code and explanation**.

### Inserting visualizations in notebooks

All the charts you generate with `matplotlib`, `seaborn`, `plotly`, etc., are inserted directly into the cell.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("datos/ventas.csv")
sns.histplot(df["ventas"])
plt.show()
```

Visualizations appear right below the code, which makes immediate interpretation easier.

### Basic example of a notebook flow

```text
# Title: Exploratory Sales Analysis

1. Problem description
2. Data loading
3. Basic cleaning
4. Univariate EDA
5. Comparison by channel
6. Conclusions
```

Each step is documented with text and run in separate cells. It is a **living report** that you can show to your colleagues, a boss, or even yourself in the future.

### Best practices for professional notebooks

- Start with an executive summary of the analysis.
- Use headings and subheadings in each section.
- Add clear comments in the code.
- Use readable variable names (`total_ventas`, not `tv`).
- Include a final block with conclusions or recommendations.
- Use Markdown cells to note hypotheses, assumptions, and findings.
- Save a clean version for presentation.

Avoid notebooks with 200 messy cells, unexplained variables, and results without context.

### Export and share

From the Jupyter menu you can export your notebook to PDF, HTML, Markdown, or presentation (with RISE), or upload the `.ipynb` file to GitHub. You can also use platforms such as:

- **nbviewer.org** to view notebooks without running them.
- **Google Colab** to share and work in the cloud.
- **Kaggle** to publish notebooks with included datasets.

### Presenting results effectively

Although the notebook is a powerful tool, you must also think about the audience. Not everyone is technical, so:

- Use clear language and avoid unnecessary jargon.
- Show only what is necessary: avoid 15 charts if 3 are enough.
- Highlight key findings with headings or bold text.
- If you present to an executive audience, consider exporting to PDF with a summary.
- If you present to a technical team, leave all the code and comments.

> **Professional tip:** a good notebook is not read, it is explored. Let whoever opens it understand what you did, why, and how.

### Bonus: turn your notebook into a presentation

With the **RISE** extension you can turn your notebook into a PowerPoint-style presentation.

```bash
pip install rise
```

Then, in Jupyter, a presentation button will appear that divides your notebook into slides. It is ideal for conferences, classes, or interactive presentations.

> **Practice:** open [`notebooks/09_proyecto_final.ipynb`](../notebooks/09_proyecto_final.ipynb) to see a complete, documented notebook with conclusions.

### Questions for reflection

1. Have you ever documented an analysis step by step so others could understand it?
2. Is your code understandable to another person… or only to you?
3. What part of your analysis process would you improve if you used notebooks more structurally?

### Chapter close

Jupyter Notebooks is not just a tool. It is a **thinking space**. There you can write, experiment, test, visualize, fail, learn, explain, and convince. If you know how to use notebooks, you can build bridges between data and decisions.

> "What you cannot explain, you have not understood. A notebook forces you to understand in order to explain."

In the next chapter we will see how to **communicate your analyses professionally**, create data storytelling, and learn to present findings to technical and non-technical teams.

---

## Chapter 15: Effective Communication and Data Storytelling

> "Data does not change the world. The decisions we make thanks to it do. But for that, you have to know how to tell it."

### Why does communicating well matter?

You may have done the best analysis in the world, but if nobody understands it, remembers it, or uses it to act, it will be useless. Effective communication in data science means:

- Making your findings clear and understandable.
- Persuading with evidence, not just opinion.
- Adapting the message to the audience.
- Turning analysis into real decisions.
- Transforming complexity into clarity.

The difference between a good analyst and a great analyst is in their ability to tell a convincing story with data.

### What is data storytelling?

**Data storytelling** does not mean making up tales. It means using narrative techniques to structure and present your findings in a logical, attractive, and memorable way. It involves:

- A beginning (context).
- A development (analysis).
- A climax (findings).
- An ending (recommendations or decisions).

> "A good chart informs you. A good story with data transforms you."

### Narrative structure for communicating analysis

**1. Context.**

- What problem do you want to solve?
- Why is it important?
- What motivated this analysis?

*Example:* "In the last three quarters, sales have fallen 18 % and nobody understands why. This analysis seeks to discover the factors behind that drop."

**2. Exploration.**

- What data was used?
- What variables were analyzed?
- What was found during exploration?

*Example:* "When analyzing sales data by channel, region, and product, we found notable differences according to customer type and purchase frequency."

**3. Key findings.**

- What patterns came to light?
- What was surprising or unexpected?
- Which variable seems most influential?

*Example:* "64 % of the revenue loss comes from the southern region, mainly among customers who bought through the app and stopped doing so after the system update."

**4. Recommendations.**

- What actions can be taken?
- What decisions are suggested?
- What is the potential impact?

*Example:* "It is recommended to restore the previous version of the app in the southern region and run a targeted reactivation campaign."

### Adapting the message to the audience

| Audience | Needs to know… |
|---|---|
| Executives | Clear conclusions, impact, suggested decisions |
| Technical teams | Model details, metrics, data quality |
| Customers or external | Practical results, benefits, simple examples |
| General public | Plain language, clean visualizations, metaphors |

**Tip:** have two versions of each presentation, one technical and one executive.

### Visualization as a narrative language

Do not put charts for decoration: use them to tell. Use visualizations that accompany and reinforce your story.

- **Bar chart:** to show comparisons between segments.
- **Line chart:** to show evolution over time.
- **Boxplot:** to show variability and outliers.
- **Heatmap:** to show correlations between variables.
- **Geographic map:** to show distribution by region.

Do not show 20 charts; show 4 that tell the whole story.

### Data storytelling techniques

- **Use narrative titles instead of generic ones.**
  - Bad: "Sales chart by month."
  - Good: "Sales dropped sharply in April due to the new pricing policy."
- **Order information by importance, not by format.** Start with the most valuable. Do not make the reader dig to find what matters.
- **Guide attention with color and shape.** Highlight what you want them to see. Use color to emphasize, not to fill.
- **Use meaningful comparisons.** Showing a figure alone does not always impact.
  - "Sales fell 10 %" → "That is equivalent to losing $4 million in 3 months compared to the same period last year."

### Practical case

**Situation:** the marketing team wants to know why the web conversion rate dropped last month.

**Effective communication:**

1. **Context:** "The conversion rate dropped from 3.1 % to 2.4 % in July, which represents a loss of about 200 sales."
2. **Exploration:** "We analyzed traffic sources, loading times, and site events."
3. **Finding:** "Sessions from mobile devices fell 25 % and the bounce rate increased significantly. An error was detected in the redirect from social media."
4. **Recommendation:** "Fix the mobile redirect error, launch an A/B test on the landing pages, and strengthen mobile campaigns."
5. **Visualization:** line with daily conversion, traffic chart by device, click heatmap, and table of estimated losses.

**Result:** the technical team fixed the error in 48 hours and conversion returned to 3.0 %.

### Tips to communicate with impact

- Start with the "what" and then explain the "how."
- Use simple language, but without losing rigor.
- Anticipate difficult questions and have clear answers.
- Review the logic: each chart must have a conclusion.
- Close with a clear and actionable sentence.

### Common mistakes

- Showing all results without hierarchy.
- Using technical jargon with non-technical people.
- Assuming the chart "speaks for itself."
- Not having a clear conclusion.
- Presenting findings without explaining their relevance.

### Questions for reflection

1. Have you ever had a good analysis that was poorly received due to bad communication?
2. Do you find it hard to adapt your language to different audiences?
3. What story are you telling with your data right now?

### Chapter close

Knowing how to communicate with data is as important as analyzing it well. It is what transforms a finding into an action, a table into a decision, a curve into a strategy.

> "A chart without a story is just a drawing. A story with data is a tool for change."

In the next chapter you will learn to **automate processes with Python and other tools**, so that you not only analyze well, but also become more efficient, productive, and scalable as a data professional.

---

## Chapter 16: Automation and Productivity in Data Analysis

> "The best analyst is not the one who does everything fastest… but the one who automates what repeats and focuses on what matters."

### Why automate in data science?

Automation is one of the pillars of modern productivity. In data analysis, automating means:

- Saving time on repetitive tasks.
- Reducing human errors.
- Ensuring consistency.
- Creating reproducible flows.
- Scaling projects to new contexts or teams.

What you do by hand 10 times today should be done only once tomorrow with a well-designed script.

### What tasks can be automated?

| Task | Common tools |
|---|---|
| File loading | Python (`pandas`, `os`, `glob`) |
| Cleaning and transformation | Python or SQL scripts |
| Dashboard updating | Tableau Prep, Power BI, Jupyter + Dash |
| Downloading data from APIs | Python (`requests`, `json`) |
| Sending automatic reports | Python (`smtplib`, `email`, PDF generation) |
| Notebook automation | `papermill`, `nbconvert`, `cron` |
| Database integration | SQLAlchemy, `pyodbc`, `psycopg2` |

### Automation with Python: practical examples

**Automate reading multiple Excel files.** Useful when you have many files with the same format (monthly, regional, etc.).

```python
import glob
import pandas as pd

archivos = glob.glob("datos/ventas_semanales/ventas_*.xlsx")
df_total = pd.concat([pd.read_excel(f) for f in archivos], ignore_index=True)
print(f"Se combinaron {len(archivos)} archivos con {len(df_total)} filas")
df_total.head()
```

**Automate sending reports by email.** Perfect for sending reports to multiple recipients without copying and pasting manually.

> **Security:** never write your password in the code. Use an app password for your email and store it in an environment variable. In Gmail, app passwords require two-step verification.

<!-- omitir-verificacion -->
```python
import os
import smtplib
from email.message import EmailMessage

remitente = os.environ["CORREO_REMITENTE"]       # e.g.: yourmail@gmail.com
clave_app = os.environ["CORREO_CLAVE_APP"]       # app password, not your account password

mensaje = EmailMessage()
mensaje["Subject"] = "Reporte semanal"
mensaje["From"] = remitente
mensaje["To"] = "jefe@empresa.com"
mensaje.set_content("Adjunto el reporte actualizado.")

with open("reportes/reporte_ventas.pdf", "rb") as archivo:
    mensaje.add_attachment(
        archivo.read(), maintype="application", subtype="pdf", filename="reporte_ventas.pdf"
    )

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
    servidor.login(remitente, clave_app)
    servidor.send_message(mensaje)
```

**Automate connecting to an external API.** Widely used for finance, weather, transport, and news data.

<!-- omitir-verificacion -->
```python
import requests

url = "https://api.open-meteo.com/v1/forecast"
parametros = {"latitude": 4.71, "longitude": -74.07, "current": "temperature_2m"}
respuesta = requests.get(url, params=parametros, timeout=10)
respuesta.raise_for_status()
datos = respuesta.json()
print(datos["current"])
```

**Automate running a complete notebook.** Useful to run analysis with new data every week or every day.

```bash
pip install papermill
papermill analisis.ipynb reporte_final.ipynb
```

### Automating processes on a schedule (cron jobs or scheduled tasks)

**On Windows:** use **Task Scheduler** to run `.py` scripts at a specific time.

**On Linux/macOS:** use `cron`. This example runs the script every Monday at 9:00:

```bash
0 9 * * 1 python /home/usuario/scripts/reporte.py
```

### Best practices when automating

- Use relative paths and a clear folder structure.
- Document your scripts with comments and a README.
- Handle exceptions (`try`/`except`) to avoid crashes.
- Save logs for each run.
- Test manually before automating.
- Use virtual environments (`venv`) to avoid library conflicts.

```python
try:
    df = pd.read_excel("datos/ventas_semanales/ventas_2024_01.xlsx")
    print("Archivo leído:", len(df), "filas")
except FileNotFoundError:
    print("No se encontró el archivo. Revisa la ruta o la carpeta de entrada.")
```

### Practical case: automating an entire analysis pipeline

**Scenario:**

- Every week a folder arrives with Excel files.
- They must be cleaned, combined, KPIs calculated, and a report sent.

**Solution:**

1. Loading and consolidation script with `glob`.
2. Automatic cleaning with functions in `pandas`.
3. Visualizations in `matplotlib`.
4. Export the report with `reportlab` or `weasyprint`.
5. Send by email with `smtplib`.
6. Schedule with `cron` or Task Scheduler every Monday.

**Estimated time without automation:** 2 hours. **Time with automation:** 5 minutes.

> **Practice:** the complete pipeline is in [`scripts/automatizacion/pipeline_reporte.py`](../scripts/automatizacion/pipeline_reporte.py). Run it with `python scripts/automatizacion/pipeline_reporte.py` and check the `reportes/` folder.

### Additional tools to automate

| Tool | What does it automate? |
|---|---|
| Airflow | Complex workflows, interdependent tasks |
| Luigi | Data pipelines in Python |
| Make / Zapier | No-code automation between apps |
| Power Automate | Workflows in Microsoft environments |
| dbt (Data Build Tool) | Reproducible data transformations and models |

### Common automation mistakes

- Automating poorly defined processes.
- Not validating manually before scheduling.
- Not keeping logs (without an error record it is hard to know what happened).
- Not handling exceptional cases (missing data, corrupted files).
- Automating without communicating: others do not know what is happening or when.

### Questions for reflection

1. What do you do repetitively in your analyses that you could automate?
2. How much time could you save if a daily 10-minute task did itself?
3. Could you teach your team to automate part of their work?

### Chapter close

Automating is not replacing the analyst's intelligence. It is **freeing it**. Every time you let a script do the repetitive work for you, you are gaining time to think, create, and analyze.

> "Data does not sleep. If your processes do not have to sleep either, automation is the way."

In the next chapter we will reflect on **ethics and responsibility** in working with data: biases, privacy, transparency, automated decisions, and the human role in an increasingly automated world.

---

## Chapter 17: Ethics, Bias, and Responsibility in Data Science

> "Data is not neutral. And we analysts are not just programmers: we are decision-makers who affect lives."

### Why talk about ethics in data?

Today algorithms and data analysis are everywhere: they decide what news you see, what products you are offered, whether your credit is approved, whether you can leave prison or not, and even whether a student receives school support. And yet…

- Who guarantees that decisions are fair?
- What happens if the model is trained with discriminatory data?
- How do we know that the data was collected with consent?
- What happens if an algorithm has racial or gender bias and nobody detects it?

Ethics in data science is the set of principles and values that help us act with justice, respect, and responsibility regarding the use of information.

### Real cases of unfair decisions by data models

**COMPAS (USA).** An algorithm used in US courts to predict the risk of criminal recidivism assigned higher risk to Black people than to white people, even with similar crimes. The algorithm was trained with historical data loaded with structural discrimination.

**Amazon and the hiring algorithm.** Amazon created an automated system to review resumes. Over time, they discovered that the algorithm discriminated against women, because it had learned that men historically dominated technology positions. The model learned from the bias and perpetuated it.

**US health algorithm.** A model to allocate medical resources to patients used health spending as an indicator of need. Result: African American patients, who historically receive less medical care, were rated as "lower risk." Poorly interpreted data can generate automated structural injustice.

### What types of bias exist in data science?

| Type of bias | Description | Example |
|---|---|---|
| Selection bias | Data collected in a non-representative way | Only active users are analyzed, ignoring those who churned |
| Measurement bias | Variables poorly measured or poorly defined | Estimated income instead of actual income |
| Confirmation bias | Looking for results that validate a prior hypothesis | Discarding data that contradicts intuition |
| Algorithmic bias | The model reproduces biases present in the data | Rejecting more loans to women because that is how the past was |
| Presentation bias | Findings are communicated in a manipulated or incomplete way | Showing only metrics that favor the result |

### Privacy and data consent

Personal data is not just variables. It is fragments of lives. That is why its use must be governed by ethical and legal principles:

- **Informed consent:** people must know what data is collected and for what purpose.
- **Minimization:** collect only what is necessary.
- **Anonymization:** remove or transform sensitive data.
- **Transparency:** clearly communicate how the data will be used.
- **Accessibility:** allow people to see, correct, or delete their data.

Ethics is not just avoiding lawsuits: it is acting with respect for those behind the data.

### How to build ethical projects from the start

Questions you should ask yourself:

1. Where does the data come from? Was permission obtained?
2. Which groups might be underrepresented?
3. What decisions will be made with this model? Could they harm someone?
4. How can I detect biases before deploying?
5. Is the model explainable or is it a "black box"?
6. Who benefits and who could be affected?

### Tools and approaches to mitigate bias

| Tool or technique | What does it do? |
|---|---|
| Demographic exploration | Checks balance by gender, age, race, etc. |
| Stratified cross-validation | Prevents classes from being unbalanced |
| Explainable models (XAI) | Let you see which variables affect decisions most |
| SHAP / LIME | Libraries to interpret complex models |
| Fairlearn / AIF360 (IBM) | Fairness measurement and algorithmic bias reduction |

### General ethical framework for analysts and data scientists

The 5 principles of the *Data Science Code of Ethics* (summary):

1. **Beneficence:** maximize benefits and minimize harm.
2. **Justice:** do not discriminate, treat data fairly.
3. **Autonomy:** respect people's decisions and privacy.
4. **Transparency:** communicate limitations, risks, and assumptions.
5. **Responsibility:** take responsibility for the consequences of the analysis.

### What can you do, as a data professional?

- **Be critical:** question the data, the model, and your own decisions.
- **Be curious:** investigate who is behind the numbers.
- **Be responsible:** do not publish incomplete or biased analyses.
- **Be human:** remember that behind each row there is a person, a story, a life.

### Questions for reflection

1. Have you ever analyzed data without thinking about the people behind it?
2. Could your models discriminate without you knowing?
3. Do you know where the data you use comes from? Do you have the right to use it?

### Chapter close

In a world where algorithms decide more and more things, ethics is not optional: it is essential. Data scientists and analysts do not only work with columns and rows, but with decisions, opportunities, and human lives.

> "Your analysis can improve someone's life… or harm it. The difference is in how responsible you are with your decisions."

With this chapter we close a fundamental stage: the professional commitment to work with data in an ethical, human, and fair way. In the next and final chapter we will offer a reflective and motivating closing to invite you to keep building your path in the world of data analysis.

---

## Chapter 18: The Analyst's Path – Closing, Tips, and Next Steps

> "Data analysis is not just a career, it is a continuous journey of learning, growth, and transformation. And the best part is that you never stop exploring."

### Final reflection: what you have learned

At this point, you have traveled a long road in your training as a data analyst. But in reality, this is only the beginning of your professional career in a field that evolves rapidly. Let's briefly review what you have learned:

- **Solid foundations:** from descriptive analysis and data cleaning to predictive modeling and interpretation of results.
- **Key tools:** Python, Jupyter Notebooks, SQL, visualization techniques, and dashboards.
- **Ethics and responsibility:** what it means to work with data fairly, transparently, and respectfully.
- **Effective communication:** how to tell stories with data that inform and inspire decisions.
- **Automation:** how to improve your productivity and efficiency with automated repetitive processes.

### The road ahead: next steps

As a data analyst, your learning never ends. In such a dynamic field with so many areas of specialization, there will always be new tools, approaches, and technologies to explore. What to do now?

1. **Go deeper into specific areas.** If you are passionate about an area (predictive analysis, artificial intelligence, data visualization), study specialized books, take advanced courses, and participate in real projects.
2. **Participate in practical projects.** The best way to learn is by applying what you know. Develop your own projects, such as an analysis dashboard or a prediction tool with an open dataset. Collaborate on open-source projects or data hackathons.
3. **Learn about new technologies and tools.** Some you could explore: Deep Learning (neural networks, TensorFlow, PyTorch), Big Data (Spark), BI tools (Tableau, Power BI), and NoSQL databases (MongoDB).
4. **Improve your communication skills.** Practice presentations, executive reports, and data storytelling.
5. **Develop business skills.** Learn about project management and business strategy. Understand how data can transform business decisions.
6. **Keep learning.** Read blogs, articles, and specialized books; listen to data science podcasts; participate in conferences and webinars.

### Tips for your professional development

1. **Learn by doing.** It is easy to fall into the trap of consuming too much theory. True understanding comes when you apply what you learned. Do not feel frustrated if things do not work out at first: it is all part of the process.
2. **Be curious.** Curiosity is the best tool for a data analyst. If you find a question you do not know how to answer, do not stop: explore, search, and dig deeper.
3. **Build your professional network.** Through LinkedIn, GitHub, or Kaggle, connect with other analysts and data scientists. Learning from the community and sharing projects is one of the most effective ways to grow.
4. **Develop a project portfolio.** A good portfolio is crucial when you are looking for work. Create projects that show your skills, upload your code and results to GitHub, and document your process well.
5. **Do not give up at obstacles.** Learning to analyze data and develop predictive models can be challenging. There will be moments of frustration, but those are the moments when you really learn. Perseverance is key.
6. **Stay up to date with ethics.** As you advance in your career, remember that working with data has ethical and social implications. Stay informed and adopt good practices from the start.

### Recommended tools and resources to keep learning

| Tool | Why is it useful? |
|---|---|
| Kaggle | Data competitions, open datasets, notebooks |
| DataCamp | Interactive data science courses |
| Coursera | Specializations in data science and AI |
| Medium / Towards Data Science | Articles and blogs about trends and practical cases |
| GitHub | Code repositories, examples, and projects from others |
| Khan Academy | Mathematics and statistics for data science |

In **Appendix C** you will find direct links and additional resources.

### Questions for reflection

1. What area of data science are you most passionate about, and how can you go deeper into it?
2. What real projects or problems would you like to solve using data?
3. Do you have a project portfolio that shows your skills? If not, why not start one now?
4. How can you keep improving your communication skills to share your results more effectively?

### Chapter close

Your journey in the world of data does not end here. It is only the beginning. As you gain more experience, you will learn new tools, face new challenges, and make decisions that will impact your career and society. Data science is an infinite field of opportunities, and the best of all is that you can always keep learning.

> "The magic of data is not in the numbers. It is in the questions we are able to ask ourselves, the stories we can tell, and the decisions we can change."

Thank you for joining me on this learning journey! I hope this book has given you the tools and knowledge needed to take your first steps and continue evolving as a data analyst.

---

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
