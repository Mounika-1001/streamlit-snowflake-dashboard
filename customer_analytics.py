import streamlit as st
import pandas as pd
from db import get_connection

conn = get_connection()

@st.cache_data(ttl=600)
def load_customers():
    return pd.read_sql("SELECT * FROM VW_CUSTOMER_ANALYTICS", conn)

df = load_customers()

st.header("👥 Customer Analytics")

segment = st.selectbox("Segment", df["SEGMENT"].unique())
geo = st.selectbox("Geography", df["GEOGRAPHY"].unique())

fdf = df[(df["SEGMENT"] == segment) & (df["GEOGRAPHY"] == geo)]

c1, c2, c3 = st.columns(3)
c1.metric("Customers", fdf["CUSTOMER_ID"].nunique())
c2.metric("Total Revenue", f"₹ {fdf['LIFETIME_REVENUE'].sum():,.0f}")
c3.metric("Avg Order Value", f"₹ {fdf['AVG_ORDER_VALUE'].mean():,.0f}")

st.dataframe(fdf, use_container_width=True)
