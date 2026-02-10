import streamlit as st
import pandas as pd
import plotly.express as px
from db import get_connection

conn = get_connection()

@st.cache_data(ttl=600)
def load_products():
    return pd.read_sql("SELECT * FROM VW_PRODUCT_PERFORMANCE", conn)

df = load_products()

st.header("📦 Product Performance")

category = st.selectbox("Category", df["CATEGORY"].unique())
fdf = df[df["CATEGORY"] == category]

fig = px.bar(
    fdf,
    x="BRAND",
    y="TOTAL_REVENUE",
    color="ORDERS_COUNT",
    title="Revenue by Brand"
)

st.plotly_chart(fig, use_container_width=True)
