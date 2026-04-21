import streamlit as st
import pandas as pd

st.title("Retail Sales Dashboard")

# Load data
df = pd.read_csv("sales_data.csv")

df["total_sales"] = df["quantity"] * df["price"]

st.write("### Data Preview")
st.dataframe(df)

# Total revenue
st.write("### Total Revenue")
st.write(df["total_sales"].sum())

# Top product
top_product = df.groupby("product")["quantity"].sum().idxmax()
st.write("### Top Product")
st.write(top_product)

# Chart
st.write("### Sales by City")
city_sales = df.groupby("city")["total_sales"].sum()
st.bar_chart(city_sales)