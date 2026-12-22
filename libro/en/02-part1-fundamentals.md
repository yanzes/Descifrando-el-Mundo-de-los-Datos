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
