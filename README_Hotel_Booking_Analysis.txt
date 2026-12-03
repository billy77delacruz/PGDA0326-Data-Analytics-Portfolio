HOTEL BOOKING AND CANCELLATION ANALYSIS
SQL Portfolio Project 3

PROJECT OBJECTIVE

Analyse hotel booking patterns, identify factors associated with cancellations and provide actionable insights to support hotel management decisions using SQL.

TOOLS AND TECHNOLOGIES

MySQL Workbench 8.0

Structured Query Language (SQL)

CSV dataset

DATASET OVERVIEW

Total booking records: 119,390

Total columns: 32

Hotel types: City Hotel and Resort Hotel

Analysis areas: cancellation status, booking lead time, arrival month and customer type.

DATA PREPARATION AND VALIDATION

Imported 119,390 records into hotel_bookings_staging.

Import completed with zero warnings and zero skipped records.

Identified four missing values in the children column and preserved them as NULL.

Verified zero invalid cancellation statuses.

ANALYTICAL APPROACH

Data quality and missing-value checks.

Booking counts and cancellation-rate calculations.

Comparison of cancellation rates by hotel type.

Analysis of booking lead-time groups.

Monthly cancellation analysis.

Customer segmentation and cancellation analysis.

KEY FINDINGS

Total bookings: 119,390.

Cancelled bookings: 44,224.

Non-cancelled bookings: 75,166.

Overall cancellation rate: 37.04%.

City Hotel cancellation rate: 41.73%.

Resort Hotel cancellation rate: 27.76%.

Bookings made 181 or more days in advance had a cancellation rate of 57.01%, compared with 18.56% for bookings made 0–30 days ahead.

Monthly cancellation rates were analysed across all 12 arrival months.

Transient customers had a cancellation rate of 40.75%, compared with 10.23% for Group customers.

NUMERICAL VERIFICATION

Total bookings:
44,224 + 75,166 = 119,390

Cancellation rate:
(44,224 / 119,390) x 100 = 37.04%

BUSINESS RECOMMENDATIONS

Prioritise monitoring of bookings made far in advance.

Consider booking reminders and reconfirmation procedures.

Review cancellation management strategies for City Hotels.

Develop targeted retention strategies for transient customers.

Use monthly cancellation patterns to support staffing, capacity and revenue planning.

LIMITATIONS

The analysis identifies historical associations rather than proving causation. Future cancellation rates may differ from historical results.

CONCLUSION

Booking lead time, hotel type and customer type are associated with different cancellation rates. These findings can support hotel managers in identifying higher-risk bookings, improving operational planning and developing cancellation management strategies.

PROJECT FILE

Hotel Booking and Cancellation Analysis.sql