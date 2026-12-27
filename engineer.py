"""ROLE 1 - DATA ENGINEER: turn a messy file into a clean table others can trust."""
import sqlite3
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.copy()
    # TODO 1: fix the three problems in the raw file, then return df.
    #   a) the same customer appears twice     -> df.drop_duplicates(subset=...)
    #   b) "BASIC", " basic ", "Basic"         -> df["plan"].str.strip().str.lower()
    #   c) some rows have no months_active     -> df.dropna(subset=[...])
    raise NotImplementedError("TODO 1: replace this line with your code")


def load(df: pd.DataFrame, db_path) -> None:
    con = sqlite3.connect(db_path)
    df.to_sql("customers", con, if_exists="replace", index=False)
    con.close()


if __name__ == "__main__":
    raw = pd.read_csv(HERE / "raw_customers.csv")
    df = clean(raw)
    load(df, HERE / "shop.db")
    print(f"{len(raw)} raw rows -> {len(df)} clean rows, saved in shop.db")
