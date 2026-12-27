"""ROLE 3 - DATA SCIENTIST: predict what will happen next.

Question from the boss: "Which customers will leave?"
Run engineer.py first: it creates shop.db.
"""
import sqlite3
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

HERE = Path(__file__).parent
FEATURES = ["monthly_price", "months_active", "support_tickets"]


def evaluate(df: pd.DataFrame) -> dict:
    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES], df["left"], test_size=0.25, random_state=0, stratify=df["left"]
    )
    # The baseline always gives the most common answer. A useful model must beat it.
    baseline = max(y_test.mean(), 1 - y_test.mean())
    # TODO 3: create LogisticRegression(max_iter=1000), train it with .fit(...) on the TRAIN data,
    #   then predict on X_test. Never train on the test data: the score would be a lie.
    raise NotImplementedError("TODO 3: replace this line, and store the result in `predictions`")
    return {"baseline": round(float(baseline), 3), "model": round(accuracy_score(y_test, predictions), 3)}


if __name__ == "__main__":
    con = sqlite3.connect(HERE / "shop.db")
    df = pd.read_sql_query("SELECT * FROM customers", con)
    con.close()
    print(evaluate(df))
