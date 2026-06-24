import streamlit as st

st.set_page_config(
    page_title="RetailPulse",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f8f9fa;
}

h1 {
    color: #ff6600;
    text-align: center;
}

h2, h3 {
    color: #0066cc;
}

[data-testid="stSidebar"] {
    background-color: #1f2937;
}

[data-testid="stSidebar"] * {
    color: white;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

st.title("📊 RetailPulse Dashboard")

st.write(
    "AI-Powered Customer Analytics & Demand Forecasting Platform"
)