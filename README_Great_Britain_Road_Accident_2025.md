# Great Britain Road Accident and Casualty Analysis 2025

## PROJECT OVERVIEW

This Power BI project analyses road collisions and casualties in Great Britain using the 2025 road collision dataset.

The interactive dashboard explores collision severity, weather conditions, road surface conditions and daily collision patterns to support road safety analysis and informed decision-making.

## PROJECT OBJECTIVES

- Analyse total road collisions and casualties.
- Identify collision patterns by severity.
- Examine collisions under different weather conditions.
- Analyse road surface conditions.
- Identify collision patterns by day of the week.
- Develop an interactive Power BI dashboard.

## TOOLS AND TECHNOLOGIES

- Microsoft Power BI Desktop
- Power Query
- DAX (Data Analysis Expressions)
- DAX Query View
- Interactive data visualisation

## DATASET

Table name: Road_Collisions_2025

The dataset includes collision identifiers, severity, dates, weather conditions, road surface conditions, speed limits, casualty counts and vehicle counts.

## KEY PERFORMANCE INDICATORS

| KPI | Exact value |
|---|---:|
| Total Collisions | 101,525 |
| Total Casualties | 127,883 |
| Total Vehicles Involved | 183,948 |
| Fatal Collisions | 1,453 |

## DASHBOARD VISUALISATIONS

1. Total Collisions by Severity
2. Total Collisions by Weather
3. Total Collisions by Road Surface
4. Total Collisions by Day of Week

## INTERACTIVE SLICERS

- Weather
- Severity

Both slicers were tested to observe changes in the dashboard results.

## KEY FINDINGS

- Slight collisions represent the largest severity category.
- Most recorded collisions occurred in fine weather without high winds.
- Dry road surfaces recorded the highest number of collisions.
- Friday recorded the highest collision count.
- Sunday recorded the lowest collision count.

These findings describe collision frequency rather than relative accident risk, because traffic exposure was not included in the analysis.

## DAX MEASURES

Four DAX measures were implemented:

- Total Collisions
- Total Casualties
- Total Vehicles Involved
- Fatal Collisions

The Fatal Collisions measure applies a specific fatal severity filter. Consequently, it can retain fatal collision counts even when a different severity is selected.

## NUMERICAL VERIFICATION

DAX Query View was used to retrieve the exact values of all four KPI measures.

The verification query executed successfully on 29 November 2026.

All four exact results matched the rounded figures displayed on the dashboard.

Independent reconciliation against the original source dataset remains outstanding.

## SKILLS DEMONSTRATED

- Data preparation
- Calculated columns
- DAX measures
- KPI development
- Dashboard design
- Interactive filtering
- DAX query execution
- Numerical consistency checking
- Analytical interpretation

## CONCLUSION

This project demonstrates the practical application of Power BI to road safety analysis, transforming collision records into an interactive dashboard that communicates meaningful patterns and key performance indicators.

## PROJECT FILE

Great Britain Road Accident and Casualty Analysis 2025.pbix

## PORTFOLIO CLASSIFICATION

Power BI – One-File Analysis

Postgraduate Diploma in Data Analytics

SkillVersed – PGDA0326

## PROJECT STATUS

- Dashboard construction completed.
- Dashboard formatting completed.
- Interactive slicers tested.
- DAX query executed successfully.
- Dashboard KPI consistency confirmed.
- README documentation prepared.
- Independent source-data validation outstanding.