import streamlit as st
import pandas as pd
import plotly.express as px
from db import get_connection

conn = get_connection()

@st.cache_data(ttl=600)
def load_exec():
    revenue = pd.read_sql("SELECT * FROM REVENUE_BY_REGION", conn)
    top_customers = pd.read_sql("SELECT * FROM TOP_CUSTOMERS", conn)
    return revenue, top_customers

revenue_df, top_df = load_exec()

st.header("🏢 Executive Overview")

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        revenue_df,
        x="REGION",
        y="TOTAL_REVENUE",
        title="Revenue by Region"
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        top_df,
        x="NAME",
        y="TOTAL_REVENUE",
        title="Top 10 Customers",
        text_auto=True
    )
    st.plotly_chart(fig, use_container_width=True)
