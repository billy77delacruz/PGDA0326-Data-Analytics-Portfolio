"""
AI-Infused Customer Order and Data Quality Analysis
Data Analysis with Python - Project 6
Category: AI-Infused Analysis
Development Date: 1 December 2026
"""

# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from time import perf_counter
from decimal import Decimal

start_time = perf_counter()

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

# ==========================================
# 2. FILE LOCATIONS
# ==========================================

BASE = Path(__file__).resolve().parent

OUTPUT = BASE / "Python_AI_Customer_Order_Results"
OUTPUT.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD SOURCE DATA
# ==========================================

raw = pd.read_csv(BASE / "Customer_Orders_Messy.csv")

raw.columns = raw.columns.str.strip()

original_count = len(raw)

required_columns = [
    "OrderID",
    "CustomerFullName",
    "Region",
    "Category",
    "Quantity",
    "UnitPrice",
    "Status"
]

assert set(required_columns).issubset(raw.columns)

print("=" * 65)
print("AI-INFUSED CUSTOMER ORDER ANALYSIS")
print("=" * 65)

print("Original records:", original_count)
print("Original columns:", len(raw.columns))

# ==========================================
# 4. INITIAL DATA QUALITY ASSESSMENT
# ==========================================

quality_before = pd.DataFrame({
    "Column": raw.columns,
    "Data_Type": raw.dtypes.astype(str).values,
    "Missing_Values": raw.isna().sum().values,
    "Unique_Values": raw.nunique().values
})

quality_before.to_csv(
    OUTPUT / "Data_Quality_Before.csv",
    index=False
)

# ==========================================
# 5. EXACT DUPLICATE REMOVAL
# ==========================================

duplicate_mask = raw.duplicated()

duplicates = raw.loc[duplicate_mask].copy()

duplicates_removed = len(duplicates)

duplicates.to_csv(
    OUTPUT / "Duplicate_Records.csv",
    index=False
)

df = raw.loc[~duplicate_mask].copy()

print("\nExact duplicates removed:", duplicates_removed)
print("Records after duplicate removal:", len(df))

# ==========================================
# 6. TEXT STANDARDISATION
# ==========================================

text_columns = [
    "OrderID",
    "CustomerFullName",
    "Region",
    "Category",
    "Status"
]

for column in text_columns:

    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .replace("", pd.NA)
    )

for column in ["Region", "Category", "Status"]:

    df[column] = df[column].str.title()

# Preserve customer names and order identifiers
# without assuming different names are the same person.

# ==========================================
# 7. NUMERICAL DATA CLEANING
# ==========================================

for column in ["Quantity", "UnitPrice"]:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    ).replace([np.inf, -np.inf], np.nan)

# ==========================================
# 8. INVALID RECORD IDENTIFICATION
# ==========================================

invalid = (
    df["OrderID"].isna()
    | df["Quantity"].isna()
    | df["UnitPrice"].isna()
    | (df["Quantity"] <= 0)
    | (df["Quantity"] % 1 != 0)
    | (df["UnitPrice"] < 0)
)

rejected = df.loc[invalid].copy()

df = df.loc[~invalid].copy()

rejected.to_csv(
    OUTPUT / "Rejected_Records.csv",
    index=False
)

assert not df.empty

# ==========================================
# 9. MISSING CATEGORY HANDLING
# ==========================================

for column in [
    "CustomerFullName",
    "Region",
    "Category",
    "Status"
]:

    df[column] = df[column].fillna("Unknown")

# ==========================================
# 10. ORDER IDENTIFIER VALIDATION
# ==========================================

repeated_ids = df.loc[
    df["OrderID"].duplicated(keep=False)
].copy()

repeated_ids.to_csv(
    OUTPUT / "Repeated_Order_IDs.csv",
    index=False
)

# Repeated identifiers are reported rather
# than automatically deleted because they
# could represent separate order lines.

# ==========================================
# 11. FEATURE ENGINEERING
# ==========================================

df["OrderValue"] = (
    df["Quantity"] * df["UnitPrice"]
)

df["IsCancelled"] = (
    df["Status"]
    .str.casefold()
    .isin(["cancelled", "canceled"])
)

df["IsCompleted"] = (
    df["Status"]
    .str.casefold()
    .eq("completed")
)

df["IsShipped"] = (
    df["Status"]
    .str.casefold()
    .eq("shipped")
)

df["IsPending"] = (
    df["Status"]
    .str.casefold()
    .eq("pending")
)

# Order value is not automatically recognised revenue.

# ==========================================
# 12. KEY PERFORMANCE INDICATORS
# ==========================================

valid_records = len(df)

total_value = df["OrderValue"].sum()

total_quantity = df["Quantity"].sum()

unique_orders = df["OrderID"].nunique()

known_customers = df.loc[
    df["CustomerFullName"].ne("Unknown"),
    "CustomerFullName"
].nunique()

average_record_value = df["OrderValue"].mean()

cancelled_records = int(df["IsCancelled"].sum())

completed_records = int(df["IsCompleted"].sum())

shipped_records = int(df["IsShipped"].sum())

pending_records = int(df["IsPending"].sum())

cancellation_rate = (
    cancelled_records / valid_records * 100
)

cancelled_value = df.loc[
    df["IsCancelled"],
    "OrderValue"
].sum()

non_cancelled_value = df.loc[
    ~df["IsCancelled"],
    "OrderValue"
].sum()

duplicate_rate = (
    duplicates_removed / original_count * 100
)

kpi_summary = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Exact Duplicates Removed",
        "Duplicate Rate Percentage",
        "Rejected Records",
        "Valid Records",
        "Distinct Order IDs",
        "Distinct Known Customer Names",
        "Total Quantity",
        "Total Order Value",
        "Average Record Value",
        "Completed Records",
        "Shipped Records",
        "Pending Records",
        "Cancelled Records",
        "Cancellation Rate Percentage",
        "Cancelled Order Value",
        "Non-Cancelled Order Value",
        "Records with Repeated Order IDs"
    ],
    "Value": [
        original_count,
        duplicates_removed,
        duplicate_rate,
        len(rejected),
        valid_records,
        unique_orders,
        known_customers,
        total_quantity,
        total_value,
        average_record_value,
        completed_records,
        shipped_records,
        pending_records,
        cancelled_records,
        cancellation_rate,
        cancelled_value,
        non_cancelled_value,
        len(repeated_ids)
    ]
})

kpi_summary.to_csv(
    OUTPUT / "KPI_Summary.csv",
    index=False
)

# ==========================================
# 13. PERFORMANCE ANALYSIS
# ==========================================

def performance_summary(column):

    result = df.groupby(
        column,
        dropna=False
    ).agg(
        Records=("OrderID", "size"),
        Distinct_Orders=("OrderID", "nunique"),
        Total_Quantity=("Quantity", "sum"),
        Total_Order_Value=("OrderValue", "sum"),
        Average_Record_Value=("OrderValue", "mean"),
        Cancelled_Records=("IsCancelled", "sum")
    )

    result["Cancellation_Rate_Pct"] = (
        result["Cancelled_Records"]
        / result["Records"] * 100
    )

    return result


region_summary = performance_summary("Region")

category_summary = performance_summary("Category")

customer_summary = performance_summary("CustomerFullName")

status_summary = performance_summary("Status")

summaries = {
    "Regional_Performance": region_summary,
    "Category_Performance": category_summary,
    "Customer_Performance": customer_summary,
    "Order_Status_Performance": status_summary
}

for name, summary in summaries.items():

    summary.to_csv(OUTPUT / f"{name}.csv")

# ==========================================
# 14. REGION CATEGORY MATRIX
# ==========================================

region_category = pd.pivot_table(
    df,
    index="Region",
    columns="Category",
    values="OrderValue",
    aggfunc="sum",
    fill_value=0
)

region_category.to_csv(
    OUTPUT / "Region_Category_Matrix.csv"
)

# ==========================================
# 15. DESCRIPTIVE STATISTICS
# ==========================================

numeric_columns = [
    "Quantity",
    "UnitPrice",
    "OrderValue"
]

df[numeric_columns].describe().to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

df[numeric_columns].corr().to_csv(
    OUTPUT / "Correlation_Matrix.csv"
)

# ==========================================
# 16. FINAL DATA QUALITY ASSESSMENT
# ==========================================

quality_after = pd.DataFrame({
    "Column": df.columns,
    "Data_Type": df.dtypes.astype(str).values,
    "Missing_Values": df.isna().sum().values,
    "Unique_Values": df.nunique().values
})

quality_after.to_csv(
    OUTPUT / "Data_Quality_After.csv",
    index=False
)

quality_comparison = pd.DataFrame({
    "Metric": [
        "Records",
        "Exact Duplicate Rows",
        "Missing Source Field Values"
    ],
    "Before": [
        len(raw),
        raw.duplicated().sum(),
        raw[required_columns].isna().sum().sum()
    ],
    "After": [
        len(df),
        df[required_columns].duplicated().sum(),
        df[required_columns].isna().sum().sum()
    ]
})

quality_comparison.to_csv(
    OUTPUT / "Data_Quality_Comparison.csv",
    index=False
)

# ==========================================
# 17. INDEPENDENT NUMERICAL VERIFICATION
# ==========================================

# Alternative calculation using Python loops
# and Decimal rather than Pandas aggregation.

independent_total = sum(
    (
        Decimal(str(quantity))
        * Decimal(str(price))
        for quantity, price in zip(
            df["Quantity"],
            df["UnitPrice"]
        )
    ),
    Decimal("0")
)

independent_quantity = sum(
    int(quantity)
    for quantity in df["Quantity"]
)

independent_cancelled = sum(
    1 for status in df["Status"]
    if status.casefold() in ["cancelled", "canceled"]
)

independent_rate = (
    independent_cancelled / len(df) * 100
)

checks = [
    (
        "Source record reconciliation",
        original_count
        == valid_records + duplicates_removed + len(rejected)
    ),
    (
        "Expected source duplicate count",
        duplicates_removed == 5
    ),
    (
        "Independent order value reconciliation",
        abs(
            independent_total - Decimal(str(total_value))
        ) <= Decimal("0.01")
    ),
    (
        "Independent quantity reconciliation",
        independent_quantity == total_quantity
    ),
    (
        "Independent cancellation count",
        independent_cancelled == cancelled_records
    ),
    (
        "Independent cancellation rate",
        np.isclose(independent_rate, cancellation_rate)
    ),
    (
        "Cancelled and non-cancelled value reconciliation",
        np.isclose(
            cancelled_value + non_cancelled_value,
            total_value,
            rtol=0,
            atol=0.01
        )
    ),
    (
        "Region category matrix reconciliation",
        np.isclose(
            region_category.to_numpy().sum(),
            total_value,
            rtol=0,
            atol=0.01
        )
    )
]

for name, summary in summaries.items():

    checks.append((
        name + " record reconciliation",
        summary["Records"].sum() == valid_records
    ))

    checks.append((
        name + " value reconciliation",
        np.isclose(
            summary["Total_Order_Value"].sum(),
            total_value,
            rtol=0,
            atol=0.01
        )
    ))

validation_report = pd.DataFrame(
    checks,
    columns=["Validation_Test", "Passed"]
)

validation_report.to_csv(
    OUTPUT / "Numerical_Validation.csv",
    index=False
)

print("\nNUMERICAL VALIDATION")
print(validation_report.to_string(index=False))

assert validation_report["Passed"].all(), (
    "One or more validation checks failed."
)

# ==========================================
# 18. AI APPROACH COMPARISON
# ==========================================

# Candidate method: aggregate the raw data
# without removing duplicate records.

raw_candidate_value = (
    raw["Quantity"] * raw["UnitPrice"]
).sum()

duplicate_value = (
    duplicates["Quantity"]
    * duplicates["UnitPrice"]
).sum()

method_comparison = pd.DataFrame({
    "Method": [
        "Raw aggregation without cleaning",
        "Validated cleaned aggregation",
        "Independent Decimal calculation"
    ],
    "Order_Value": [
        raw_candidate_value,
        total_value,
        float(independent_total)
    ]
})

method_comparison.to_csv(
    OUTPUT / "AI_Method_Comparison.csv",
    index=False
)

# This is a deliberately tested candidate method,
# not a claim that an actual AI error occurred.

# ==========================================
# 19. VISUALISATIONS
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


def bar_chart(series, title, xlabel, filename):

    plt.figure(figsize=(10, 6))

    series.sort_values().plot(
        kind="barh",
        color="#2563EB"
    )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.grid(axis="x", alpha=0.2)

    save_chart(filename)


# Chart 1: Order status

bar_chart(
    status_summary["Records"],
    "Order Records by Status",
    "Records",
    "01_Order_Status.png"
)

# Chart 2: Regional order value

bar_chart(
    region_summary["Total_Order_Value"],
    "Order Value by Region",
    "Order Value",
    "02_Order_Value_by_Region.png"
)

# Chart 3: Category order value

bar_chart(
    category_summary["Total_Order_Value"],
    "Order Value by Category",
    "Order Value",
    "03_Order_Value_by_Category.png"
)

# Chart 4: Customer performance

bar_chart(
    customer_summary["Total_Order_Value"].nlargest(10),
    "Top 10 Customer Names by Order Value",
    "Order Value",
    "04_Top_Customers.png"
)

# Chart 5: Regional cancellation rates

bar_chart(
    region_summary["Cancellation_Rate_Pct"],
    "Cancellation Rate by Region",
    "Percentage",
    "05_Regional_Cancellation_Rate.png"
)

# Chart 6: Quantity by category

bar_chart(
    category_summary["Total_Quantity"],
    "Quantity by Category",
    "Quantity",
    "06_Quantity_by_Category.png"
)

# Chart 7: Data cleaning comparison

plt.figure(figsize=(9, 6))

plt.bar(
    ["Original", "After Deduplication", "Valid"],
    [
        original_count,
        original_count - duplicates_removed,
        valid_records
    ],
    color=["#64748B", "#2563EB", "#0D9488"]
)

plt.title("Data Cleaning Record Reconciliation")
plt.ylabel("Records")

save_chart("07_Data_Cleaning_Comparison.png")

# Chart 8: Raw versus validated value

plt.figure(figsize=(9, 6))

plt.bar(
    ["Raw Aggregation", "Validated Aggregation"],
    [raw_candidate_value, total_value],
    color=["#64748B", "#0D9488"]
)

plt.title("Effect of Data Cleaning on Order Value")
plt.ylabel("Order Value")

save_chart("08_AI_Method_Comparison.png")

# Chart 9: Order value distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["OrderValue"],
    bins=12,
    color="#2563EB",
    edgecolor="white"
)

plt.title("Distribution of Order Record Values")
plt.xlabel("Order Value")
plt.ylabel("Frequency")

save_chart("09_Order_Value_Distribution.png")

# Chart 10: Region category matrix

fig, ax = plt.subplots(figsize=(10, 7))

image = ax.imshow(
    region_category.values,
    aspect="auto",
    cmap="Blues"
)

ax.set_xticks(range(len(region_category.columns)))

ax.set_xticklabels(
    region_category.columns,
    rotation=30,
    ha="right"
)

ax.set_yticks(range(len(region_category.index)))

ax.set_yticklabels(region_category.index)

ax.set_title("Order Value by Region and Category")

fig.colorbar(image, ax=ax, label="Order Value")

save_chart("10_Region_Category_Matrix.png")

# ==========================================
# 20. EXPORT CLEANED DATA
# ==========================================

df.to_csv(
    OUTPUT / "Cleaned_Customer_Orders.csv",
    index=False
)

# ==========================================
# 21. BUSINESS INSIGHTS
# ==========================================

insights = [
    f"Original records: {original_count}",
    f"Exact duplicates removed: {duplicates_removed}",
    f"Valid records: {valid_records}",
    f"Rejected records: {len(rejected)}",
    f"Distinct order IDs: {unique_orders}",
    f"Total quantity: {total_quantity:,.0f}",
    f"Total order value: {total_value:,.2f}",
    f"Average record value: {average_record_value:,.2f}",
    f"Completed records: {completed_records}",
    f"Shipped records: {shipped_records}",
    f"Pending records: {pending_records}",
    f"Cancelled records: {cancelled_records}",
    f"Cancellation rate: {cancellation_rate:.2f}%",
    f"Cancelled order value: {cancelled_value:,.2f}",
    f"Highest value region: "
    f"{region_summary['Total_Order_Value'].idxmax()}",
    f"Highest value category: "
    f"{category_summary['Total_Order_Value'].idxmax()}",
    f"Raw aggregation value: {raw_candidate_value:,.2f}",
    f"Duplicate record value: {duplicate_value:,.2f}",
    f"Raw minus validated value: "
    f"{raw_candidate_value - total_value:,.2f}",
    f"Independent calculation: {independent_total:,.2f}",
    f"Validation tests passed: "
    f"{validation_report['Passed'].sum()}/{len(checks)}"
]

recommendations = [
    "Remove verified exact duplicates before reporting.",
    "Investigate repeated order identifiers separately.",
    "Monitor cancellation rates by region and category.",
    "Investigate missing categorical information.",
    "Review high-value customer and category concentration.",
    "Reconcile analytical totals using an alternative method.",
    "Confirm order status definitions before reporting revenue."
]

limitations = [
    "The dataset is relatively small.",
    "Order value is not necessarily recognised revenue.",
    "Currency has not been independently confirmed.",
    "Customer names are not verified unique customer identifiers.",
    "Exact duplicate removal assumes identical rows are redundant.",
    "Repeated order identifiers may represent valid order lines.",
    "Dataset provenance and redistribution rights require confirmation.",
    "AI-generated code requires human review and validation."
]

report = (
    "AI-INFUSED CUSTOMER ORDER ANALYSIS\n\n"
    + "\n".join(insights)
    + "\n\nBUSINESS RECOMMENDATIONS\n"
    + "\n".join(recommendations)
    + "\n\nLIMITATIONS\n"
    + "\n".join(limitations)
)

(OUTPUT / "Business_Insights.txt").write_text(
    report,
    encoding="utf-8"
)

# ==========================================
# 22. AI DEVELOPMENT DOCUMENTATION
# ==========================================

ai_documentation = """
AI-INFUSED DEVELOPMENT RECORD

AI tool: ChatGPT
Execution environment: Spyder

DEVELOPMENT SEQUENCE

1. Selected an existing customer order dataset.
2. Generated preliminary inspection code.
3. Inspected dataset structure and duplicate records.
4. Reviewed quantity and unit price ranges.
5. Generated the complete analytical workflow.
6. Executed automated cleaning and validation.
7. Compared raw and cleaned aggregation methods.
8. Verified results using an alternative calculation.

AI REVIEW AND CORRECTION

The preliminary inspection identified five exact
duplicate rows.

A deliberately tested raw aggregation method
demonstrates the risk of reporting order values
without cleaning the dataset.

The corrected analytical approach removes exact
duplicates before calculating performance metrics.

This comparison is a controlled methodological
test, not evidence of an actual AI-generated error.

Any actual AI errors encountered during execution
must be documented separately with their corrections.

The script avoids treating all order values as
recognised revenue.

PROMPT DOCUMENTATION

The actual user prompts and AI responses should
be recorded in chronological order in the README
or accompanying prompt log.

TIME COMPARISON

Automated script execution time is measured.

Total AI-assisted development time must be recorded
separately using actual elapsed development time.

Manual development time must be measured or clearly
identified as an estimate.

No unverified time-saving claim is made.
"""

(OUTPUT / "AI_Development_Documentation.txt").write_text(
    ai_documentation,
    encoding="utf-8"
)

# ==========================================
# 23. EXECUTION TIME
# ==========================================

elapsed = perf_counter() - start_time

timing_report = pd.DataFrame({
    "Metric": [
        "Automated Script Execution Seconds"
    ],
    "Value": [round(elapsed, 2)]
})

timing_report.to_csv(
    OUTPUT / "Execution_Time.csv",
    index=False
)

# ==========================================
# 24. FINAL RESULTS
# ==========================================

print("\nFINAL KPI SUMMARY")
print(kpi_summary.round(2).to_string(index=False))

print("\nFINAL BUSINESS INSIGHTS")
print("\n".join(insights))

print("\nALL NUMERICAL VALIDATION TESTS PASSED")

print(f"Script execution time: {elapsed:.2f} seconds")

print("\nAll analytical outputs saved to:")
print(OUTPUT)

print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY")
