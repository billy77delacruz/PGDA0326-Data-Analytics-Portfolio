"""
Student Academic Performance and Study Habits Analysis
Data Analysis with Python - Project 2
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

DATA_FILE = BASE / "Student Success Insights Dashboard.xlsx"

OUTPUT = BASE / "Python_Student_Analysis_Results"
OUTPUT.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD ORIGINAL STUDENT DATA
# ==========================================

raw = pd.read_excel(DATA_FILE, sheet_name="Sheet1")
df = raw.copy()

df.columns = df.columns.str.strip().str.lower()

print("=" * 65)
print("STUDENT ACADEMIC PERFORMANCE ANALYSIS")
print("=" * 65)

print("\nOriginal dataset shape:", df.shape)

print("\nMissing values:")
print(df.isna().sum())

print("\nExact duplicate records:", df.duplicated().sum())

print("\nOriginal data types:")
print(df.dtypes)

# ==========================================
# 4. DATA CLEANING
# ==========================================

required = [
    "student_id",
    "age",
    "gender",
    "study_hours_per_day",
    "social_media_hours",
    "netflix_hours",
    "part_time_job",
    "attendance_percentage",
    "sleep_hours",
    "diet_quality",
    "exercise_frequency",
    "parental_education_level",
    "internet_quality",
    "mental_health_rating",
    "extracurricular_participation",
    "exam_score"
]

assert set(required).issubset(df.columns)

df = df[required].copy()

numeric_columns = [
    "age",
    "study_hours_per_day",
    "social_media_hours",
    "netflix_hours",
    "attendance_percentage",
    "sleep_hours",
    "exercise_frequency",
    "mental_health_rating",
    "exam_score"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

    df[column] = df[column].replace(
        [np.inf, -np.inf], np.nan
    )

categorical_columns = [
    "gender",
    "part_time_job",
    "diet_quality",
    "parental_education_level",
    "internet_quality",
    "extracurricular_participation"
]

for column in categorical_columns:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
        .fillna("Unknown")
    )

df["student_id"] = (
    df["student_id"]
    .astype("string")
    .str.strip()
    .replace("", pd.NA)
)

invalid = (
    df["student_id"].isna()
    | df[numeric_columns].isna().any(axis=1)
    | ~df["exam_score"].between(0, 100)
    | ~df["attendance_percentage"].between(0, 100)
    | ~df["study_hours_per_day"].between(0, 24)
    | ~df["sleep_hours"].between(0, 24)
    | ~df["social_media_hours"].between(0, 24)
    | ~df["netflix_hours"].between(0, 24)
    | (df["age"] <= 0)
    | (df["exercise_frequency"] < 0)
)

rejected = df.loc[invalid].copy()
df = df.loc[~invalid].copy()

duplicate_mask = df.duplicated()

duplicates = df.loc[duplicate_mask].copy()
df = df.loc[~duplicate_mask].copy()

assert not df.empty, "No valid student records"

assert df["student_id"].is_unique, (
    "Conflicting duplicate student IDs require review"
)

print("\nDATA CLEANING RESULTS")
print("Original records:", len(raw))
print("Invalid records:", len(rejected))
print("Exact duplicates removed:", len(duplicates))
print("Valid student records:", len(df))

# ==========================================
# 5. FEATURE ENGINEERING
# ==========================================

df["Entertainment_Hours"] = (
    df["social_media_hours"] + df["netflix_hours"]
)

df["Study_Group"] = pd.cut(
    df["study_hours_per_day"],
    bins=[-np.inf, 2, 4, 6, np.inf],
    labels=[
        "0-2 hours",
        "Over 2-4 hours",
        "Over 4-6 hours",
        "Over 6 hours"
    ]
)

df["Attendance_Group"] = pd.cut(
    df["attendance_percentage"],
    bins=[-np.inf, 70, 85, np.inf],
    labels=[
        "70% or below",
        "Over 70-85%",
        "Over 85%"
    ]
)

df["Sleep_Group"] = pd.cut(
    df["sleep_hours"],
    bins=[-np.inf, 6, 8, np.inf],
    labels=[
        "6 hours or below",
        "Over 6-8 hours",
        "Over 8 hours"
    ]
)

# Illustrative academic score bands.
# These are not official institutional grades.

df["Performance_Band"] = pd.cut(
    df["exam_score"],
    bins=[-np.inf, 40, 60, 75, np.inf],
    labels=[
        "Below 40",
        "40 to below 60",
        "60 to below 75",
        "75 and above"
    ],
    right=False
)

# ==========================================
# 6. KEY PERFORMANCE INDICATORS
# ==========================================

total_students = len(df)
average_score = df["exam_score"].mean()
median_score = df["exam_score"].median()
highest_score = df["exam_score"].max()
lowest_score = df["exam_score"].min()

average_study = df["study_hours_per_day"].mean()
average_attendance = df["attendance_percentage"].mean()
average_sleep = df["sleep_hours"].mean()

high_performers = int(
    (df["exam_score"] >= 75).sum()
)

high_performer_rate = (
    high_performers / total_students * 100
)

kpi_summary = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Valid Students",
        "Invalid Records",
        "Duplicates Removed",
        "Average Exam Score",
        "Median Exam Score",
        "Highest Exam Score",
        "Lowest Exam Score",
        "Average Daily Study Hours",
        "Average Attendance Percentage",
        "Average Sleep Hours",
        "Students Scoring 75 or Above",
        "High Performer Percentage"
    ],
    "Value": [
        len(raw),
        total_students,
        len(rejected),
        len(duplicates),
        average_score,
        median_score,
        highest_score,
        lowest_score,
        average_study,
        average_attendance,
        average_sleep,
        high_performers,
        high_performer_rate
    ]
})

print("\nKEY PERFORMANCE INDICATORS")
print(
    kpi_summary.to_string(
        index=False,
        float_format=lambda x: f"{x:,.2f}"
    )
)

# ==========================================
# 7. DESCRIPTIVE STATISTICS
# ==========================================

statistics = df[numeric_columns].describe()

print("\nDESCRIPTIVE STATISTICS")
print(statistics.round(2))

# ==========================================
# 8. GROUPED PERFORMANCE ANALYSIS
# ==========================================

def performance_summary(column):

    result = df.groupby(
        column, observed=True
    ).agg(
        Students=("exam_score", "size"),
        Average_Exam_Score=("exam_score", "mean"),
        Median_Exam_Score=("exam_score", "median"),
        Total_Exam_Score=("exam_score", "sum"),
        Average_Study_Hours=(
            "study_hours_per_day", "mean"
        ),
        Average_Attendance=(
            "attendance_percentage", "mean"
        )
    )

    return result


group_columns = [
    "Study_Group",
    "Attendance_Group",
    "Sleep_Group",
    "part_time_job",
    "diet_quality",
    "internet_quality",
    "extracurricular_participation",
    "Performance_Band"
]

summaries = {}

for column in group_columns:

    summaries[column] = performance_summary(column)

    print("\nPERFORMANCE BY:", column)
    print(summaries[column].round(2))

# ==========================================
# 9. CORRELATION ANALYSIS
# ==========================================

correlation_columns = [
    "study_hours_per_day",
    "attendance_percentage",
    "sleep_hours",
    "social_media_hours",
    "netflix_hours",
    "Entertainment_Hours",
    "exercise_frequency",
    "mental_health_rating",
    "exam_score"
]

correlation = df[correlation_columns].corr()

exam_correlations = (
    correlation["exam_score"]
    .drop("exam_score")
    .sort_values(ascending=False)
)

print("\nCORRELATION WITH EXAM SCORE")
print(exam_correlations.round(4))

# ==========================================
# 10. VISUALISATIONS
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


# Chart 1: Exam score distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["exam_score"],
    bins=15,
    color="#2563EB",
    edgecolor="white"
)

plt.axvline(
    average_score,
    color="#DC2626",
    linestyle="--",
    label=f"Mean: {average_score:.2f}"
)

plt.title("Distribution of Student Exam Scores")
plt.xlabel("Exam Score")
plt.ylabel("Number of Students")
plt.legend()

save_chart("01_Exam_Score_Distribution.png")


# Chart 2: Study hours versus exam score

plt.figure(figsize=(10, 6))

plt.scatter(
    df["study_hours_per_day"],
    df["exam_score"],
    alpha=0.5,
    color="#2563EB"
)

plt.title("Daily Study Hours vs Exam Score")
plt.xlabel("Daily Study Hours")
plt.ylabel("Exam Score")
plt.grid(alpha=0.2)

save_chart("02_Study_Hours_vs_Exam_Score.png")


# Chart 3: Attendance versus exam score

plt.figure(figsize=(10, 6))

plt.scatter(
    df["attendance_percentage"],
    df["exam_score"],
    alpha=0.5,
    color="#059669"
)

plt.title("Attendance vs Exam Score")
plt.xlabel("Attendance Percentage")
plt.ylabel("Exam Score")
plt.grid(alpha=0.2)

save_chart("03_Attendance_vs_Exam_Score.png")


# Chart 4: Study group performance

plt.figure(figsize=(10, 6))

summaries["Study_Group"][
    "Average_Exam_Score"
].plot(
    kind="bar",
    color="#0D9488"
)

plt.title("Average Exam Score by Study Hours Group")
plt.xlabel("Daily Study Hours Group")
plt.ylabel("Average Exam Score")
plt.ylim(0, 100)
plt.xticks(rotation=20, ha="right")

save_chart("04_Study_Group_Performance.png")


# Chart 5: Part-time employment

plt.figure(figsize=(10, 6))

summaries["part_time_job"][
    "Average_Exam_Score"
].plot(
    kind="bar",
    color="#7C3AED"
)

plt.title("Average Exam Score by Part-Time Job Status")
plt.xlabel("Part-Time Job Status")
plt.ylabel("Average Exam Score")
plt.ylim(0, 100)
plt.xticks(rotation=0)

save_chart("05_Part_Time_Job_Performance.png")


# Chart 6: Sleep group performance

plt.figure(figsize=(10, 6))

summaries["Sleep_Group"][
    "Average_Exam_Score"
].plot(
    kind="bar",
    color="#0891B2"
)

plt.title("Average Exam Score by Sleep Hours Group")
plt.xlabel("Sleep Hours Group")
plt.ylabel("Average Exam Score")
plt.ylim(0, 100)
plt.xticks(rotation=20, ha="right")

save_chart("06_Sleep_Group_Performance.png")


# Chart 7: Academic performance bands

plt.figure(figsize=(10, 6))

summaries["Performance_Band"][
    "Students"
].plot(
    kind="bar",
    color="#2563EB"
)

plt.title("Student Academic Performance Bands")
plt.xlabel("Exam Score Band")
plt.ylabel("Number of Students")
plt.xticks(rotation=20, ha="right")

save_chart("07_Academic_Performance_Bands.png")


# Chart 8: Correlation heatmap

fig, ax = plt.subplots(figsize=(13, 10))

image = ax.imshow(
    correlation,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

ax.set_xticks(range(len(correlation.columns)))
ax.set_yticks(range(len(correlation.index)))

ax.set_xticklabels(
    correlation.columns,
    rotation=45,
    ha="right"
)

ax.set_yticklabels(correlation.index)

for i in range(len(correlation.index)):
    for j in range(len(correlation.columns)):

        value = correlation.iloc[i, j]

        ax.text(
            j, i,
            f"{value:.2f}",
            ha="center",
            va="center",
            fontsize=8
        )

fig.colorbar(image, ax=ax)

ax.set_title("Student Habits and Academic Correlations")

save_chart("08_Correlation_Heatmap.png")

# ==========================================
# 11. KEY ANALYTICAL FINDINGS
# ==========================================

best_study_group = summaries["Study_Group"][
    "Average_Exam_Score"
].idxmax()

best_attendance_group = summaries["Attendance_Group"][
    "Average_Exam_Score"
].idxmax()

best_sleep_group = summaries["Sleep_Group"][
    "Average_Exam_Score"
].idxmax()

study_corr = correlation.loc[
    "study_hours_per_day", "exam_score"
]

attendance_corr = correlation.loc[
    "attendance_percentage", "exam_score"
]

sleep_corr = correlation.loc[
    "sleep_hours", "exam_score"
]

entertainment_corr = correlation.loc[
    "Entertainment_Hours", "exam_score"
]

valid_correlations = exam_correlations.dropna()

if not valid_correlations.empty:

    strongest_factor = (
        valid_correlations.abs().idxmax()
    )

    strongest_value = valid_correlations.loc[
        strongest_factor
    ]

else:

    strongest_factor = "Unavailable"
    strongest_value = np.nan

insights = [
    f"Total valid students: {total_students}",
    f"Average exam score: {average_score:.2f}",
    f"Average attendance: {average_attendance:.2f}%",
    f"Average daily study hours: {average_study:.2f}",
    f"Average sleep hours: {average_sleep:.2f}",
    f"Students scoring 75 or above: {high_performers}",
    f"High performer rate: {high_performer_rate:.2f}%",
    f"Highest scoring study group: {best_study_group}",
    f"Highest scoring attendance group: {best_attendance_group}",
    f"Highest scoring sleep group: {best_sleep_group}",
    f"Study-score correlation: {study_corr:.4f}",
    f"Attendance-score correlation: {attendance_corr:.4f}",
    f"Sleep-score correlation: {sleep_corr:.4f}",
    f"Entertainment-score correlation: {entertainment_corr:.4f}",
    f"Strongest measured correlation: {strongest_factor}",
    f"Correlation coefficient: {strongest_value:.4f}"
]

print("\nKEY ANALYTICAL FINDINGS")

for insight in insights:
    print("-", insight)

# ==========================================
# 12. EDUCATIONAL RECOMMENDATIONS
# ==========================================

recommendations = [
    "Support consistent and sustainable study routines.",
    "Investigate attendance barriers and offer student support.",
    "Encourage balanced study, leisure and rest.",
    "Provide flexible support for students with employment.",
    "Consider group sample sizes before interpreting differences.",
    "Use findings for supportive interventions, not student labelling.",
    "Avoid interpreting correlation as proof of causation."
]

print("\nEDUCATIONAL RECOMMENDATIONS")

for recommendation in recommendations:
    print("-", recommendation)

# ==========================================
# 13. NUMERICAL VALIDATION
# ==========================================

assert len(raw) == (
    len(df) + len(rejected) + len(duplicates)
)

assert df["student_id"].is_unique

assert df["exam_score"].between(0, 100).all()

assert df["attendance_percentage"].between(0, 100).all()

assert df[numeric_columns].isna().sum().sum() == 0

for column, summary in summaries.items():

    assert summary["Students"].sum() == total_students

    assert np.isclose(
        summary["Total_Exam_Score"].sum(),
        df["exam_score"].sum()
    )

    weighted_mean = (
        summary["Average_Exam_Score"]
        * summary["Students"]
    ).sum() / total_students

    assert np.isclose(
        weighted_mean,
        average_score
    )

assert high_performers == int(
    summaries["Performance_Band"]["Students"]
    .get("75 and above", 0)
)

assert 0 <= high_performer_rate <= 100

print("\n" + "=" * 65)
print("ALL NUMERICAL VALIDATION TESTS PASSED")
print("=" * 65)

# ==========================================
# 14. EXPORT ANALYTICAL REPORTS
# ==========================================

# Export aggregate results rather than
# individual student-level records.

kpi_summary.to_csv(
    OUTPUT / "KPI_Summary.csv",
    index=False
)

statistics.to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

correlation.to_csv(
    OUTPUT / "Correlation_Analysis.csv"
)

exam_correlations.to_csv(
    OUTPUT / "Exam_Score_Correlations.csv",
    header=["Correlation"]
)

for column, summary in summaries.items():

    summary.to_csv(
        OUTPUT / f"{column}_Summary.csv"
    )

quality_summary = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Invalid Records",
        "Duplicates Removed",
        "Valid Records"
    ],
    "Count": [
        len(raw),
        len(rejected),
        len(duplicates),
        len(df)
    ]
})

quality_summary.to_csv(
    OUTPUT / "Data_Quality_Summary.csv",
    index=False
)

# ==========================================
# 15. EXPORT FINDINGS AND RECOMMENDATIONS
# ==========================================

report = (
    "STUDENT ACADEMIC PERFORMANCE ANALYSIS\n\n"
    + "\n".join(insights)
    + "\n\nEDUCATIONAL RECOMMENDATIONS\n"
    + "\n".join(recommendations)
    + "\n\nLIMITATIONS\n"
    + "Observational analysis cannot establish causation.\n"
    + "Dataset provenance is not independently confirmed.\n"
    + "Score bands are illustrative analytical thresholds.\n"
    + "Group comparisons may reflect confounding factors.\n"
    + "Individual student records are not exported.\n"
    + "\nALL NUMERICAL VALIDATION TESTS PASSED\n"
)

(OUTPUT / "Academic_Insights.txt").write_text(
    report,
    encoding="utf-8"
)

# ==========================================
# 16. FINAL PROJECT RESULTS
# ==========================================

print("\nFINAL KPI SUMMARY")

print(
    kpi_summary.to_string(
        index=False,
        float_format=lambda x: f"{x:,.2f}"
    )
)

print("\nFINAL ANALYTICAL INSIGHTS")

for insight in insights:
    print(insight)

print("\nAll reports and charts exported to:")
print(OUTPUT)

print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY")
