AI-INFUSED GLOBAL POPULATION AND ECONOMIC ANALYSIS
SQL Portfolio Project 6
AI-Assisted SQL Analysis

PROJECT DATE

25 November 2026

PROJECT OBJECTIVE

Use artificial intelligence to assist in developing SQL queries that analyse global population, economic performance, geographical distribution and language demographics.

TOOLS AND TECHNOLOGIES

- MySQL Workbench 8.0
- Structured Query Language (SQL)
- MySQL World Database
- ChatGPT

DATABASE TABLES

- world.country
- world.city
- world.countrylanguage

AI-ASSISTED METHODOLOGY

ChatGPT assisted with SQL query generation, analytical guidance, data validation and interpretation.

The analyst executed the generated queries in MySQL Workbench, reviewed the outputs and saved the final SQL script.

AI PROMPT SEQUENCE

The following is a reconstructed summary of the analytical instructions in the order represented by the final SQL script, rather than a verbatim prompt transcript.

Prompt 1:
Generate SQL to count countries, cities and country-language records.

Prompt 2:
Analyse total population and country counts by continent.

Prompt 3:
Identify the ten countries with the largest populations.

Prompt 4:
Identify the ten countries with the highest GNP.

Prompt 5:
Calculate GNP per capita while preventing division-by-zero errors.

Prompt 6:
Join the city and country tables to identify the ten most populated cities.

Prompt 7:
Estimate the number of speakers of each language using country populations and language percentages.

Prompt 8:
Generate a validation query to check country counts, continent counts, total population, zero-population records and missing GNP values.

SQL TECHNIQUES DEMONSTRATED

- SELECT statements
- COUNT and COUNT DISTINCT
- SUM and ROUND
- INNER JOIN
- GROUP BY
- ORDER BY
- LIMIT
- Subqueries
- CASE WHEN
- NULL checks
- Conditional filtering
- Calculated economic indicators

VERIFIED NUMERICAL OUTPUTS

- Total countries and territories: 239
- Total cities: 4,079
- Country-language records: 984
- Total continents: 7
- Historical world population: 6,078,749,450
- Zero-population records: 7
- Missing GNP records: 0

NUMERICAL VERIFICATION

The country count of 239 was returned by both the initial record-count query and the final validation query.

Of the 239 country and territory records, seven have zero population.

239 - 7 = 232 records with positive population, assuming no negative or missing population values.

GNP PER CAPITA CALCULATION

GNP per capita was calculated using:

GNP x 1,000,000 / Population

The conversion accounts for GNP being recorded in millions.

LANGUAGE SPEAKER ESTIMATION

Estimated speakers were calculated using:

Country Population x Language Percentage / 100

The estimated values were aggregated by language.

AI ERROR PREVENTION AND VALIDATION

1. Division-by-zero risk

The dataset contains seven zero-population records. The GNP per capita query uses WHERE Population > 0 to prevent division by zero.

2. Missing economic data

The queries exclude NULL GNP values where relevant. The final validation query returned zero missing GNP records.

3. Economic unit conversion

GNP values were multiplied by 1,000,000 before calculating GNP per capita.

4. Duplicate country counting

COUNT DISTINCT was used in the language analysis to count unique country codes.

These are documented safeguards and validation checks. They should not be interpreted as confirmed AI-generated errors unless supported by the original interaction records.

AI TIME SAVINGS

AI assisted with query drafting, SQL syntax, join construction, calculation design and validation.

This reduced the amount of manual query development required.

Actual time spent: To be confirmed.

Estimated equivalent manual development time: To be confirmed.

Quantified time savings: Not yet verified.

BUSINESS AND RESEARCH APPLICATIONS

- Compare historical population distributions across continents.
- Identify countries with significant economic output.
- Compare economic output relative to population.
- Identify major urban population centres.
- Support historical demographic and language research.

LIMITATIONS

The MySQL World Database contains historical sample data and does not represent current global population or economic conditions.

Estimated language speaker counts are approximations based on recorded percentages.

GNP per capita is an economic indicator and should not be interpreted as individual income.

AI-generated SQL requires human review and numerical validation before its results can be relied upon.

CONCLUSION

This project demonstrates how artificial intelligence can assist SQL development while maintaining human oversight, analytical reasoning and data validation.

Eight SQL queries were developed and executed using MySQL Workbench, covering demographic analysis, economic performance, geographical comparisons and data quality checks.

PROJECT FILE

AI-Infused Global Population and Economic Analysis.sql