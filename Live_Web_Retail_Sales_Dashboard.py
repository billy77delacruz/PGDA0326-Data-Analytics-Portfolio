
# LIVE WEB PROJECT 1
# Retail Sales Interactive Web Dashboard

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    url = (
        "https://raw.githubusercontent.com/"
        "leonism/sample-superstore/master/data/superstore.csv"
    )
    df = pd.read_csv(url, encoding="latin1")
    df.columns = df.columns.str.strip()
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )
    return df

st.title("Retail Sales Interactive Web Dashboard")
st.caption("Live Web Project 1 | Retail Business Intelligence")

try:
    df = load_data()
except Exception as error:
    st.error(f"Dataset could not be loaded: {error}")
    st.stop()

st.sidebar.header("Dashboard Filters")

regions = sorted(df["Region"].dropna().unique())
categories = sorted(df["Category"].dropna().unique())
segments = sorted(df["Segment"].dropna().unique())

region = st.sidebar.multiselect(
    "Select Region", regions, default=regions
)

category = st.sidebar.multiselect(
    "Select Category", categories, default=categories
)

segment = st.sidebar.multiselect(
    "Select Customer Segment", segments, default=segments
)

filtered = df[
    df["Region"].isin(region)
    & df["Category"].isin(category)
    & df["Segment"].isin(segment)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

sales = filtered["Sales"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order ID"].nunique()
margin = profit / sales * 100 if sales else 0

st.subheader("Key Performance Indicators")

a, b, c, d = st.columns(4)

a.metric("Total Sales", f"${sales:,.2f}")
b.metric("Total Profit", f"${profit:,.2f}")
c.metric("Total Orders", f"{orders:,}")
d.metric("Profit Margin", f"{margin:.2f}%")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Sales by Category")
    category_sales = filtered.groupby(
        "Category"
    )["Sales"].sum()
    st.bar_chart(category_sales)

with right:
    st.subheader("Profit by Region")
    region_profit = filtered.groupby(
        "Region"
    )["Profit"].sum()
    st.bar_chart(region_profit)

left, right = st.columns(2)

with left:
    st.subheader("Monthly Sales Trend")
    monthly = filtered.groupby(
        pd.Grouper(key="Order Date", freq="MS")
    )["Sales"].sum()
    st.line_chart(monthly)

with right:
    st.subheader("Sales by Customer Segment")
    segment_sales = filtered.groupby(
        "Segment"
    )["Sales"].sum()
    st.bar_chart(segment_sales)

st.divider()

st.subheader("Business Insights")

best_category = category_sales.idxmax()
best_region = region_profit.idxmax()

st.write(f"Highest sales category: **{best_category}**")
st.write(f"Highest profit region: **{best_region}**")
st.write(f"Overall profit margin: **{margin:.2f}%**")

st.subheader("Filtered Retail Transactions")
st.dataframe(filtered, use_container_width=True)

st.download_button(
    label="Download Filtered Sales Data",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_retail_sales.csv",
    mime="text/csv"
)

with st.expander("Numerical Validation"):
    sales_check = abs(category_sales.sum() - sales) < 0.01
    profit_check = abs(region_profit.sum() - profit) < 0.01
    segment_check = abs(segment_sales.sum() - sales) < 0.01

    checks = {
        "Category sales reconciliation": sales_check,
        "Regional profit reconciliation": profit_check,
        "Segment sales reconciliation": segment_check
    }

    for name, passed in checks.items():
        if passed:
            st.success(f"{name}: PASS")
        else:
            st.error(f"{name}: FAIL")

    st.write("Filtered records:", len(filtered))
    st.write("Original records:", len(df))

st.divider()
st.caption(
    "Data source: GitHub - leonism/sample-superstore | "
    "Developed using Python, Pandas and Streamlit | 2026"
)
