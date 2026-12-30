"""Part 1 — Load and validate the dataset.

Keeping loading separate means the rest of the project never guesses
where data came from or what shape it has.
"""
import pandas as pd

REQUIRED_COLUMNS = [
    "CustomerID", "Gender", "SeniorCitizen", "Partner", "Dependents",
    "TenureMonths", "PhoneService", "InternetService", "Contract",
    "PaperlessBilling", "PaymentMethod", "MonthlyCharges",
    "TotalCharges", "Churn",
]


def load_customers(path="data/telco_sample_data.csv"):
    """Read the CSV and fail loudly if the expected columns are missing."""
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return df
