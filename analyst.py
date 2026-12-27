"""ROLE 2 - DATA ANALYST: explain what happened, with SQL.

Question from the boss: "Which plan loses the most customers?"
Run engineer.py first: it creates shop.db.
"""
import sqlite3
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent

# TODO 2: write the SQL query. One row per plan, with three columns:
#   plan, customers (how many), left_percent (percentage who left, rounded to 1 decimal)
#   Sort by left_percent, highest first.
#   Hints: the column "left" is 1 or 0, so AVG gives the share who left. LEFT is also an SQL
#   keyword, so write the column as "left" with double quotes. You need GROUP BY and ORDER BY.
QUERY = """
"""


def report(db_path) -> pd.DataFrame:
    con = sqlite3.connect(db_path)
    try:
        return pd.read_sql_query(QUERY, con)
    finally:
        con.close()


if __name__ == "__main__":
    print(report(HERE / "shop.db").to_string(index=False))
    print("\nNow write ONE sentence for your boss: what did you find, and what should they do?")
