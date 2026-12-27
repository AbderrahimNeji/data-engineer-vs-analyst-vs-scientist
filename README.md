# Data engineer, data analyst or data scientist?

The names sound similar, but the jobs are different. This repository explains the difference with simple examples, then lets you **try all three jobs on the same data**.

I made it because I didn't clearly see the difference myself, and I think many people are in the same situation.

## The short answer

| | Data engineer | Data analyst | Data scientist |
|---|---|---|---|
| **Main question** | Can we trust and use the data? | What happened, and why? | What will probably happen next? |
| **Produces** | A pipeline and clean tables | A report and a recommendation | A tested model |
| **Common tools** | Python, SQL, Airflow, Spark | SQL, Excel, Power BI, Tableau | Python, statistics, scikit-learn |

```mermaid
flowchart TD
    A[Messy data] --> B[Data engineer] --> C[Clean table]
    C --> D[Data analyst] --> E[Report: what happened?]
    C --> F[Data scientist] --> G[Model: what will happen?]
```

## One example: a food delivery app

Customers complain that their orders arrive late. Here is what each person does (the numbers are invented).

**1. The data engineer makes the data usable.**
The information is in three places: the app, the drivers' GPS and the restaurants. Some orders appear twice and some times are missing. The engineer writes a program that collects and cleans this data every day. Result: one table that everybody can trust.

**2. The data analyst explains what happened.**
They use that table to compare the days. About 10% of orders are late on most days, but 34% on Fridays. They look further: on Fridays, orders double but the number of drivers stays the same. Result: "Add drivers on Fridays."

**3. The data scientist predicts what comes next.**
They train a model on past orders: distance, day, weather, late or not. For a new order of 6 km on a rainy Friday, it gives an 81% risk of being late. Result: the app can send a driver earlier.

## The same idea in other places

| | Data engineer | Data analyst | Data scientist |
|---|---|---|---|
| **Bank** | Collects every card payment | Reports fraud by country | Flags a suspicious payment |
| **Hospital** | Connects patient records | Measures waiting times | Predicts tomorrow's arrivals |
| **Music app** | Stores every play | Finds the songs people skip | Recommends the next song |

In real life the jobs overlap. All three use SQL, and in a small company one person often does two of them.

## Quick quiz: whose job is it?

1. The sales table has not been updated since Monday.
2. Which product sold best this year?
3. Which customers will probably cancel next month?

<details>
<summary>See the answers</summary>

1. **Data engineer:** the pipeline is broken.
2. **Data analyst:** it is a question about the past.
3. **Data scientist:** it is a prediction.

</details>

## Now try the three jobs (about 1h30)

A shop is losing customers. You play each role in turn, with one `TODO` to complete per file. You need basic Python; the hints are in the files.

### Install

You need Python 3.10 or newer.

```bash
git clone https://github.com/AbderrahimNeji/customer-churn-three-roles.git
cd customer-churn-three-roles
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Exercise 1: be the data engineer

**The question:** can we trust this data?

Open `raw_customers.csv`: customers appear twice, plan names are written in different ways, and some values are missing. Complete `TODO 1` in `engineer.py` to clean it.

```bash
python engineer.py
python -m pytest -q -k engineer
```

Start with this one: the other two scripts read the table it creates.

### Exercise 2: be the data analyst

**The question:** which plan loses the most customers?

Complete `TODO 2` in `analyst.py` with a SQL query. Then write one or two sentences for your boss: what did you find, and what should they check next?

```bash
python analyst.py
python -m pytest -q -k analyst
```

### Exercise 3: be the data scientist

**The question:** which customers will leave?

Complete `TODO 3` in `scientist.py` to train a model. It must do better than always giving the most common answer.

```bash
python scientist.py
python -m pytest -q -k scientist
```

All the tests fail at the start. That is normal: they pass when your code is right.

**Finished, or stuck?** The corrections are in [ANSWERS.md](ANSWERS.md). Try for at least 15 minutes before you look.

## Which job fits you?

- You like building systems that run reliably: **data engineer**
- You like finding answers and explaining them to people: **data analyst**
- You like maths, experiments and models: **data scientist**

Which of the three exercises did you enjoy most? That is a good first clue.

---

The customer data is made up. This exercise was prepared with the help of an AI assistant.
