

import streamlit as st
import pandas as pd

df = pd.read_csv("data/cleaned_data.csv")

revenue = df["Revenue"].sum()
customers = df["CustomerID"].nunique()
products = df["Description"].nunique()

st.markdown(
"""
<h1 style='text-align:center;color:#ff6600;'>
RetailPulse Dashboard
</h1>
""",
unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Total Revenue", f"${revenue:,.0f}")

with col2:
    st.metric("👥 Customers", customers)

with col3:
    st.metric("📦 Products", products)