"""Part 3 — Answer the business questions.

Every function returns plain numbers/tables so results can be tested,
printed, charted, or written into the README without duplication.
"""


def headline(df):
    """Overall churn picture in one dictionary."""
    return {
        "customers": int(len(df)),
        "churned": int(df["churned"].sum()),
        "churn_rate_pct": round(float(df["churned"].mean() * 100), 1),
        "avg_monthly_bill": round(float(df["MonthlyCharges"].mean()), 2),
        "avg_tenure_months": round(float(df["TenureMonths"].mean()), 1),
    }


def churn_by(df, column):
    """Churn count and rate for each value of a column.

    Rate matters more than count: a big group naturally has more
    churned customers even when its risk is low.
    """
    table = df.groupby(column, observed=True)["churned"].agg(["count", "sum", "mean"])
    table["churn_rate_%"] = (table["mean"] * 100).round(1)
    return table[["count", "sum", "churn_rate_%"]]


def lost_revenue_share(df):
    """Share of lost monthly revenue coming from each contract type."""
    lost = df[df["churned"]].groupby("Contract")["MonthlyCharges"].sum()
    return (lost / lost.sum() * 100).round(1)
