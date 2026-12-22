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
