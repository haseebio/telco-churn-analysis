"""Part 4 — Charts. One chart, one message."""
import matplotlib
matplotlib.use("Agg")  # save to file, no display needed
import matplotlib.pyplot as plt


def churn_by_contract_chart(table, path="charts/churn_by_contract.png"):
    """Bar chart: churn rate by contract type (the strongest signal)."""
    fig, ax = plt.subplots(figsize=(7, 4))
    table["churn_rate_%"].plot(kind="bar", ax=ax, color="#C7381A")
    ax.set_ylabel("Churn rate (%)")
    ax.set_xlabel("Contract")
    ax.set_title("Month-to-month customers churn far more")
    plt.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path
