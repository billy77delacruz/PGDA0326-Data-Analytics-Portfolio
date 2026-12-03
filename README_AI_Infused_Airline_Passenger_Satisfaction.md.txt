# AI-Infused Airline Passenger Satisfaction Analysis

## 1. Project Overview

This project analyses airline passenger satisfaction, customer behaviour, travel class and flight arrival delays using Microsoft Power BI and AI-assisted DAX development.

## 2. Project Category

AI-Infused Power BI Analysis

## 3. Project Objectives

- Analyse overall passenger satisfaction.
- Compare satisfaction across travel classes.
- Compare first-time and returning customers.
- Examine average arrival delays.
- Develop an interactive business intelligence dashboard.

## 4. Tools and Technologies

- Microsoft Power BI Desktop
- Power Query
- DAX
- ChatGPT for AI-assisted development and validation

## 5. Dataset

The airline passenger satisfaction dataset contains 129,880 passenger records, including demographic information, travel class, customer type, service ratings, satisfaction and flight delays.

## 6. AI-Assisted Development

ChatGPT assisted with generating DAX measures, selecting appropriate visualisations, developing the dashboard and performing numerical validation.

### AI Prompt Sequence

The following summarises the prompts used during development, rather than reproducing them verbatim:

1. Generate a DAX measure for total passengers.
2. Calculate satisfied passengers.
3. Calculate the passenger satisfaction rate.
4. Calculate average arrival delay.
5. Calculate neutral or dissatisfied passengers.
6. Recommend suitable dashboard visualisations.
7. Develop interactive filters.
8. Generate a numerical validation query.

## 7. AI Output Review and Corrections

AI-generated formulas were entered into Power BI and reviewed against the dataset.

The satisfaction rate initially required formatting correction to display as a percentage.

Rounded passenger counts were identified as insufficient for numerical validation. Exact counts were subsequently obtained using the chart's table view.

Missing arrival delay values were identified and excluded from the average calculation.

These were verified implementation and formatting issues; no specific AI-generated formula error was established.

## 8. Dashboard Components

### KPI Cards

- Total Passengers
- Satisfied Passengers
- Satisfaction Rate
- Average Arrival Delay

### Visualisations

- Total Passengers by Satisfaction
- Satisfaction Rate by Class
- Satisfaction Rate by Customer Type
- Average Arrival Delay by Class

### Interactive Slicers

- Travel Class
- Customer Type

Both slicers were tested successfully.

## 9. Final Results and Numerical Verification

| Metric | Verified Result |
|---|---:|
| Total Passengers | 129,880 |
| Satisfied Passengers | 56,428 |
| Neutral or Dissatisfied Passengers | 73,452 |
| Satisfaction Rate | 43.45% |
| Neutral or Dissatisfied Rate | 56.55% |
| Total Arrival Delay | 1,954,105 minutes |
| Valid Arrival Delay Records | 129,487 |
| Missing Arrival Delay Records | 393 |
| Average Arrival Delay | 15.09 minutes |

### Validation Calculations

56,428 + 73,452 = 129,880

56,428 / 129,880 × 100 = 43.45% (rounded)

1,954,105 / 129,487 = 15.09 minutes (rounded)

The calculated results matched the dashboard outputs.

## 10. Key Business Insights

- Overall passenger satisfaction was 43.45%.
- Business Class achieved a higher satisfaction rate than Economy and Economy Plus.
- Returning customers demonstrated higher satisfaction than first-time customers.
- Business Class passengers experienced slightly lower average arrival delays.
- The airline has opportunities to improve customer experience, particularly among Economy Class and first-time passengers.

## 11. AI Productivity and Time Savings

AI assistance reduced the effort required to develop DAX measures, troubleshoot formatting, select visualisations and perform numerical validation.

Estimated development time with AI: approximately 4–5 hours.

Estimated development time without AI: approximately 7–8 hours.

Estimated time saving: approximately 3 hours.

These figures are estimates rather than independently timed comparisons.

## 12. Project Deliverable

AI-Infused Airline Passenger Satisfaction Analysis.pbix

## 13. Conclusion

This project demonstrates the practical integration of artificial intelligence with Microsoft Power BI to develop an interactive, numerically validated business intelligence dashboard.

## 14. Project Status

Dashboard development, DAX measure creation, visualisation, formatting, slicer testing and numerical validation completed.