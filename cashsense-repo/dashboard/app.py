"""
CashSense — Lender dashboard (Streamlit)

Displays a predicted cash flow curve and a risk flag (low/medium/high)
per borrower. This is a scaffold — wire it up to src/forecasting.py
and src/risk_model.py once those are built.
"""

import streamlit as st

st.set_page_config(page_title="CashSense", layout="wide")

st.title("CashSense")
st.caption("AI-driven cash flow prediction & risk flagging for rural finance")

st.info("Dashboard scaffold — model outputs will be wired in here.")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Predicted cash flow")
    st.write("Chart placeholder — plug in forecasting model output")

with col2:
    st.subheader("Risk flag")
    st.write("Placeholder — plug in risk model output (Low / Medium / High)")
