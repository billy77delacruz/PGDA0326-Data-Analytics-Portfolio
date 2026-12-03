"""
Airline Passenger Satisfaction Analysis
Data Analysis with Python - Project 3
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
pd.set_option("display.width", 140)

# ==========================================
# 2. FILE LOCATIONS
# ==========================================

BASE = Path(__file__).resolve().parent

DATA_NAME = "airline_passenger_satisfaction.csv"

DATA_FILE = BASE / DATA_NAME

if not DATA_FILE.exists():
    files = sorted(
        (Path.home() / "Downloads").rglob(DATA_NAME)
    )

    if not files:
        raise FileNotFoundError(DATA_NAME)

    DATA_FILE = files[0]

OUTPUT = BASE / "Python_Airline_Analysis_Results"
OUTPUT.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD DATASET
# ==========================================

raw = pd.read_csv(DATA_FILE)
df = raw.copy()

print("=" * 65)
print("AIRLINE PASSENGER SATISFACTION ANALYSIS")
print("=" * 65)

print("\nDataset location:", DATA_FILE)
print("Original records:", len(raw))
print("Original columns:", len(raw.columns))

# ==========================================
# 4. DATA QUALITY ASSESSMENT
# ==========================================

quality = pd.DataFrame({
    "Data_Type": df.dtypes.astype(str),
    "Missing_Values": df.isna().sum(),
    "Unique_Values": df.nunique()
})

print("\nDATA QUALITY ASSESSMENT")
print(quality)

quality.to_csv(
    OUTPUT / "Data_Quality_Report.csv"
)

duplicates = int(df.duplicated().sum())

print("\nExact duplicate records:", duplicates)

# ==========================================
# 5. DATA CLEANING
# ==========================================

df.columns = df.columns.str.strip()

df = df.drop_duplicates().copy()

required = [
    "ID", "Age", "Customer Type",
    "Type of Travel", "Class",
    "Flight Distance", "Departure Delay",
    "Arrival Delay", "Satisfaction"
]

assert set(required).issubset(df.columns)

service_columns = [
    "Departure and Arrival Time Convenience",
    "Ease of Online Booking",
    "Check-in Service",
    "Online Boarding",
    "Gate Location",
    "On-board Service",
    "Seat Comfort",
    "Leg Room Service",
    "Cleanliness",
    "Food and Drink",
    "In-flight Service",
    "In-flight Wifi Service",
    "In-flight Entertainment",
    "Baggage Handling"
]

assert set(service_columns).issubset(df.columns)

numeric_columns = [
    "Age",
    "Flight Distance",
    "Departure Delay",
    "Arrival Delay"
] + service_columns

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

    df[column] = df[column].replace(
        [np.inf, -np.inf], np.nan
    )

for column in [
    "Customer Type", "Type of Travel", "Class"
]:
    df[column] = (
        df[column].astype("string").str.strip()
    )

    df[column] = df[column].replace("", pd.NA)

df["Satisfaction"] = (
    df["Satisfaction"]
    .astype("string")
    .str.strip()
    .str.lower()
)

labels = {
    "satisfied": "Satisfied",
    "neutral or dissatisfied":
        "Neutral or Dissatisfied",
    "neutral or dissatisfaction":
        "Neutral or Dissatisfied"
}

df["Satisfaction"] = df["Satisfaction"].map(labels)

invalid = (
    df["Satisfaction"].isna()
    | df["ID"].isna()
)

rejected = df.loc[invalid].copy()
df = df.loc[~invalid].copy()

assert not df.empty

# Preserve missing delay values rather than
# removing otherwise valid passenger records.

for column in [
    "Age", "Flight Distance",
    "Departure Delay", "Arrival Delay"
]:
    df[column] = df[column].where(
        df[column] >= 0
    )

# Service ratings use a 0-5 scale.
# Zero ratings are retained but also reported.

for column in service_columns:
    df[column] = df[column].where(
        df[column].between(0, 5)
    )

print("\nDATA CLEANING RESULTS")
print("Original records:", len(raw))
print("Duplicates removed:", duplicates)
print("Rejected records:", len(rejected))
print("Valid records:", len(df))

print("\nMissing values after cleaning:")
print(df.isna().sum())

rejected.to_csv(
    OUTPUT / "Rejected_Records.csv",
    index=False
)

# ==========================================
# 6. FEATURE ENGINEERING
# ==========================================

df["Satisfied_Flag"] = (
    df["Satisfaction"] == "Satisfied"
).astype(int)

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 18, 30, 45, 60, np.inf],
    labels=[
        "18 and under",
        "19-30",
        "31-45",
        "46-60",
        "Over 60"
    ],
    include_lowest=True
)

df["Departure_Delay_Group"] = pd.cut(
    df["Departure Delay"],
    bins=[-1, 0, 15, 30, 60, np.inf],
    labels=[
        "No delay",
        "1-15 minutes",
        "16-30 minutes",
        "31-60 minutes",
        "Over 60 minutes"
    ]
)

# ==========================================
# 7. KEY PERFORMANCE INDICATORS
# ==========================================

total_passengers = len(df)

satisfied = int(df["Satisfied_Flag"].sum())

dissatisfied = total_passengers - satisfied

satisfaction_rate = (
    satisfied / total_passengers * 100
)

average_departure_delay = (
    df["Departure Delay"].mean()
)

average_arrival_delay = (
    df["Arrival Delay"].mean()
)

average_age = df["Age"].mean()

average_distance = df["Flight Distance"].mean()

kpi_summary = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Valid Records",
        "Duplicates Removed",
        "Rejected Records",
        "Satisfied Passengers",
        "Neutral or Dissatisfied",
        "Satisfaction Rate (%)",
        "Average Passenger Age",
        "Average Flight Distance",
        "Average Departure Delay",
        "Average Arrival Delay",
        "Missing Arrival Delay Records"
    ],
    "Value": [
        len(raw),
        total_passengers,
        duplicates,
        len(rejected),
        satisfied,
        dissatisfied,
        satisfaction_rate,
        average_age,
        average_distance,
        average_departure_delay,
        average_arrival_delay,
        df["Arrival Delay"].isna().sum()
    ]
})

print("\nKEY PERFORMANCE INDICATORS")
print(kpi_summary.round(2).to_string(index=False))

kpi_summary.to_csv(
    OUTPUT / "KPI_Summary.csv",
    index=False
)

# ==========================================
# 8. SATISFACTION DISTRIBUTION
# ==========================================

satisfaction_summary = (
    df["Satisfaction"]
    .value_counts()
    .rename("Passengers")
    .to_frame()
)

satisfaction_summary["Percentage"] = (
    satisfaction_summary["Passengers"]
    / total_passengers * 100
)

print("\nSATISFACTION DISTRIBUTION")
print(satisfaction_summary.round(2))

satisfaction_summary.to_csv(
    OUTPUT / "Satisfaction_Summary.csv"
)

# ==========================================
# 9. PASSENGER SEGMENT ANALYSIS
# ==========================================

def segment_summary(column):

    result = df.groupby(
        column,
        observed=True,
        dropna=False
    ).agg(
        Passengers=("Satisfied_Flag", "size"),
        Satisfied=("Satisfied_Flag", "sum"),
        Average_Departure_Delay=(
            "Departure Delay", "mean"
        ),
        Average_Arrival_Delay=(
            "Arrival Delay", "mean"
        )
    )

    result["Neutral_or_Dissatisfied"] = (
        result["Passengers"] - result["Satisfied"]
    )

    result["Satisfaction_Rate_Pct"] = (
        result["Satisfied"]
        / result["Passengers"] * 100
    )

    return result


class_summary = segment_summary("Class")

customer_summary = segment_summary("Customer Type")

travel_summary = segment_summary("Type of Travel")

age_summary = segment_summary("Age_Group")

delay_summary = segment_summary(
    "Departure_Delay_Group"
)

summaries = {
    "Class_Performance": class_summary,
    "Customer_Type_Performance": customer_summary,
    "Travel_Type_Performance": travel_summary,
    "Age_Group_Performance": age_summary,
    "Delay_Performance": delay_summary
}

for name, summary in summaries.items():

    print("\n" + name.upper())
    print(summary.round(2))

    summary.to_csv(
        OUTPUT / f"{name}.csv"
    )

# ==========================================
# 10. SERVICE QUALITY ANALYSIS
# ==========================================

service_summary = pd.DataFrame({
    "Average_Rating":
        df[service_columns].mean(),

    "Satisfied_Average":
        df.loc[
            df["Satisfied_Flag"] == 1,
            service_columns
        ].mean(),

    "Dissatisfied_Average":
        df.loc[
            df["Satisfied_Flag"] == 0,
            service_columns
        ].mean(),

    "Zero_Ratings":
        df[service_columns].eq(0).sum(),

    "Valid_Ratings":
        df[service_columns].count()
})

service_summary["Rating_Gap"] = (
    service_summary["Satisfied_Average"]
    - service_summary["Dissatisfied_Average"]
)

service_summary = service_summary.sort_values(
    "Average_Rating",
    ascending=False
)

print("\nSERVICE QUALITY ANALYSIS")
print(service_summary.round(2))

service_summary.to_csv(
    OUTPUT / "Service_Quality_Analysis.csv"
)

# ==========================================
# 11. DESCRIPTIVE STATISTICS
# ==========================================

statistics = df[numeric_columns].describe()

print("\nDESCRIPTIVE STATISTICS")
print(statistics.round(2))

statistics.to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

# ==========================================
# 12. CORRELATION ANALYSIS
# ==========================================

correlation_columns = (
    numeric_columns + ["Satisfied_Flag"]
)

correlation = df[correlation_columns].corr()

satisfaction_correlations = (
    correlation["Satisfied_Flag"]
    .drop("Satisfied_Flag")
    .sort_values(ascending=False)
)

print("\nSATISFACTION CORRELATIONS")
print(satisfaction_correlations.round(4))

correlation.to_csv(
    OUTPUT / "Correlation_Matrix.csv"
)

satisfaction_correlations.to_csv(
    OUTPUT / "Satisfaction_Correlations.csv",
    header=["Correlation"]
)

# ==========================================
# 13. VISUALISATIONS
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


# Chart 1: Passenger satisfaction

plt.figure(figsize=(8, 6))

satisfaction_summary["Passengers"].plot(
    kind="pie",
    autopct="%1.2f%%",
    colors=["#2563EB", "#94A3B8"],
    startangle=90
)

plt.title("Passenger Satisfaction Distribution")
plt.ylabel("")

save_chart("01_Satisfaction_Distribution.png")


# Chart 2: Satisfaction by travel class

plt.figure(figsize=(9, 6))

class_summary["Satisfaction_Rate_Pct"].plot(
    kind="bar",
    color="#2563EB"
)

plt.title("Passenger Satisfaction by Travel Class")
plt.ylabel("Satisfaction Rate (%)")
plt.xlabel("Travel Class")
plt.ylim(0, 100)
plt.xticks(rotation=0)

save_chart("02_Satisfaction_by_Class.png")


# Chart 3: Satisfaction by customer type

plt.figure(figsize=(9, 6))

customer_summary["Satisfaction_Rate_Pct"].plot(
    kind="bar",
    color="#0D9488"
)

plt.title("Satisfaction by Customer Type")
plt.ylabel("Satisfaction Rate (%)")
plt.xlabel("Customer Type")
plt.ylim(0, 100)
plt.xticks(rotation=15)

save_chart("03_Satisfaction_by_Customer_Type.png")


# Chart 4: Satisfaction by travel type

plt.figure(figsize=(9, 6))

travel_summary["Satisfaction_Rate_Pct"].plot(
    kind="bar",
    color="#2563EB"
)

plt.title("Satisfaction by Type of Travel")
plt.ylabel("Satisfaction Rate (%)")
plt.xlabel("Type of Travel")
plt.ylim(0, 100)
plt.xticks(rotation=15)

save_chart("04_Satisfaction_by_Travel_Type.png")


# Chart 5: Satisfaction by age group

plt.figure(figsize=(10, 6))

age_summary["Satisfaction_Rate_Pct"].plot(
    kind="bar",
    color="#0D9488"
)

plt.title("Passenger Satisfaction by Age Group")
plt.ylabel("Satisfaction Rate (%)")
plt.xlabel("Age Group")
plt.ylim(0, 100)
plt.xticks(rotation=20)

save_chart("05_Satisfaction_by_Age_Group.png")


# Chart 6: Average service ratings

plt.figure(figsize=(11, 8))

service_summary["Average_Rating"].sort_values().plot(
    kind="barh",
    color="#2563EB"
)

plt.title("Average Airline Service Ratings")
plt.xlabel("Average Rating")
plt.xlim(0, 5)

save_chart("06_Service_Quality_Ratings.png")


# Chart 7: Delay and satisfaction

plt.figure(figsize=(11, 6))

delay_summary["Satisfaction_Rate_Pct"].plot(
    kind="bar",
    color="#D97706"
)

plt.title("Satisfaction by Departure Delay Group")
plt.ylabel("Satisfaction Rate (%)")
plt.xlabel("Departure Delay")
plt.ylim(0, 100)
plt.xticks(rotation=25, ha="right")

save_chart("07_Delay_and_Satisfaction.png")


# Chart 8: Service rating differences

service_summary[
    ["Satisfied_Average", "Dissatisfied_Average"]
].plot(
    kind="barh",
    figsize=(12, 9),
    color=["#059669", "#94A3B8"]
)

plt.title("Service Ratings by Satisfaction Status")
plt.xlabel("Average Service Rating")
plt.xlim(0, 5)

save_chart("08_Service_Rating_Comparison.png")

# ==========================================
# 14. BUSINESS INSIGHTS
# ==========================================

best_class = class_summary[
    "Satisfaction_Rate_Pct"
].idxmax()

best_service = service_summary[
    "Average_Rating"
].idxmax()

lowest_service = service_summary[
    "Average_Rating"
].idxmin()

largest_gap = service_summary[
    "Rating_Gap"
].idxmax()

strongest_service_correlation = (
    satisfaction_correlations
    .loc[service_columns]
    .abs()
    .idxmax()
)

insights = [
    f"Valid passengers: {total_passengers:,}",
    f"Satisfied passengers: {satisfied:,}",
    f"Neutral or dissatisfied: {dissatisfied:,}",
    f"Satisfaction rate: {satisfaction_rate:.2f}%",
    f"Average departure delay: "
    f"{average_departure_delay:.2f} minutes",
    f"Average arrival delay: "
    f"{average_arrival_delay:.2f} minutes",
    f"Highest satisfaction class: {best_class}",
    f"Highest rated service: {best_service}",
    f"Lowest rated service: {lowest_service}",
    f"Largest service rating gap: {largest_gap}",
    f"Strongest absolute service correlation: "
    f"{strongest_service_correlation}"
]

print("\nKEY BUSINESS INSIGHTS")

for insight in insights:
    print("-", insight)

# ==========================================
# 15. BUSINESS RECOMMENDATIONS
# ==========================================

recommendations = [
    f"Investigate improvements to {lowest_service}.",
    f"Review the satisfaction gap for {largest_gap}.",
    "Compare service quality across travel classes.",
    "Monitor departure and arrival delays.",
    "Improve the passenger experience through "
    "targeted service investments.",
    "Consider customer segment sizes when "
    "prioritising improvements.",
    "Investigate zero service ratings before "
    "interpreting them as poor service.",
    "Do not interpret correlation as causation."
]

print("\nBUSINESS RECOMMENDATIONS")

for recommendation in recommendations:
    print("-", recommendation)

# ==========================================
# 16. NUMERICAL VALIDATION
# ==========================================

assert (
    len(raw)
    == total_passengers + duplicates + len(rejected)
)

assert satisfied + dissatisfied == total_passengers

assert np.isclose(
    satisfaction_summary["Percentage"].sum(),
    100
)

assert (
    satisfaction_summary["Passengers"].sum()
    == total_passengers
)

assert 0 <= satisfaction_rate <= 100

for name, summary in summaries.items():

    assert summary["Passengers"].sum() == total_passengers

    assert summary["Satisfied"].sum() == satisfied

    assert (
        summary["Neutral_or_Dissatisfied"].sum()
        == dissatisfied
    )

    assert summary[
        "Satisfaction_Rate_Pct"
    ].between(0, 100).all()

    print("Validation passed:", name)

print("\n" + "=" * 65)
print("ALL NUMERICAL VALIDATION TESTS PASSED")
print("=" * 65)

# ==========================================
# 17. EXPORT CLEANED DATA
# ==========================================

df.to_csv(
    OUTPUT / "Cleaned_Airline_Data.csv",
    index=False
)

# ==========================================
# 18. EXPORT BUSINESS REPORT
# ==========================================

report = (
    "AIRLINE PASSENGER SATISFACTION ANALYSIS\n\n"
    + "\n".join(insights)
    + "\n\nBUSINESS RECOMMENDATIONS\n"
    + "\n".join(recommendations)
    + "\n\nLIMITATIONS\n"
    + "Missing delay values are excluded from "
    + "delay averages, not passenger totals.\n"
    + "Zero service ratings are retained because "
    + "their meaning has not been confirmed.\n"
    + "Dataset provenance and representativeness "
    + "require confirmation.\n"
    + "Correlation does not establish causation.\n"
    + "\nALL NUMERICAL VALIDATION TESTS PASSED\n"
)

(OUTPUT / "Business_Insights.txt").write_text(
    report,
    encoding="utf-8"
)

# ==========================================
# 19. FINAL RESULTS
# ==========================================

print("\nAll analytical outputs saved to:")
print(OUTPUT)

print("\nFINAL KPI SUMMARY")
print(kpi_summary.round(2).to_string(index=False))

print("\nFINAL BUSINESS INSIGHTS")
print("\n".join(insights))

print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY")
