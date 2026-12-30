"""Part 2 — Clean and prepare the data for analysis."""
import pandas as pd


def prepare(df):
    """Return a copy with analysis-friendly columns added.

    - churned: True/False version of the Yes/No churn label.
    - TenureGroup: tenure bucket, because churn risk changes with age
      of the account, not smoothly month by month.
    """
    out = df.copy()
    out["churned"] = out["Churn"].eq("Yes")
    out["TenureGroup"] = pd.cut(
        out["TenureMonths"],
        bins=[-1, 12, 24, 36, 48, 72],
        labels=["0-12", "13-24", "25-36", "37-48", "49-72"],
    )
    return out
