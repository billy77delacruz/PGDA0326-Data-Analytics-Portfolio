"""
Retail Store Sales and Profitability Analysis
Data Analysis with Python - Project 1
Category: One-File Analysis
Development Date: 1 December 2026
"""

# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)

# ==========================================
# 2. FILE LOCATIONS
# ==========================================

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "Retail_Store_Performance.csv"
OUTPUT = BASE / "Python_Retail_Analysis_Results"

OUTPUT.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD DATASET
# ==========================================

raw = pd.read_csv(DATA_FILE)
df = raw.copy()

print("=" * 65)
print("RETAIL STORE SALES AND PROFITABILITY ANALYSIS")
print("=" * 65)

print("\nOriginal dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

# ==========================================
# 4. DATA QUALITY ASSESSMENT
# ==========================================

print("\nDATA QUALITY ASSESSMENT")
print("\nMissing values:")
print(df.isna().sum())

duplicates = int(df.duplicated().sum())
print("\nExact duplicate rows:", duplicates)

print("\nOriginal data types:")
print(df.dtypes)

# ==========================================
# 5. DATA CLEANING
# ==========================================

df.columns = df.columns.str.strip()

required = [
    "Date", "Store", "Region", "Category",
    "Units_Sold", "Sales", "Profit", "Discount"
]

assert set(required).issubset(df.columns)

df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
)

numeric_columns = [
    "Units_Sold", "Sales", "Profit", "Discount"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )
    df[column] = df[column].replace(
        [np.inf, -np.inf], np.nan
    )

for column in ["Store", "Region", "Category"]:
    df[column] = df[column].astype("string").str.strip()
    df[column] = df[column].replace("", pd.NA)

# Preserve exact duplicates because there is
# no unique transaction identifier.

invalid = df[required].isna().any(axis=1)

rejected = df.loc[invalid].copy()
df = df.loc[~invalid].copy()

assert not df.empty, "No valid records remaining"

print("\nDATA CLEANING RESULTS")
print("Original records:", len(raw))
print("Rejected records:", len(rejected))
print("Valid records:", len(df))
print("Exact duplicates retained:", duplicates)

rejected.to_csv(
    OUTPUT / "Rejected_Records.csv", index=False
)

# ==========================================
# 6. FEATURE ENGINEERING
# ==========================================

df["Month"] = df["Date"].dt.to_period("M").astype(str)

df["Profit_Margin_Pct"] = (
    df["Profit"]
    .div(df["Sales"].replace(0, np.nan))
    .mul(100)
)

# ==========================================
# 7. KEY PERFORMANCE INDICATORS
# ==========================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_units = df["Units_Sold"].sum()

average_sales = df["Sales"].mean()
average_profit = df["Profit"].mean()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else np.nan
)

print("\nKEY PERFORMANCE INDICATORS")
print("-" * 50)

print(f"Total records: {len(df):,}")
print(f"Total sales: {total_sales:,.2f}")
print(f"Total profit: {total_profit:,.2f}")
print(f"Total units sold: {total_units:,.0f}")
print(f"Average sales per record: {average_sales:,.2f}")
print(f"Average profit per record: {average_profit:,.2f}")
print(f"Overall profit margin: {profit_margin:.2f}%")
print(f"Number of stores: {df['Store'].nunique()}")
print(f"Number of regions: {df['Region'].nunique()}")
print(f"Number of categories: {df['Category'].nunique()}")

print("\nDate range:")
print(df["Date"].min(), "to", df["Date"].max())

# ==========================================
# 8. DESCRIPTIVE STATISTICS
# ==========================================

statistics = df[numeric_columns].describe()

print("\nDESCRIPTIVE STATISTICS")
print(statistics.round(2))

statistics.to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

# ==========================================
# 9. GROUPED PERFORMANCE ANALYSIS
# ==========================================

def performance_summary(group_column):

    result = df.groupby(group_column).agg(
        Records=("Sales", "size"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Units_Sold=("Units_Sold", "sum"),
        Average_Discount=("Discount", "mean")
    )

    result["Profit_Margin_Pct"] = (
        result["Total_Profit"]
        .div(result["Total_Sales"].replace(0, np.nan))
        .mul(100)
    )

    return result.sort_values(
        "Total_Sales", ascending=False
    )


store_summary = performance_summary("Store")
region_summary = performance_summary("Region")
category_summary = performance_summary("Category")

monthly_summary = performance_summary(
    "Month"
).sort_index()

discount_summary = performance_summary(
    "Discount"
).sort_index()

print("\nSTORE PERFORMANCE")
print(store_summary.round(2))

print("\nREGIONAL PERFORMANCE")
print(region_summary.round(2))

print("\nCATEGORY PERFORMANCE")
print(category_summary.round(2))

print("\nMONTHLY PERFORMANCE")
print(monthly_summary.round(2))

print("\nDISCOUNT PERFORMANCE")
print(discount_summary.round(2))

# ==========================================
# 10. CORRELATION ANALYSIS
# ==========================================

correlation = df[numeric_columns].corr()

print("\nCORRELATION ANALYSIS")
print(correlation.round(4))

discount_profit_corr = correlation.loc[
    "Discount", "Profit"
]

print(
    "\nDiscount and profit correlation:",
    round(discount_profit_corr, 4)
)

correlation.to_csv(
    OUTPUT / "Correlation_Analysis.csv"
)

# ==========================================
# 11. VISUALISATIONS
# ==========================================

def save_chart(filename):

    plt.tight_layout()

    plt.savefig(
        OUTPUT / filename,
        dpi=200,
        bbox_inches="tight"
    )

    plt.show()


# Chart 1: Sales by store

plt.figure(figsize=(10, 6))

store_summary["Total_Sales"].sort_values().plot(
    kind="barh", color="#2563EB"
)

plt.title("Total Sales by Store")
plt.xlabel("Total Sales")
plt.ylabel("Store")
plt.grid(axis="x", alpha=0.25)

save_chart("01_Sales_by_Store.png")


# Chart 2: Profit by region

plt.figure(figsize=(10, 6))

region_summary["Total_Profit"].plot(
    kind="bar", color="#059669"
)

plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

save_chart("02_Profit_by_Region.png")


# Chart 3: Sales and profit by category

category_summary[
    ["Total_Sales", "Total_Profit"]
].plot(
    kind="bar",
    figsize=(11, 6),
    color=["#2563EB", "#059669"]
)

plt.title("Sales and Profit by Product Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.xticks(rotation=25, ha="right")

save_chart("03_Category_Performance.png")


# Chart 4: Monthly sales trend

plt.figure(figsize=(11, 6))

plt.plot(
    monthly_summary.index,
    monthly_summary["Total_Sales"],
    marker="o",
    linewidth=2,
    color="#2563EB"
)

plt.title("Monthly Retail Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(alpha=0.25)

save_chart("04_Monthly_Sales_Trend.png")


# Chart 5: Discount versus profit

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Discount"],
    df["Profit"],
    alpha=0.5,
    color="#7C3AED"
)

plt.title("Relationship Between Discount and Profit")
plt.xlabel("Discount (Dataset Scale)")
plt.ylabel("Profit")
plt.grid(alpha=0.25)

save_chart("05_Discount_vs_Profit.png")


# Chart 6: Profit margin by category

plt.figure(figsize=(10, 6))

category_summary[
    "Profit_Margin_Pct"
].sort_values().plot(
    kind="barh", color="#0D9488"
)

plt.title("Profit Margin by Product Category")
plt.xlabel("Profit Margin (%)")
plt.ylabel("Category")

save_chart("06_Category_Profit_Margin.png")

# ==========================================
# 12. BUSINESS INSIGHTS
# ==========================================

best_store = store_summary["Total_Sales"].idxmax()
best_region = region_summary["Total_Profit"].idxmax()
best_category = category_summary["Total_Profit"].idxmax()
best_month = monthly_summary["Total_Sales"].idxmax()

insights = [
    f"Highest sales store: {best_store}",
    f"Most profitable region: {best_region}",
    f"Most profitable category: {best_category}",
    f"Highest sales month: {best_month}",
    f"Overall profit margin: {profit_margin:.2f}%",
    f"Discount-profit correlation: {discount_profit_corr:.4f}"
]

print("\nKEY BUSINESS INSIGHTS")

for insight in insights:
    print("-", insight)

print("\nBUSINESS RECOMMENDATIONS")

recommendations = [
    "Review practices used by the highest sales store.",
    "Investigate opportunities in lower-profit regions.",
    "Compare category profit margins before allocating resources.",
    "Use monthly trends to support inventory planning.",
    "Evaluate discount effectiveness using sales and profit together.",
    "Do not interpret correlation as proof of causation."
]

for recommendation in recommendations:
    print("-", recommendation)

# ==========================================
# 13. NUMERICAL VALIDATION
# ==========================================

assert len(raw) == len(df) + len(rejected)

assert df[required].isna().sum().sum() == 0

summaries = [
    store_summary,
    region_summary,
    category_summary,
    monthly_summary,
    discount_summary
]

for summary in summaries:

    assert np.isclose(
        summary["Total_Sales"].sum(),
        total_sales
    )

    assert np.isclose(
        summary["Total_Profit"].sum(),
        total_profit
    )

    assert np.isclose(
        summary["Units_Sold"].sum(),
        total_units
    )

    assert summary["Records"].sum() == len(df)

print("\n" + "=" * 65)
print("ALL NUMERICAL VALIDATION TESTS PASSED")
print("=" * 65)

# ==========================================
# 14. EXPORT ANALYTICAL RESULTS
# ==========================================

df.to_csv(
    OUTPUT / "Cleaned_Retail_Data.csv",
    index=False
)

store_summary.to_csv(
    OUTPUT / "Store_Performance.csv"
)

region_summary.to_csv(
    OUTPUT / "Regional_Performance.csv"
)

category_summary.to_csv(
    OUTPUT / "Category_Performance.csv"
)

monthly_summary.to_csv(
    OUTPUT / "Monthly_Performance.csv"
)

discount_summary.to_csv(
    OUTPUT / "Discount_Performance.csv"
)

kpi_summary = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Valid Records",
        "Rejected Records",
        "Total Sales",
        "Total Profit",
        "Total Units Sold",
        "Average Sales per Record",
        "Average Profit per Record",
        "Profit Margin Percentage"
    ],
    "Value": [
        len(raw),
        len(df),
        len(rejected),
        total_sales,
        total_profit,
        total_units,
        average_sales,
        average_profit,
        profit_margin
    ]
})

kpi_summary.to_csv(
    OUTPUT / "KPI_Summary.csv",
    index=False
)

report = (
    "RETAIL STORE SALES AND PROFITABILITY ANALYSIS\n\n"
    + "\n".join(insights)
    + "\n\nBUSINESS RECOMMENDATIONS\n"
    + "\n".join(recommendations)
    + "\n\nLIMITATIONS\n"
    + "Currency and dataset provenance are unconfirmed.\n"
    + "Exact duplicates were retained because no unique "
    + "transaction identifier was available.\n"
    + "Correlation does not establish causation.\n"
    + "\nALL NUMERICAL VALIDATION TESTS PASSED\n"
)

(OUTPUT / "Business_Insights.txt").write_text(
    report, encoding="utf-8"
)

print("\nAll analytical reports and charts exported to:")
print(OUTPUT)

print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY")
