# Telco Customer Churn Analysis

A data analytics learning project by **Muhammad Haseeb Ur Rehman** ([haseebio](https://github.com/haseebio) · Haseeb dev), built while learning data analytics after web development.

## Problem
Which telecom customers are leaving (churn), and why? A company that knows the pattern can fix the cause before more customers leave.

## Dataset
`data/telco_sample_data.csv` — 200 customers, 14 columns: demographics, tenure, services, contract type, billing, monthly/total charges, churn label. Sample learning data, not a real company's private data.

## Project structure
```
telco-churn-analysis/
├── main.py                  # runs everything end to end
├── src/
│   ├── load_data.py         # Part 1: load + validate columns
│   ├── clean_data.py        # Part 2: churned flag, tenure groups
│   ├── analysis.py          # Part 3: headline, churn by group, lost revenue
│   └── charts.py            # Part 4: churn-by-contract chart
├── tests/test_analysis.py   # locks the headline numbers
├── data/telco_sample_data.csv
├── charts/churn_by_contract.png
└── telco_churn_analysis.ipynb  # notebook walkthrough
```
Code is divided by job, commented to explain *why*, not just *what*.

## Method
Python with pandas, matplotlib and seaborn. Loaded and validated the data, added a True/False churn flag and tenure groups, then compared churn **rate** (not just count) by contract, tenure, internet service and payment method, and measured where lost monthly revenue comes from.

## Results (reproduced by `python main.py`, locked by tests)
- Overall churn: **74 of 200 customers (37.0%)**
- Contract is the strongest signal: month-to-month **53.4%** churn (63/118), one-year **17.0%**, two-year **8.6%**
- Early tenure is risky: 0–12 months **51.7%** churn
- Month-to-month customers are **84.3%** of lost monthly revenue
- Average monthly bill $54.17 · average tenure 37.4 months

![Churn by contract](charts/churn_by_contract.png)

## Recommendation
Move month-to-month customers onto longer contracts, and support new customers through their first year. Those two groups carry almost all the loss.

## What I learned
Ask a business question first, compare rates instead of raw counts, validate data before trusting it, split code into small testable parts, and turn numbers into one clear recommendation.

## Limits
Small sample (200 rows), sample data, correlation is not causation. No predictive model here — that is the machine learning step in my credit-risk project.

## Run it
```bash
pip install -r requirements.txt
python main.py
pytest
jupyter notebook telco_churn_analysis.ipynb
```
