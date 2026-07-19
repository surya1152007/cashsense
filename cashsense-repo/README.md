# CashSense

**AI-driven cash flow prediction & risk flagging for rural finance**

CashSense is a hackathon project built for the "AI for Rural Finance" track. It helps lenders assess borrowers who lack formal credit history — farmers, kirana shop owners, gig workers — by forecasting their cash flow and flagging repayment risk from alternative financial signals, instead of paperwork.

## Problem

Rural borrowers are financially active but invisible to traditional lenders. Their income is seasonal and undocumented, so even reliable borrowers get rejected for lack of a formal credit file.

## Solution

CashSense combines two models:

- **Cash flow forecasting** — predicts a borrower's upcoming income/expense trends, accounting for seasonal cycles (harvests, festivals)
- **Risk flagging** — scores default risk from cash flow volatility, expense-to-income ratio, and missed-payment patterns

The output is a lender-facing dashboard showing a predicted cash flow curve alongside a low/medium/high risk flag per borrower.

## Architecture

```
Data collection → Preprocessing → ┬─ Forecasting model (Prophet/ARIMA)
                                   └─ Risk model (Random Forest/XGBoost)
                                            ↓
                                      Risk engine
                                            ↓
                                    Lender dashboard (Streamlit)
```

## Tech stack

| Layer | Tools |
|---|---|
| Data processing | Python, Pandas, NumPy |
| Forecasting | Prophet / statsmodels (ARIMA) |
| Risk classification | scikit-learn (Random Forest), XGBoost |
| Dashboard | Streamlit, Plotly |
| Storage | CSV / SQLite |

## Project structure

```
cashsense-repo/
├── data/           # sample/synthetic transaction data
├── notebooks/      # exploration, model prototyping
├── src/            # data processing, forecasting, risk model code
├── dashboard/       # Streamlit app
├── requirements.txt
└── README.md
```

## Status

🚧 Idea submission stage — build in progress. Core pipeline and dashboard coming next.

## Author

Surya — B.Tech IT (AI/ML), Sathyabama Institute of Science and Technology
