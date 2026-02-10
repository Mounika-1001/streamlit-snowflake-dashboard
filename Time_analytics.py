import streamlit as st
import pandas as pd
import plotly.express as px
from db import get_connection

conn = get_connection()

@st.cache_data(ttl=600)
def load_time():
    return pd.read_sql("SELECT * FROM VW_TIME_ANALYTICS", conn)

df = load_time()

st.header("📈 Revenue Trend Analysis")

year = st.selectbox("Year", sorted(df["YEAR"].unique()))
fdf = df[df["YEAR"] == year]

fig = px.line(
    fdf,
    x="MONTH_NAME",
    y="MONTHLY_REVENUE",
    markers=True,
    title=f"Monthly Revenue – {year}"
)

st.plotly_chart(fig, use_container_width=True)
