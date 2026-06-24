import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Exploratory Data Analysis")

df = pd.read_csv("data/cleaned_data.csv")

# Revenue by Country
country = (
    df.groupby("Country")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
    .head(10)
)

fig1 = px.bar(
    country,
    x="Country",
    y="Revenue",
    title="Top Revenue Countries"
)

st.plotly_chart(fig1, use_container_width=True)

# Top Products
products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
    .head(10)
)

fig2 = px.bar(
    products,
    x="Revenue",
    y="Description",
    orientation="h",
    title="Top Products"
)

st.plotly_chart(fig2, use_container_width=True)