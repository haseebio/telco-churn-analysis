"""Run the full Telco churn analysis end to end.

Usage: python main.py
"""
from src.load_data import load_customers
from src.clean_data import prepare
from src.analysis import headline, churn_by, lost_revenue_share
from src.charts import churn_by_contract_chart


def main():
    # 1) Load, 2) prepare, 3) analyse, 4) chart — same order as src/ parts.
    df = prepare(load_customers())
    h = headline(df)
    print(f"Customers: {h['customers']}")
    print(f"Churned: {h['churned']} ({h['churn_rate_pct']}%)")
    print(f"Avg monthly bill: ${h['avg_monthly_bill']}")
    print(f"Avg tenure: {h['avg_tenure_months']} months\n")
    for column in ["Contract", "TenureGroup", "InternetService", "PaymentMethod"]:
        print(column)
        print(churn_by(df, column).to_string(), "\n")
    print("Lost monthly revenue share by contract (%)")
    print(lost_revenue_share(df).to_string())
    print("\nChart saved:", churn_by_contract_chart(churn_by(df, "Contract")))


if __name__ == "__main__":
    main()
