"""Tests lock the headline numbers so future edits cannot silently break them."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.load_data import load_customers
from src.clean_data import prepare
from src.analysis import headline, churn_by, lost_revenue_share

df = prepare(load_customers(os.path.join(os.path.dirname(__file__), "..", "data", "telco_sample_data.csv")))


def test_headline():
    h = headline(df)
    assert h["customers"] == 200
    assert h["churned"] == 74
    assert h["churn_rate_pct"] == 37.0


def test_contract_signal():
    t = churn_by(df, "Contract")
    assert t.loc["Month-to-month", "churn_rate_%"] == 53.4
    assert t.loc["Two year", "churn_rate_%"] == 8.6


def test_lost_revenue():
    assert lost_revenue_share(df)["Month-to-month"] == 84.3
