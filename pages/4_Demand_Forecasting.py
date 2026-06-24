import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📅 Demand Forecasting")

forecast = pd.read_csv("data/forecast.csv")

fig = px.line(
    forecast,
    x="ds",
    y="yhat",
    title="30-Day Revenue Forecast"
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    forecast[["ds","yhat"]].tail(30)
)