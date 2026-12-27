# Answers

Try each exercise before reading its correction. Your code can be different and still be right: if the tests pass, it works.

- [Exercise 1: data engineer](#exercise-1-data-engineer)
- [Exercise 2: data analyst](#exercise-2-data-analyst)
- [Exercise 3: data scientist](#exercise-3-data-scientist)

## Exercise 1: data engineer

In `engineer.py`:

```python
def clean(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.copy()
    df = df.drop_duplicates(subset=["customer_id"])
    df["plan"] = df["plan"].str.strip().str.lower()
    df = df.dropna(subset=["months_active"])
    return df
```

Expected result:

```
625 raw rows -> 574 clean rows, saved in shop.db
```

**Why it works**
- `drop_duplicates` keeps one row per customer. Otherwise, some customers are counted twice.
- `strip` removes the spaces and `lower` puts everything in lowercase, so `"BASIC"` and `" basic "` become the same plan.
- `dropna` removes the rows with no `months_active`. In a real job, ask first why the value is missing: removing rows is not always the right choice.

**Common mistakes**
- **Not storing the result.** `df.dropna(...)` alone changes nothing: pandas returns a new table. Write `df = df.dropna(...)`.
- **Forgetting `return df`.** The function then returns `None`, and you get `'NoneType' object has no attribute 'to_sql'`.

**Remember:** code can run without any error and still produce bad data. Compare the number of rows before and after.

## Exercise 2: data analyst

In `analyst.py`:

```sql
SELECT plan,
       COUNT(*) AS customers,
       ROUND(AVG("left") * 100, 1) AS left_percent
FROM customers
GROUP BY plan
ORDER BY left_percent DESC
```

Expected result:

```
    plan  customers  left_percent
   basic        287          52.3
standard        158          32.9
 premium        129          24.8
```

**Why it works**
- `GROUP BY plan` makes one group per plan, and `COUNT(*)` counts the customers in each.
- `left` is 1 or 0, so its average is the share of customers who left. Multiplied by 100, it is a percentage.

**Common mistakes**
- **Writing `ORDER BY` before `GROUP BY`.** The order is always `SELECT`, `FROM`, `WHERE`, `GROUP BY`, `ORDER BY`.
- **Using the wrong table name.** The clean table is called `customers`; `raw_customers.csv` is the messy file.
- **Forgetting `* 100`.** There is no error, but you see `0.5` instead of `52.3`.

**A good answer for the boss**

> More than half of our basic customers have left (52%), about twice the rate of premium (25%). Before changing the plan, I suggest we check whether those customers were new or had many support problems.

It gives a number, uses everyday words, and does not claim to know the reason: the table shows *which* plan loses customers, not *why*.

## Exercise 3: data scientist

In `scientist.py`, replace the `raise` line with:

```python
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
```

Expected result (the last digits can change with your scikit-learn version):

```
{'baseline': 0.59, 'model': 0.806}
```

**Why it works**
- `fit` learns from customers whose answer is known: `X_train` is their information, `y_train` says whether they left.
- `predict` gives an answer for customers the model has never seen.

**Is 80.6% good?** Always answering "this customer stays" is right 59% of the time. The model is right 80.6% of the time, so it really learned something. A score means little until you compare it with a simple guess.

**Common mistakes**
- **Training on the test data.** It is like seeing the exam answers before the exam: the score looks good but proves nothing.
- **Trusting accuracy alone.** If 95% of customers stayed, always answering "stays" would give 95% accuracy and find nobody who leaves. In that case, look at *recall*: of the customers who left, how many did the model find?

## What the three exercises show

The analyst and the scientist both used the engineer's table. If the duplicates had stayed in, the percentages and the model could both be wrong, with no error message to warn anyone.
