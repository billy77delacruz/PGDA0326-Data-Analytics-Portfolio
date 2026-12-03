"""
Hotel Booking and Cancellation Data Modelling Analysis
Data Analysis with Python - Project 4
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

OUTPUT = BASE / "Python_Hotel_Modelling_Results"
OUTPUT.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD THREE SOURCE TABLES
# ==========================================

bookings = pd.read_csv(BASE / "Fact_Bookings.csv")
hotels = pd.read_csv(BASE / "Dim_Hotel.csv")
dates = pd.read_csv(BASE / "Dim_Date.csv")

print("=" * 65)
print("HOTEL BOOKING DATA MODELLING ANALYSIS")
print("=" * 65)

tables = {
    "Fact_Bookings": bookings,
    "Dim_Hotel": hotels,
    "Dim_Date": dates
}

original_count = len(bookings)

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

duplicates_removed = int(
    bookings.duplicated().sum()
)

bookings = bookings.drop_duplicates().copy()
hotels = hotels.drop_duplicates().copy()
dates = dates.drop_duplicates().copy()

for table, columns in [
    (bookings, ["Booking_ID", "Hotel_ID",
                "Room_Type", "Channel", "Status"]),
    (hotels, ["Hotel_ID", "Hotel_Name",
              "City", "Hotel_Type"])
]:

    for column in columns:

        table[column] = (
            table[column]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
        )

for column in ["Booking_Date", "Checkin_Date"]:

    bookings[column] = pd.to_datetime(
        bookings[column],
        errors="coerce"
    ).dt.normalize()

dates["Date"] = pd.to_datetime(
    dates["Date"],
    errors="coerce"
).dt.normalize()

for column in ["Nights", "Rooms", "Rate_Per_Night"]:

    bookings[column] = pd.to_numeric(
        bookings[column],
        errors="coerce"
    ).replace([np.inf, -np.inf], np.nan)

bookings["Status"] = (
    bookings["Status"]
    .str.lower()
    .str.replace("canceled", "cancelled")
    .str.strip()
)

invalid = (
    bookings["Booking_ID"].isna()
    | bookings["Hotel_ID"].isna()
    | bookings["Booking_Date"].isna()
    | bookings["Status"].isna()
    | bookings["Nights"].isna()
    | bookings["Rooms"].isna()
    | bookings["Rate_Per_Night"].isna()
    | (bookings["Nights"] <= 0)
    | (bookings["Rooms"] <= 0)
    | (bookings["Rate_Per_Night"] < 0)
)

rejected = bookings.loc[invalid].copy()
bookings = bookings.loc[~invalid].copy()

rejected.to_csv(
    OUTPUT / "Rejected_Records.csv",
    index=False
)

assert not bookings.empty
# Extend calendar to cover all booking dates
full_dates = pd.date_range(
    start=min(dates["Date"].min(), bookings["Booking_Date"].min()),
    end=max(dates["Date"].max(), bookings["Booking_Date"].max()),
    freq="D"
)

missing_dates = full_dates.difference(dates["Date"])

extra_dates = pd.DataFrame({"Date": missing_dates})
extra_dates["Year"] = extra_dates["Date"].dt.year
extra_dates["Month_Num"] = extra_dates["Date"].dt.month
extra_dates["Month_Name"] = extra_dates["Date"].dt.strftime("%b")
extra_dates["Quarter"] = "Q" + extra_dates["Date"].dt.quarter.astype(str)
extra_dates["Weekday"] = extra_dates["Date"].dt.strftime("%a")
extra_dates["Is_Weekend"] = np.where(
    extra_dates["Date"].dt.dayofweek >= 5,
    "Weekend",
    "Weekday"
)

dates = pd.concat([dates, extra_dates], ignore_index=True)
dates = dates.sort_values("Date").reset_index(drop=True)

assert bookings["Booking_Date"].isin(dates["Date"]).all()

print("Calendar dates added:", len(extra_dates))
print("Extended calendar records:", len(dates))

dates.to_csv(OUTPUT / "Extended_Dim_Date.csv", index=False)


# ==========================================
# 6. PRIMARY KEY VALIDATION
# ==========================================

assert bookings["Booking_ID"].is_unique, (
    "Booking_ID is not unique."
)

assert hotels["Hotel_ID"].notna().all()
assert hotels["Hotel_ID"].is_unique

assert dates["Date"].notna().all()
assert dates["Date"].is_unique

print("\nPRIMARY KEY VALIDATION PASSED")

# ==========================================
# 7. RELATIONSHIP VALIDATION
# ==========================================

hotel_matches = bookings["Hotel_ID"].isin(
    hotels["Hotel_ID"]
)

date_matches = bookings["Booking_Date"].isin(
    dates["Date"]
)

relationship_report = pd.DataFrame({
    "Relationship": [
        "Fact_Bookings.Hotel_ID -> Dim_Hotel.Hotel_ID",
        "Fact_Bookings.Booking_Date -> Dim_Date.Date"
    ],
    "Cardinality": [
        "Many-to-One",
        "Many-to-One"
    ],
    "Matched_Records": [
        hotel_matches.sum(),
        date_matches.sum()
    ],
    "Unmatched_Records": [
        (~hotel_matches).sum(),
        (~date_matches).sum()
    ]
})

print("\nRELATIONSHIP VALIDATION")
print(relationship_report.to_string(index=False))

relationship_report.to_csv(
    OUTPUT / "Relationship_Validation.csv",
    index=False
)

# ==========================================
# 8. BUILD THE MULTI-TABLE DATA MODEL
# ==========================================

model = bookings.merge(
    hotels,
    on="Hotel_ID",
    how="left",
    validate="many_to_one",
    indicator="Hotel_Match"
)

model = model.merge(
    dates,
    left_on="Booking_Date",
    right_on="Date",
    how="left",
    validate="many_to_one",
    indicator="Date_Match"
)

assert len(model) == len(bookings)

print("\nDATA MODEL CREATED SUCCESSFULLY")
print("Fact records:", len(bookings))
print("Merged records:", len(model))
print("Merged columns:", len(model.columns))

# Preserve unmatched bookings and report them.

unmatched = model.loc[
    model["Hotel_Match"].ne("both")
    | model["Date_Match"].ne("both")
]

unmatched.to_csv(
    OUTPUT / "Unmatched_Relationship_Records.csv",
    index=False
)

# ==========================================
# 9. FEATURE ENGINEERING
# ==========================================

model["Cancelled_Flag"] = (
    model["Status"] == "cancelled"
).astype(int)

model["Room_Nights"] = (
    model["Rooms"] * model["Nights"]
)

model["Booking_Value"] = (
    model["Room_Nights"]
    * model["Rate_Per_Night"]
)

model["Cancelled_Booking_Value"] = (
    model["Booking_Value"]
    * model["Cancelled_Flag"]
)

model["Non_Cancelled_Booking_Value"] = (
    model["Booking_Value"]
    * (1 - model["Cancelled_Flag"])
)

model["Lead_Time_Days"] = (
    model["Checkin_Date"]
    - model["Booking_Date"]
).dt.days

model["Lead_Time_Days"] = (
    model["Lead_Time_Days"].where(
        model["Lead_Time_Days"] >= 0
    )
)

model["Booking_Month"] = (
    model["Booking_Date"]
    .dt.to_period("M")
    .astype(str)
)

# ==========================================
# 10. KEY PERFORMANCE INDICATORS
# ==========================================

total_bookings = len(model)

cancelled = int(
    model["Cancelled_Flag"].sum()
)

non_cancelled = total_bookings - cancelled

cancellation_rate = (
    cancelled / total_bookings * 100
)

total_booking_value = (
    model["Booking_Value"].sum()
)

cancelled_value = (
    model["Cancelled_Booking_Value"].sum()
)

non_cancelled_value = (
    model["Non_Cancelled_Booking_Value"].sum()
)

kpi_summary = pd.DataFrame({
    "Metric": [
        "Original Booking Records",
        "Valid Booking Records",
        "Duplicates Removed",
        "Rejected Records",
        "Hotels in Dimension",
        "Calendar Records",
        "Cancelled Bookings",
        "Non-Cancelled Bookings",
        "Cancellation Rate (%)",
        "Total Booking Value",
        "Cancelled Booking Value",
        "Non-Cancelled Booking Value",
        "Total Booked Room Nights",
        "Average Booking Value",
        "Average Lead Time Days",
        "Unmatched Hotel Records",
        "Unmatched Date Records"
    ],
    "Value": [
        original_count,
        total_bookings,
        duplicates_removed,
        len(rejected),
        len(hotels),
        len(dates),
        cancelled,
        non_cancelled,
        cancellation_rate,
        total_booking_value,
        cancelled_value,
        non_cancelled_value,
        model["Room_Nights"].sum(),
        model["Booking_Value"].mean(),
        model["Lead_Time_Days"].mean(),
        (~hotel_matches).sum(),
        (~date_matches).sum()
    ]
})

print("\nKEY PERFORMANCE INDICATORS")
print(kpi_summary.round(2).to_string(index=False))

kpi_summary.to_csv(
    OUTPUT / "KPI_Summary.csv",
    index=False
)

# ==========================================
# 11. BOOKING STATUS ANALYSIS
# ==========================================

status_summary = (
    model["Status"]
    .value_counts(dropna=False)
    .rename("Bookings")
    .to_frame()
)

status_summary["Percentage"] = (
    status_summary["Bookings"]
    / total_bookings * 100
)

print("\nBOOKING STATUS DISTRIBUTION")
print(status_summary.round(2))

status_summary.to_csv(
    OUTPUT / "Booking_Status_Summary.csv"
)

# ==========================================
# 12. MULTI-TABLE SEGMENT ANALYSIS
# ==========================================

def segment_summary(column):

    group = model[column].astype("string")
    group = group.fillna("Unknown")

    result = model.groupby(group).agg(
        Bookings=("Booking_ID", "size"),
        Cancelled=("Cancelled_Flag", "sum"),
        Booking_Value=("Booking_Value", "sum"),
        Cancelled_Value=(
            "Cancelled_Booking_Value", "sum"
        ),
        Non_Cancelled_Value=(
            "Non_Cancelled_Booking_Value", "sum"
        ),
        Room_Nights=("Room_Nights", "sum"),
        Average_Lead_Time=(
            "Lead_Time_Days", "mean"
        )
    )

    result["Non_Cancelled"] = (
        result["Bookings"] - result["Cancelled"]
    )

    result["Cancellation_Rate_Pct"] = (
        result["Cancelled"]
        / result["Bookings"] * 100
    )

    return result


hotel_summary = segment_summary("Hotel_Name")
city_summary = segment_summary("City")
type_summary = segment_summary("Hotel_Type")
room_summary = segment_summary("Room_Type")
channel_summary = segment_summary("Channel")
month_summary = segment_summary("Booking_Month")
weekend_summary = segment_summary("Is_Weekend")
quarter_summary = segment_summary("Quarter")
weekday_summary = segment_summary("Weekday")

summaries = {
    "Hotel_Performance": hotel_summary,
    "City_Performance": city_summary,
    "Hotel_Type_Performance": type_summary,
    "Room_Type_Performance": room_summary,
    "Channel_Performance": channel_summary,
    "Monthly_Performance": month_summary,
    "Weekend_Performance": weekend_summary,
    "Quarterly_Performance": quarter_summary,
    "Weekday_Performance": weekday_summary
}

for name, summary in summaries.items():

    print("\n" + name.upper())
    print(summary.round(2))

    summary.to_csv(
        OUTPUT / f"{name}.csv"
    )

# ==========================================
# 13. LEAD TIME ANALYSIS
# ==========================================

model["Lead_Time_Group"] = pd.cut(
    model["Lead_Time_Days"],
    bins=[-1, 7, 14, 30, 60, np.inf],
    labels=[
        "0-7 days",
        "8-14 days",
        "15-30 days",
        "31-60 days",
        "Over 60 days"
    ]
)

lead_summary = segment_summary(
    "Lead_Time_Group"
)

lead_summary.to_csv(
    OUTPUT / "Lead_Time_Performance.csv"
)

summaries["Lead_Time_Performance"] = lead_summary

# ==========================================
# 14. DESCRIPTIVE STATISTICS
# ==========================================

numeric_columns = [
    "Nights",
    "Rooms",
    "Rate_Per_Night",
    "Room_Nights",
    "Booking_Value",
    "Lead_Time_Days",
    "Cancelled_Flag"
]

statistics = model[numeric_columns].describe()

statistics.to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

correlation = model[numeric_columns].corr()

correlation.to_csv(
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


# Chart 1: Booking status

plt.figure(figsize=(9, 6))

status_summary["Bookings"].plot(
    kind="bar",
    color="#2563EB"
)

plt.title("Hotel Booking Status Distribution")
plt.ylabel("Number of Bookings")
plt.xlabel("Booking Status")
plt.xticks(rotation=20)

save_chart("01_Booking_Status.png")


# Chart 2: Bookings by hotel

plt.figure(figsize=(10, 6))

hotel_summary["Bookings"].sort_values().plot(
    kind="barh",
    color="#2563EB"
)

plt.title("Total Bookings by Hotel")
plt.xlabel("Number of Bookings")

save_chart("02_Bookings_by_Hotel.png")


# Chart 3: Cancellation rate by hotel

plt.figure(figsize=(10, 6))

hotel_summary[
    "Cancellation_Rate_Pct"
].sort_values().plot(
    kind="barh",
    color="#D97706"
)

plt.title("Cancellation Rate by Hotel")
plt.xlabel("Cancellation Rate (%)")
plt.xlim(0, 100)

save_chart("03_Cancellation_by_Hotel.png")


# Chart 4: Booking value by city

plt.figure(figsize=(10, 6))

city_summary["Booking_Value"].sort_values().plot(
    kind="barh",
    color="#0D9488"
)

plt.title("Total Booking Value by City")
plt.xlabel("Booking Value")

save_chart("04_Booking_Value_by_City.png")


# Chart 5: Monthly booking trends

plt.figure(figsize=(11, 6))

month_summary[
    ["Bookings", "Cancelled"]
].plot(
    ax=plt.gca(),
    marker="o"
)

plt.title("Monthly Booking and Cancellation Trends")
plt.ylabel("Number of Bookings")
plt.xlabel("Booking Month")
plt.grid(alpha=0.25)
plt.xticks(rotation=30)

save_chart("05_Monthly_Booking_Trends.png")


# Chart 6: Booking channel performance

plt.figure(figsize=(10, 6))

channel_summary[
    "Cancellation_Rate_Pct"
].sort_values().plot(
    kind="bar",
    color="#D97706"
)

plt.title("Cancellation Rate by Booking Channel")
plt.ylabel("Cancellation Rate (%)")
plt.ylim(0, 100)
plt.xticks(rotation=25)

save_chart("06_Channel_Cancellation_Rate.png")


# Chart 7: Room type performance

plt.figure(figsize=(10, 6))

room_summary["Booking_Value"].sort_values().plot(
    kind="barh",
    color="#0D9488"
)

plt.title("Booking Value by Room Type")
plt.xlabel("Booking Value")

save_chart("07_Room_Type_Performance.png")


# Chart 8: Lead time and cancellation

plt.figure(figsize=(10, 6))

lead_summary["Cancellation_Rate_Pct"].plot(
    kind="bar",
    color="#2563EB"
)

plt.title("Cancellation Rate by Booking Lead Time")
plt.ylabel("Cancellation Rate (%)")
plt.ylim(0, 100)
plt.xticks(rotation=25)

save_chart("08_Lead_Time_Cancellation.png")


# Chart 9: Weekday and weekend comparison

plt.figure(figsize=(9, 6))

weekend_summary["Bookings"].plot(
    kind="bar",
    color="#0D9488"
)

plt.title("Bookings by Calendar Day Type")
plt.ylabel("Number of Bookings")
plt.xticks(rotation=0)

save_chart("09_Weekday_Weekend_Bookings.png")


# Chart 10: Booking value composition

plt.figure(figsize=(10, 6))

hotel_summary[
    ["Non_Cancelled_Value", "Cancelled_Value"]
].plot(
    kind="barh",
    stacked=True,
    ax=plt.gca(),
    color=["#0D9488", "#94A3B8"]
)

plt.title("Booking Value Composition by Hotel")
plt.xlabel("Booking Value")

save_chart("10_Hotel_Booking_Value.png")

# ==========================================
# 16. BUSINESS INSIGHTS
# ==========================================

best_hotel = hotel_summary[
    "Bookings"
].idxmax()

highest_value_city = city_summary[
    "Booking_Value"
].idxmax()

highest_cancel_channel = channel_summary[
    "Cancellation_Rate_Pct"
].idxmax()

highest_cancel_hotel = hotel_summary[
    "Cancellation_Rate_Pct"
].idxmax()

best_month = month_summary[
    "Bookings"
].idxmax()

insights = [
    f"Valid bookings: {total_bookings:,}",
    f"Cancelled bookings: {cancelled:,}",
    f"Non-cancelled bookings: {non_cancelled:,}",
    f"Cancellation rate: {cancellation_rate:.2f}%",
    f"Total booking value: {total_booking_value:,.2f}",
    f"Cancelled booking value: {cancelled_value:,.2f}",
    f"Non-cancelled booking value: "
    f"{non_cancelled_value:,.2f}",
    f"Highest booking volume hotel: {best_hotel}",
    f"Highest booking value city: {highest_value_city}",
    f"Highest cancellation rate channel: "
    f"{highest_cancel_channel}",
    f"Highest cancellation rate hotel: "
    f"{highest_cancel_hotel}",
    f"Highest booking volume month: {best_month}",
    f"Unmatched hotel records: {(~hotel_matches).sum()}",
    f"Unmatched date records: {(~date_matches).sum()}"
]

# ==========================================
# 17. BUSINESS RECOMMENDATIONS
# ==========================================

recommendations = [
    "Investigate cancellation patterns by hotel.",
    "Review booking channels with high cancellation rates.",
    "Consider segment sizes before ranking performance.",
    "Monitor booking demand by month.",
    "Evaluate room type performance.",
    "Investigate lead time and cancellation associations.",
    "Review cancellation policies and booking conditions.",
    "Reconcile booking values with actual payment records.",
    "Resolve unmatched dimension records where possible.",
    "Do not interpret correlation as causation."
]

# ==========================================
# 18. NUMERICAL VALIDATION
# ==========================================

assert original_count == (
    total_bookings
    + duplicates_removed
    + len(rejected)
)

assert len(model) == len(bookings)

assert model["Booking_ID"].is_unique

assert cancelled + non_cancelled == total_bookings

assert 0 <= cancellation_rate <= 100

assert np.isclose(
    total_booking_value,
    cancelled_value + non_cancelled_value
)

assert status_summary["Bookings"].sum() == total_bookings

assert np.isclose(
    status_summary["Percentage"].sum(),
    100
)

assert (
    model["Hotel_Match"].eq("both").sum()
    == hotel_matches.sum()
)

assert (
    model["Date_Match"].eq("both").sum()
    == date_matches.sum()
)

for name, summary in summaries.items():

    assert summary["Bookings"].sum() == total_bookings

    assert summary["Cancelled"].sum() == cancelled

    assert np.isclose(
        summary["Booking_Value"].sum(),
        total_booking_value
    )

    assert summary[
        "Cancellation_Rate_Pct"
    ].between(0, 100).all()

    print("Validation passed:", name)

print("\n" + "=" * 65)
print("ALL NUMERICAL RECONCILIATION TESTS PASSED")
print("=" * 65)

if hotel_matches.all() and date_matches.all():

    relationship_status = (
        "ALL DIMENSION RELATIONSHIPS MATCHED"
    )

else:

    relationship_status = (
        "WARNING: UNMATCHED DIMENSION RECORDS EXIST"
    )

print(relationship_status)

# ==========================================
# 19. EXPORT DATA MODEL
# ==========================================

model.to_csv(
    OUTPUT / "Integrated_Hotel_Data_Model.csv",
    index=False
)

# ==========================================
# 20. EXPORT MODEL DOCUMENTATION
# ==========================================

model_description = """
HOTEL BOOKING DATA MODEL

FACT TABLE
Fact_Bookings
Grain: One record per Booking_ID

DIMENSION TABLE 1
Dim_Hotel
Primary key: Hotel_ID

DIMENSION TABLE 2
Dim_Date
Primary key: Date

RELATIONSHIPS

Dim_Hotel.Hotel_ID
    1 ---- Many
Fact_Bookings.Hotel_ID

Dim_Date.Date
    1 ---- Many
Fact_Bookings.Booking_Date

Join method: Left join
Cardinality validation: Many-to-one

The primary calendar relationship uses Booking_Date.
Checkin_Date is used for lead time calculations.

Unmatched dimension records are retained and reported.
"""

(OUTPUT / "Data_Model_Documentation.txt").write_text(
    model_description,
    encoding="utf-8"
)

# ==========================================
# 21. EXPORT BUSINESS REPORT
# ==========================================

limitations = [
    "Booking value is calculated as rooms multiplied "
    "by nights multiplied by rate per night.",
    "Booking value is not confirmed realised revenue.",
    "Cancelled booking value is not necessarily lost revenue.",
    "Non-cancelled bookings are not necessarily completed stays.",
    "Currency has not been independently confirmed.",
    "Cancellation classification uses the normalised "
    "status label 'cancelled'.",
    "Calendar analysis uses booking dates, not stay dates.",
    "Occupancy rates require actual occupied room nights "
    "and available room nights by stay date.",
    "Dataset provenance requires confirmation.",
    "Correlation does not establish causation."
]

report = (
    "HOTEL BOOKING DATA MODELLING ANALYSIS\n\n"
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
# 22. FINAL RESULTS
# ==========================================

print("\nFINAL KPI SUMMARY")
print(kpi_summary.round(2).to_string(index=False))

print("\nFINAL BUSINESS INSIGHTS")
print("\n".join(insights))

print("\nBOOKING STATUS DISTRIBUTION")
print(status_summary.round(2))

print("\nRELATIONSHIP STATUS")
print(relationship_status)

print("\nAll analytical outputs saved to:")
print(OUTPUT)

print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY")
