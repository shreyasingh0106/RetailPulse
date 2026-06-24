import streamlit as st
import pandas as pd

st.title("📦 Inventory Optimization")

inventory = pd.read_csv(
    "data/inventory.csv"
)

st.dataframe(
    inventory.sort_values(
        "ReorderQty",
        ascending=False
    ).head(20)
)