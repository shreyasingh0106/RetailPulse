import streamlit as st
import pandas as pd
import plotly.express as px

st.title("👥 Customer Segmentation")

rfm = pd.read_csv("data/customer_features.csv")

fig = px.scatter(
    rfm,
    x="Frequency",
    y="Monetary",
    color="Cluster",
    size="Monetary",
    hover_data=["CustomerID"]
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(rfm.head(20))