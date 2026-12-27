from pathlib import Path

import pandas as pd
import pytest

import analyst
import engineer
import scientist

RAW = pd.read_csv(Path(__file__).parent / "raw_customers.csv")


def reference():
    """Correct clean data, so each role can be tested without the others."""
    df = RAW.copy()
    df["plan"] = [p.strip().lower() for p in df["plan"]]
    return df[~df["customer_id"].duplicated() & df["months_active"].notna()]


def test_1_engineer_no_duplicates():
    assert engineer.clean(RAW)["customer_id"].is_unique


def test_1_engineer_three_clean_plans():
    assert set(engineer.clean(RAW)["plan"]) == {"basic", "standard", "premium"}


def test_1_engineer_no_missing_and_nothing_else_lost():
    df = engineer.clean(RAW)
    assert df["months_active"].notna().all()
    assert set(df["customer_id"]) == set(reference()["customer_id"])


def test_2_analyst_report(tmp_path):
    df = reference()
    engineer.load(df, tmp_path / "t.db")
    out = analyst.report(tmp_path / "t.db")
    assert list(out.columns) == ["plan", "customers", "left_percent"]
    assert out["left_percent"].is_monotonic_decreasing
    for row in out.itertuples():
        group = df[df["plan"] == row.plan]
        assert row.customers == len(group)
        assert row.left_percent == pytest.approx(group["left"].mean() * 100, abs=0.06)
    assert len(out) == 3


def test_3_scientist_beats_the_baseline():
    result = scientist.evaluate(reference())
    assert result["model"] > result["baseline"] + 0.05
