"""Campus Cafeteria Sales & Trend Dashboard. Run: streamlit run app.py"""
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Cafeteria Sales Dashboard", layout="wide")


@st.cache_data
def load_data():
    return pd.read_csv("clean_sales.csv", parse_dates=["date"])


df = load_data()
st.title("Campus Cafeteria Sales & Trend Dashboard")
st.caption("Synthetic data, for demonstration only")

# Filters
first, last = df["date"].min().date(), df["date"].max().date()
dates = st.sidebar.date_input("Date range", (first, last), min_value=first, max_value=last)
items = sorted(df["item"].unique())
chosen = st.sidebar.multiselect("Items", items, default=items)

start, end = (dates[0], dates[-1]) if dates else (first, last)
data = df[df["date"].between(pd.Timestamp(start), pd.Timestamp(end)) & df["item"].isin(chosen)]
if data.empty:
    st.warning("No sales match these filters.")
    st.stop()

# Key numbers
c1, c2, c3 = st.columns(3)
c1.metric("Total revenue", f"Rs {data['revenue'].sum():,.0f}")
c2.metric("Items sold", f"{data['quantity'].sum():,}")
c3.metric("Transactions", f"{len(data):,}")

# Charts
daily = data.groupby("date", as_index=False)["revenue"].sum()
st.plotly_chart(px.line(daily, x="date", y="revenue", title="Daily revenue"))

by_item = data.groupby("item", as_index=False)[["revenue", "quantity"]].sum()
left, right = st.columns(2)
left.plotly_chart(px.bar(by_item.sort_values("revenue", ascending=False),
                         x="item", y="revenue", title="Revenue by item"))
right.plotly_chart(px.bar(by_item.sort_values("quantity", ascending=False),
                          x="item", y="quantity", title="Quantity sold by item"))

hourly = data.groupby(pd.to_datetime(data["timestamp"]).dt.hour)["revenue"].sum().reset_index()
st.plotly_chart(px.bar(hourly, x="timestamp", y="revenue", title="Revenue by hour of day",
                       labels={"timestamp": "hour"}))

st.download_button("Download filtered data", data.to_csv(index=False), "filtered_sales.csv")
