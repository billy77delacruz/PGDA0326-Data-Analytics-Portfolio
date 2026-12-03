"""
Retail Sales and Customer Data Modelling Analysis
Data Analysis with Python - Project 5
Category: Multi-Table Data Modelling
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
pd.set_option("display.width", 140)

# ==========================================
# 2. FILE LOCATIONS
# ==========================================

BASE = Path(__file__).resolve().parent

OUTPUT = BASE / "Python_Retail_Modelling_Results"
OUTPUT.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD SOURCE TABLES
# ==========================================

sales = pd.read_csv(BASE / "Fact_Sales.csv")
customers = pd.read_csv(BASE / "Dim_Customer.csv")
products = pd.read_csv(BASE / "Dim_Product.csv")

original_count = len(sales)

tables = {
    "Fact_Sales": sales,
    "Dim_Customer": customers,
    "Dim_Product": products
}

print("=" * 65)
print("RETAIL SALES DATA MODELLING ANALYSIS")
print("=" * 65)

# ==========================================
# 4. DATA QUALITY ASSESSMENT
# ==========================================

quality_reports = []

for name, table in tables.items():

    table.columns = table.columns.str.strip()

    print("\nTABLE:", name)
    print("Records:", len(table))
    print("Columns:", len(table.columns))
    print("Duplicate rows:", table.duplicated().sum())

    quality = pd.DataFrame({
        "Table": name,
        "Column": table.columns,
        "Data_Type": table.dtypes.astype(str).values,
        "Missing_Values": table.isna().sum().values,
        "Unique_Values": table.nunique().values
    })

    quality_reports.append(quality)

quality_report = pd.concat(
    quality_reports,
    ignore_index=True
)

quality_report.to_csv(
    OUTPUT / "Data_Quality_Report.csv",
    index=False
)

# ==========================================
# 5. DATA CLEANING
# ==========================================

duplicates_removed = int(sales.duplicated().sum())

sales = sales.drop_duplicates().copy()
customers = customers.drop_duplicates().copy()
products = products.drop_duplicates().copy()

for table, columns in [
    (sales, ["SalesKey", "CustomerKey", "ProductKey"]),
    (customers, ["CustomerKey"]),
    (products, ["ProductKey"])
]:

    for column in columns:

        table[column] = (
            table[column]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
        )

for column in ["Quantity", "SalesAmount"]:

    sales[column] = pd.to_numeric(
        sales[column],
        errors="coerce"
    ).replace([np.inf, -np.inf], np.nan)

products["UnitPrice"] = pd.to_numeric(
    products["UnitPrice"],
    errors="coerce"
).replace([np.inf, -np.inf], np.nan)

sales["SaleDate"] = pd.to_datetime(
    sales["DateKey"].astype("string"),
    format="%Y%m%d",
    errors="coerce"
)

invalid = (
    sales["SalesKey"].isna()
    | sales["CustomerKey"].isna()
    | sales["ProductKey"].isna()
    | sales["SaleDate"].isna()
    | sales["Quantity"].isna()
    | sales["SalesAmount"].isna()
)

rejected = sales.loc[invalid].copy()
sales = sales.loc[~invalid].copy()

rejected.to_csv(
    OUTPUT / "Rejected_Records.csv",
    index=False
)

assert not sales.empty

# ==========================================
# 6. PRIMARY KEY VALIDATION
# ==========================================

assert sales["SalesKey"].is_unique
assert customers["CustomerKey"].notna().all()
assert customers["CustomerKey"].is_unique
assert products["ProductKey"].notna().all()
assert products["ProductKey"].is_unique

print("\nPRIMARY KEY VALIDATION PASSED")

# ==========================================
# 7. RELATIONSHIP VALIDATION
# ==========================================

customer_matches = sales["CustomerKey"].isin(
    customers["CustomerKey"]
)

product_matches = sales["ProductKey"].isin(
    products["ProductKey"]
)

relationship_report = pd.DataFrame({
    "Relationship": [
        "Fact_Sales.CustomerKey -> Dim_Customer.CustomerKey",
        "Fact_Sales.ProductKey -> Dim_Product.ProductKey"
    ],
    "Cardinality": [
        "Many-to-One",
        "Many-to-One"
    ],
    "Matched_Records": [
        customer_matches.sum(),
        product_matches.sum()
    ],
    "Unmatched_Records": [
        (~customer_matches).sum(),
        (~product_matches).sum()
    ]
})

relationship_report.to_csv(
    OUTPUT / "Relationship_Validation.csv",
    index=False
)

print("\nRELATIONSHIP VALIDATION")
print(relationship_report.to_string(index=False))

# ==========================================
# 8. BUILD INTEGRATED DATA MODEL
# ==========================================

model = sales.merge(
    customers,
    on="CustomerKey",
    how="left",
    validate="many_to_one",
    indicator="Customer_Match"
)

model = model.merge(
    products,
    on="ProductKey",
    how="left",
    validate="many_to_one",
    indicator="Product_Match"
)

assert len(model) == len(sales)

unmatched = model.loc[
    model["Customer_Match"].ne("both")
    | model["Product_Match"].ne("both")
]

unmatched.to_csv(
    OUTPUT / "Unmatched_Relationship_Records.csv",
    index=False
)

print("\nDATA MODEL CREATED SUCCESSFULLY")
print("Sales records:", len(sales))
print("Integrated records:", len(model))
print("Integrated columns:", len(model.columns))

# ==========================================
# 9. FEATURE ENGINEERING
# ==========================================

model["Year"] = model["SaleDate"].dt.year

model["Month"] = (
    model["SaleDate"]
    .dt.to_period("M")
    .astype(str)
)

model["Quarter"] = (
    model["SaleDate"]
    .dt.to_period("Q")
    .astype(str)
)

model["Weekday"] = model["SaleDate"].dt.day_name()

model["Reference_Value"] = (
    model["Quantity"] * model["UnitPrice"]
)

model["Price_Value_Difference"] = (
    model["SalesAmount"] - model["Reference_Value"]
)

model["Recorded_Value_Per_Unit"] = (
    model["SalesAmount"]
    / model["Quantity"].replace(0, np.nan)
)

# ==========================================
# 10. KEY PERFORMANCE INDICATORS
# ==========================================

total_sales = model["SalesAmount"].sum()
total_quantity = model["Quantity"].sum()
transactions = len(model)

active_customers = model["CustomerKey"].nunique()
active_products = model["ProductKey"].nunique()

average_transaction = model["SalesAmount"].mean()

kpi_summary = pd.DataFrame({
    "Metric": [
        "Original Sales Records",
        "Valid Sales Records",
        "Duplicates Removed",
        "Rejected Records",
        "Total Recorded Sales",
        "Total Quantity",
        "Sales Transactions",
        "Distinct Customer Keys",
        "Distinct Product Keys",
        "Average Transaction Value",
        "Unmatched Customer Records",
        "Unmatched Product Records"
    ],
    "Value": [
        original_count,
        len(model),
        duplicates_removed,
        len(rejected),
        total_sales,
        total_quantity,
        transactions,
        active_customers,
        active_products,
        average_transaction,
        (~customer_matches).sum(),
        (~product_matches).sum()
    ]
})

kpi_summary.to_csv(
    OUTPUT / "KPI_Summary.csv",
    index=False
)

print("\nKEY PERFORMANCE INDICATORS")
print(kpi_summary.round(2).to_string(index=False))

# ==========================================
# 11. SEGMENT PERFORMANCE ANALYSIS
# ==========================================

def segment_summary(column):

    group = (
        model[column]
        .astype("string")
        .fillna("Unknown")
    )

    result = model.groupby(group).agg(
        Transactions=("SalesKey", "size"),
        Total_Sales=("SalesAmount", "sum"),
        Total_Quantity=("Quantity", "sum"),
        Average_Transaction=("SalesAmount", "mean"),
        Distinct_Customers=("CustomerKey", "nunique")
    )

    if total_sales != 0:

        result["Sales_Share_Pct"] = (
            result["Total_Sales"]
            / total_sales * 100
        )

    else:

        result["Sales_Share_Pct"] = np.nan

    return result


customer_summary = segment_summary("CustomerName")
product_summary = segment_summary("ProductName")
category_summary = segment_summary("Category")
region_summary = segment_summary("Region")
segment_results = segment_summary("Segment")
monthly_summary = segment_summary("Month")
quarterly_summary = segment_summary("Quarter")
weekday_summary = segment_summary("Weekday")

summaries = {
    "Customer_Performance": customer_summary,
    "Product_Performance": product_summary,
    "Category_Performance": category_summary,
    "Regional_Performance": region_summary,
    "Customer_Segment_Performance": segment_results,
    "Monthly_Performance": monthly_summary,
    "Quarterly_Performance": quarterly_summary,
    "Weekday_Performance": weekday_summary
}

for name, summary in summaries.items():

    summary.to_csv(OUTPUT / f"{name}.csv")

    print("\n" + name.upper())
    print(summary.round(2))

# ==========================================
# 12. CUSTOMER PRODUCT ANALYSIS
# ==========================================

customer_product = pd.pivot_table(
    model,
    index=model["CustomerName"].fillna("Unknown"),
    columns=model["Category"].fillna("Unknown"),
    values="SalesAmount",
    aggfunc="sum",
    fill_value=0
)

customer_product.to_csv(
    OUTPUT / "Customer_Category_Matrix.csv"
)

# ==========================================
# 13. PRICE RECONCILIATION
# ==========================================

price_report = model[[
    "SalesKey",
    "ProductKey",
    "Quantity",
    "UnitPrice",
    "SalesAmount",
    "Reference_Value",
    "Price_Value_Difference"
]].copy()

price_report["Price_Matches"] = np.isclose(
    price_report["SalesAmount"],
    price_report["Reference_Value"],
    rtol=0,
    atol=0.01
)

price_report.to_csv(
    OUTPUT / "Price_Reconciliation.csv",
    index=False
)

price_differences = int(
    (
        price_report["Reference_Value"].notna()
        & ~price_report["Price_Matches"]
    ).sum()
)

# ==========================================
# 14. DESCRIPTIVE STATISTICS
# ==========================================

numeric_columns = [
    "Quantity",
    "SalesAmount",
    "UnitPrice",
    "Reference_Value",
    "Price_Value_Difference",
    "Recorded_Value_Per_Unit"
]

model[numeric_columns].describe().to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

model[numeric_columns].corr().to_csv(
    OUTPUT / "Correlation_Matrix.csv"
)

# ==========================================
# 15. VISUALISATIONS
# ==========================================

def save_chart(filename):

    plt.tight_layout()

    plt.savefig(
        OUTPUT / filename,
        dpi=200,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


def horizontal_chart(summary, column, title, filename):

    plt.figure(figsize=(10, 6))

    summary[column].sort_values().plot(
        kind="barh",
        color="#2563EB"
    )

    plt.title(title)
    plt.xlabel(column.replace("_", " "))
    plt.grid(axis="x", alpha=0.2)

    save_chart(filename)


horizontal_chart(
    customer_summary,
    "Total_Sales",
    "Recorded Sales by Customer",
    "01_Sales_by_Customer.png"
)

horizontal_chart(
    product_summary,
    "Total_Sales",
    "Recorded Sales by Product",
    "02_Sales_by_Product.png"
)

horizontal_chart(
    category_summary,
    "Total_Sales",
    "Recorded Sales by Category",
    "03_Sales_by_Category.png"
)

horizontal_chart(
    region_summary,
    "Total_Sales",
    "Recorded Sales by Region",
    "04_Sales_by_Region.png"
)

horizontal_chart(
    segment_results,
    "Total_Sales",
    "Recorded Sales by Customer Segment",
    "05_Sales_by_Segment.png"
)

# Chart 6: Monthly trends

plt.figure(figsize=(11, 6))

monthly_summary["Total_Sales"].plot(
    marker="o",
    color="#0D9488"
)

plt.title("Monthly Recorded Sales Trend")
plt.ylabel("Recorded Sales")
plt.xlabel("Month")
plt.grid(alpha=0.25)
plt.xticks(rotation=30)

save_chart("06_Monthly_Sales_Trend.png")

# Chart 7: Product quantity

horizontal_chart(
    product_summary,
    "Total_Quantity",
    "Quantity by Product",
    "07_Quantity_by_Product.png"
)

# Chart 8: Quarterly performance

plt.figure(figsize=(10, 6))

quarterly_summary["Total_Sales"].plot(
    kind="bar",
    color="#0D9488"
)

plt.title("Quarterly Recorded Sales")
plt.ylabel("Recorded Sales")
plt.xticks(rotation=20)

save_chart("08_Quarterly_Sales.png")

# Chart 9: Quantity and sales

plt.figure(figsize=(10, 6))

plt.scatter(
    model["Quantity"],
    model["SalesAmount"],
    alpha=0.6,
    color="#2563EB"
)

plt.title("Quantity versus Recorded Sales")
plt.xlabel("Quantity")
plt.ylabel("Recorded Sales")
plt.grid(alpha=0.2)

save_chart("09_Quantity_vs_Sales.png")

# Chart 10: Customer category matrix

fig, ax = plt.subplots(figsize=(11, 7))

image = ax.imshow(
    customer_product.values,
    aspect="auto",
    cmap="Blues"
)

ax.set_xticks(range(len(customer_product.columns)))
ax.set_xticklabels(
    customer_product.columns,
    rotation=30,
    ha="right"
)

ax.set_yticks(range(len(customer_product.index)))
ax.set_yticklabels(customer_product.index)

ax.set_title("Customer Sales by Product Category")

fig.colorbar(image, ax=ax, label="Recorded Sales")

save_chart("10_Customer_Category_Matrix.png")

# ==========================================
# 16. NUMERICAL VALIDATION
# ==========================================

assert original_count == (
    len(model) + duplicates_removed + len(rejected)
)

assert len(model) == len(sales)
assert model["SalesKey"].is_unique

assert np.isclose(
    model["SalesAmount"].sum(),
    sales["SalesAmount"].sum()
)

assert np.isclose(
    model["Quantity"].sum(),
    sales["Quantity"].sum()
)

assert (
    model["Customer_Match"].eq("both").sum()
    == customer_matches.sum()
)

assert (
    model["Product_Match"].eq("both").sum()
    == product_matches.sum()
)

for name, summary in summaries.items():

    assert summary["Transactions"].sum() == transactions

    assert np.isclose(
        summary["Total_Sales"].sum(),
        total_sales
    )

    assert np.isclose(
        summary["Total_Quantity"].sum(),
        total_quantity
    )

    print("Validation passed:", name)

assert np.isclose(
    customer_product.to_numpy().sum(),
    total_sales
)

print("\nALL NUMERICAL RECONCILIATION TESTS PASSED")

if customer_matches.all() and product_matches.all():

    relationship_status = (
        "ALL DIMENSION RELATIONSHIPS MATCHED"
    )

else:

    relationship_status = (
        "WARNING: UNMATCHED DIMENSION RECORDS EXIST"
    )

print(relationship_status)

# ==========================================
# 17. EXPORT INTEGRATED MODEL
# ==========================================

model.to_csv(
    OUTPUT / "Integrated_Retail_Data_Model.csv",
    index=False
)

# ==========================================
# 18. BUSINESS INSIGHTS
# ==========================================

insights = [
    f"Original sales records: {original_count:,}",
    f"Valid sales transactions: {transactions:,}",
    f"Total recorded sales: {total_sales:,.2f}",
    f"Total quantity: {total_quantity:,.2f}",
    f"Distinct customer keys: {active_customers}",
    f"Distinct product keys: {active_products}",
    f"Average transaction value: {average_transaction:,.2f}",
    f"Highest sales customer: "
    f"{customer_summary['Total_Sales'].idxmax()}",
    f"Highest sales product: "
    f"{product_summary['Total_Sales'].idxmax()}",
    f"Highest sales category: "
    f"{category_summary['Total_Sales'].idxmax()}",
    f"Highest sales region: "
    f"{region_summary['Total_Sales'].idxmax()}",
    f"Highest sales segment: "
    f"{segment_results['Total_Sales'].idxmax()}",
    f"Highest sales month: "
    f"{monthly_summary['Total_Sales'].idxmax()}",
    f"Records with reference price differences: "
    f"{price_differences}",
    f"Unmatched customer records: "
    f"{(~customer_matches).sum()}",
    f"Unmatched product records: "
    f"{(~product_matches).sum()}"
]

# ==========================================
# 19. BUSINESS RECOMMENDATIONS
# ==========================================

recommendations = [
    "Monitor customer sales concentration.",
    "Review regional and product category performance.",
    "Evaluate customer segment performance.",
    "Investigate differences between recorded sales "
    "and reference product values.",
    "Monitor monthly and quarterly sales patterns.",
    "Investigate product demand using quantity analysis.",
    "Validate dimension keys whenever data is refreshed.",
    "Obtain cost information before assessing profitability."
]

limitations = [
    "Recorded SalesAmount is the primary sales measure.",
    "Quantity multiplied by UnitPrice is a reference value.",
    "Price differences do not necessarily represent discounts.",
    "Currency has not been independently confirmed.",
    "Profitability cannot be calculated without cost data.",
    "The dataset is relatively small.",
    "Dataset provenance and redistribution rights "
    "require confirmation.",
    "Correlation does not establish causation."
]

report = (
    "RETAIL SALES AND CUSTOMER DATA MODELLING ANALYSIS\n\n"
    + "\n".join(insights)
    + "\n\nBUSINESS RECOMMENDATIONS\n"
    + "\n".join(recommendations)
    + "\n\nLIMITATIONS\n"
    + "\n".join(limitations)
    + "\n\nALL NUMERICAL RECONCILIATION TESTS PASSED\n"
    + relationship_status
)

(OUTPUT / "Business_Insights.txt").write_text(
    report,
    encoding="utf-8"
)

# ==========================================
# 20. DATA MODEL DOCUMENTATION
# ==========================================

model_documentation = """
RETAIL SALES DATA MODEL

FACT TABLE
Fact_Sales
Grain: One record per SalesKey

CUSTOMER DIMENSION
Dim_Customer
Primary key: CustomerKey

PRODUCT DIMENSION
Dim_Product
Primary key: ProductKey

RELATIONSHIPS

Dim_Customer.CustomerKey
    One ---- Many
Fact_Sales.CustomerKey

Dim_Product.ProductKey
    One ---- Many
Fact_Sales.ProductKey

Join method: Left join
Cardinality validation: Many-to-one

Date attributes are derived from Fact_Sales.DateKey.

Unmatched dimension records are retained and reported.

Recorded SalesAmount is preserved as the primary
sales measure. Reference product values are calculated
separately for reconciliation.
"""

(OUTPUT / "Data_Model_Documentation.txt").write_text(
    model_documentation,
    encoding="utf-8"
)

# ==========================================
# 21. FINAL RESULTS
# ==========================================

print("\nFINAL KPI SUMMARY")
print(kpi_summary.round(2).to_string(index=False))

print("\nFINAL BUSINESS INSIGHTS")
print("\n".join(insights))

print("\nRELATIONSHIP STATUS")
print(relationship_status)

print("\nAll analytical outputs saved to:")
print(OUTPUT)

print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY")
