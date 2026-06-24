import streamlit as st
import pandas as pd

st.title("⚠️ Churn Prediction")

risk = pd.read_csv(
    "data/high_risk_customers.csv"
)

top_risk = risk.sort_values(
    "Probability",
    ascending=False
)

st.dataframe(
    top_risk.head(20)
)