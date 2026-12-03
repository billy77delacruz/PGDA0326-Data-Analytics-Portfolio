--Univariate Questions 
--1.What is the overall distribution of employee Age across the company (mean, median, min, max)?
SELECT AVG(Age), MIN(Age), MAX(Age)
FROM `employee attrition`;
AVG 37.4221 MIN AGE 19 MAX AGE 59
-- 2. What proportion of employees in the dataset have experienced Attrition (Yes vs. No)?
SELECT Attrition, COUNT(*)
FROM `employee attrition`
GROUP BY Attrition;
 (Yes vs. No)? 'Yes','30' 'No','169'
-- 3. What is the overall gender breakdown (Gender) among employees?
SELECT Gender, COUNT(*)
FROM `employee attrition`
GROUP BY Gender;
'Female','82'
'Male','117'

-- 4. What is the most common Department for employees in this dataset?
SELECT Department, COUNT(*)AS Employee_Count
FROM `employee attrition`
GROUP BY Department
ORDER BY Employee_Count DESC
LIMIT 1;
'Research & Development','142'

-- 5. What is the average MonthlyIncome across all employees?
SELECT AVG(MonthlyIncome) 
FROM `employee attrition`;
'6185.1859'

-- 6. How is JobSatisfaction distributed among employees on a scale of 1 to 4?
SELECT JobSatisfaction, COUNT(*) AS Employee_Count
FROM `employee attrition`
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction ASC;
Job Satisfaction  Employee count
1.                 36
2                  38
3                  62
4                  63

--7. What is the average number of TotalWorkingYears for employees in the organization?
SELECT AVG(TotalWorkingYears)
11.3065

--8. What percentage of employees work OverTime (Yes vs. No)?
SELECT
OverTime,
COUNT(*) AS Employee_Count,
(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM `employee attrition`)) AS Percentage
FROM `employee attrition`
GROUP BY Overtime;
Over time   Emplopyee  Percentage
Yes.         58.        29.14573
No.          141.       70.85427

--9. What is the breakdown of employee EducationField (e.g., Life Sciences, Medical, Marketing)?
SELECT EducationField, COUNT(*) AS Employee_Count
FROM `employee attrition`
GROUP BY EducationField
ORDER BY Employee_Count DESC;
EducationField  Employee Count
Life Sciences.    84
Medical.          68
Marketing.        21
Technical Degree. 10
Other.            9
Human resources.  4

--10. What is the typical DistanceFromHome range for the workforce?
SELECT 
MIN(DistanceFromHome) AS Min_Distance,
MAX(DistanceFromHome) AS Max_Distance,
AVG(DistanceFromHome) AS Avg_Distance
FROM`employee attrition`;
Min_Distance   Max_Distance   Avg_Distance
1.               29.            9.0955

 -- Bivariate Questions 
 -- 1. Attrition vs. MonthlyIncome: Do employees who leave (Attrition = Yes) 
 --have a significantly lower median monthly income compared to those who stay?
 SELECT
 Attrition,
 AVG(MonthlyIncome) AS Avg_Monthly_Income,
 COUNT(*) AS Employee_Count
 FROM `employee attrition`
 GROUP BY Attrition
--Attrition   Avg Monthly_Income.  Employee Count
--Yes.        4765,2333.            30
--No.         6437,2485.            169
 
 --2. Attrition vs. OverTime: Are employees who work overtime more likely to leave the company than those who do not?
SELECT
Overtime,
Attrition,
COUNT(*) AS Employee_Count
FROM `employee attrition`
GROUP BY Overtime, Attrition
ORDER BY Overtime, Attrition;
-- Overtime  Attrition  Employee _Count
-- No.        No.        130
-- No.        No.        11
-- Yes.       No.        39
-- Yes.       Yes.       19

--3 MonthlyIncome vs. JobRole: How does the average monthly income vary across different job roles (e.g., Manager vs. Research Scientist)?
SELECT 
JobRole,
AVG(MonthlyIncome) AS AVG_Monthly_Income
FROM `employee attrition`
GROUP BY JobRole
ORDER BY Avg_Monthly_income DESC;
--JobRole                      AVG_Monthly_Income
--Manager                        17378.2308
--Research Director              16062.6000
--Healthcare Representative.     8953.0769
--Sales executive.               7080.9737
--Manufacturing Director         6448.4211
--Human resouces                 4095,7500
--Research Scientist.            3405.2245
--Laboratory Technician.         2997.5349
--Sales Representative.          2418.9000

--4.Age vs. TotalWorkingYears: What is the correlation strength between an employee's age and their total working years?
SELECT
(COUNT(*) * SUM(Age * TotalWorkingYears) - SUM(Age) *
SUM(TotalWorkingYears)) /
(SQRT(COUNT(*) * SUM(Age * Age) -
POW(SUM(Age), 2)) *
SQRT(COUNT(*) *
SUM(TotalWorkingYears * TotalWorkingYears) -
POW(SUM(TotalWorkingYears), 2)))
AS
Correlation_Age_vs_TotalWorkingYears
FROM `employee attrition`;

Correlation_Age_vs TotalWorkingyears
'0.6983528162311504'

--5 Department vs. Attrition: Which department has the highest rate of employee attrition?
SELECT 

    Department,

    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent

FROM `employee attrition`

GROUP BY Department

ORDER BY Attrition_Rate_Percent DESC;

--6. JobSatisfaction vs. Attrition: Does lower reported job satisfaction correlate with a higher attrition rate?
SELECT 
    JobSatisfaction,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction ASC;
Job Satisfaction     Total employees                   Employees who left    Attrition Rate Percentage
1                             36                            6                    16.67
2                             38                            2                    5.26
3                             62                            14                   22.58             
4                             63                             8                   12.70

--7. Years at Company vs. MonthlyIncome: How strongly does an employee's tenure at the company correlate with their current salary?
SELECT 
    ROUND(
        (COUNT(*) * SUM(YearsAtCompany * MonthlyIncome) - SUM(YearsAtCompany) * SUM(MonthlyIncome)) /
        (SQRT((COUNT(*) * SUM(YearsAtCompany * YearsAtCompany) - POW(SUM(YearsAtCompany), 2)) * 
              (COUNT(*) * SUM(MonthlyIncome * MonthlyIncome) - POW(SUM(MonthlyIncome), 2)))),
        4
    ) AS Correlation_Coefficient
FROM `employee attrition`;

Correlation_Coefficient
0.5498

--8. Gender vs. MonthlyIncome: Is there a noticeable pay gap between male and female employees across the dataset?
SELECT 
    Gender,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Monthly_Income,
    ROUND(STDDEV(MonthlyIncome), 2) AS Std_Dev_Income
FROM `employee attrition`
GROUP BY Gender;
Gender.  DistanceFromHome), 2) AS Std_Dev_Distance
FROM `employee attrition`
GROUP BY           Total Employees.  Avergae monthly income.   Std_Dev_Income
Male.        117.            5529.71.                  4155.74
Female.       82.             7120.44.                 5263.22

--9. DistanceFromHome vs. Attrition: Do employees who live further away from work have a higher likelihood of leaving?
Attrition.   Total _Employees AVG_Distance from home Std_Dev_Distance
Yes.           30                  10.00                 7.78
No             169                  8.93.                8.08

--10. PercentSalaryHike vs. PerformanceRating: Do employees with higher performance ratings receive proportionally higher percentage salary hikes?
SELECT 
    PerformanceRating,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(PercentSalaryHike), 2) AS Avg_Percent_Salary_Hike,
    MIN(PercentSalaryHike) AS Min_Hike,
    MAX(PercentSalaryHike) AS Max_Hike
FROM `employee attrition`
GROUP BY PerformanceRating
ORDER BY PerformanceRating ASC;
PerformanceRating   Total_Employees.  AS Avg_Percent_Salary_Hike. Min_Hike,  Max_Hike
4                      43                  21.88                   20.         25
3                      156                 13.85                   11.         19

--Multivariate Questions 
--1. Attrition by Department & OverTime: How does working overtime impact attrition rates when broken down separately across Sales, Research & Development, and Human Resources?
SELECT 
    Department,
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY Department, OverTime
ORDER BY Department ASC, OverTime DESC;

--2. MonthlyIncome by JobRole & Gender: Is there a gender pay disparity within specific job roles when controlling for JobLevel?
SELECT 
    JobRole,
    JobLevel,
    Gender,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Monthly_Income
FROM `employee attrition`
GROUP BY JobRole, JobLevel, Gender
ORDER BY JobRole ASC, JobLevel ASC, Gender ASC;
'Healthcare Representative','2','Male','4','5254.25'
'Healthcare Representative','3','Female','4','9535.00'
'Healthcare Representative','3','Male','3','9998.67'
'Healthcare Representative','4','Female','1','13734.00'
'Healthcare Representative','4','Male','1','13503.00'
'Human Resources','1','Female','1','2942.00'
'Human Resources','1','Male','1','2073.00'
'Human Resources','2','Male','2','5684.00'
'Laboratory Technician','1','Female','10','2866.60'
'Laboratory Technician','1','Male','22','2510.68'
'Laboratory Technician','2','Female','4','3758.75'
'Laboratory Technician','2','Male','6','4096.17'
'Laboratory Technician','3','Male','1','5381.00'
'Manager','3','Female','1','11631.00'
'Manager','4','Female','3','15837.00'
'Manager','4','Male','3','16977.33'
'Manager','5','Female','5','19168.80'
'Manager','5','Male','1','19999.00'
'Manufacturing Director','2','Female','5','4943.40'
'Manufacturing Director','2','Male','10','6038.70'
'Manufacturing Director','3','Female','1','9980.00'
'Manufacturing Director','3','Male','3','9145.33'
'Research Director','3','Female','3','13000.33'
'Research Director','3','Male','2','13454.50'
'Research Director','5','Female','3','18819.00'
'Research Director','5','Male','2','19129.50'
'Research Scientist','1','Female','15','3311.73'
'Research Scientist','1','Male','26','2751.58'
'Research Scientist','2','Female','5','4913.00'
'Research Scientist','2','Male','2','5675.00'
'Research Scientist','3','Male','1','9724.00'
'Sales Executive','2','Female','11','5528.55'
'Sales Executive','2','Male','12','5626.50'
'Sales Executive','3','Female','6','9242.17'
'Sales Executive','3','Male','8','8927.50'
'Sales Executive','4','Male','1','13872.00'
'Sales Representative','1','Female','4','2427.50'
'Sales Representative','1','Male','4','2521.75'
'Sales Representative','2','Male','2','2196.00'

--3. Attrition by Age, JobSatisfaction, & OverTime: Are younger employees with low job satisfaction who also 
work overtime the most vulnerable group for attrition?
SELECT 
    CASE 
        WHEN Age < 30 THEN 'Young (<30)'
        WHEN Age BETWEEN 30 AND 45 THEN 'Mid-Career (30-45)'
        ELSE 'Senior (>45)'
    END AS Age_Group,
    JobSatisfaction,
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY Age_Group, JobSatisfaction, OverTime
ORDER BY Attrition_Rate_Percent DESC;
'Healthcare Representative','2','Male','4','5254.25'
'Healthcare Representative','3','Female','4','9535.00'
'Healthcare Representative','3','Male','3','9998.67'
'Healthcare Representative','4','Female','1','13734.00'
'Healthcare Representative','4','Male','1','13503.00'
'Human Resources','1','Female','1','2942.00'
'Human Resources','1','Male','1','2073.00'
'Human Resources','2','Male','2','5684.00'
'Laboratory Technician','1','Female','10','2866.60'
'Laboratory Technician','1','Male','22','2510.68'
'Laboratory Technician','2','Female','4','3758.75'
'Laboratory Technician','2','Male','6','4096.17'
'Laboratory Technician','3','Male','1','5381.00'
'Manager','3','Female','1','11631.00'
'Manager','4','Female','3','15837.00'
'Manager','4','Male','3','16977.33'
'Manager','5','Female','5','19168.80'
'Manager','5','Male','1','19999.00'
'Manufacturing Director','2','Female','5','4943.40'
'Manufacturing Director','2','Male','10','6038.70'
'Manufacturing Director','3','Female','1','9980.00'
'Manufacturing Director','3','Male','3','9145.33'
'Research Director','3','Female','3','13000.33'
'Research Director','3','Male','2','13454.50'
'Research Director','5','Female','3','18819.00'
'Research Director','5','Male','2','19129.50'
'Research Scientist','1','Female','15','3311.73'
'Research Scientist','1','Male','26','2751.58'
'Research Scientist','2','Female','5','4913.00'
'Research Scientist','2','Male','2','5675.00'
'Research Scientist','3','Male','1','9724.00'
'Sales Executive','2','Female','11','5528.55'
'Sales Executive','2','Male','12','5626.50'
'Sales Executive','3','Female','6','9242.17'
'Sales Executive','3','Male','8','8927.50'
'Sales Executive','4','Male','1','13872.00'
'Sales Representative','1','Female','4','2427.50'
'Sales Representative','1','Male','4','2521.75'
'Sales Representative','2','Male','2','2196.00'

--4. Tenure & Pay Growth: How do YearsAtCompany, PercentSalaryHike, and YearsInCurrentRole combined predict an employee's current MonthlyIncome?
SELECT 
    CASE 
        WHEN Age < 30 THEN 'Young (<30)'
        WHEN Age BETWEEN 30 AND 45 THEN 'Mid-Career (30-45)'
        ELSE 'Senior (>45)'
    END AS Age_Group,
    JobSatisfaction,
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY Age_Group, JobSatisfaction, OverTime
ORDER BY Attrition_Rate_Percent DESC;
'Mid-Career (30-45)','3','Yes','9','6','66.67'
'Young (<30)','3','Yes','6','4','66.67'
'Young (<30)','4','Yes','4','2','50.00'
'Senior (>45)','3','Yes','5','2','40.00'
'Mid-Career (30-45)','2','Yes','3','1','33.33'
'Senior (>45)','4','No','9','3','33.33'
'Young (<30)','1','No','4','1','25.00'
'Senior (>45)','2','Yes','4','1','25.00'
'Mid-Career (30-45)','1','Yes','9','2','22.22'
'Mid-Career (30-45)','1','No','14','3','21.43'
'Young (<30)','4','No','7','1','14.29'
'Young (<30)','3','No','9','1','11.11'
'Mid-Career (30-45)','4','Yes','10','1','10.00'
'Mid-Career (30-45)','3','No','25','1','4.00'
'Mid-Career (30-45)','4','No','29','1','3.45'
'Senior (>45)','2','No','4','0','0.00'
'Young (<30)','2','No','6','0','0.00'
'Senior (>45)','1','Yes','3','0','0.00'
'Mid-Career (30-45)','2','No','20','0','0.00'
'Senior (>45)','3','No','8','0','0.00'
'Senior (>45)','1','No','6','0','0.00'
'Senior (>45)','4','Yes','4','0','0.00'
'Young (<30)','2','Yes','1','0','0.00'

--5. Work-Life Balance Impact: How do WorkLifeBalance, DistanceFromHome, and OverTime jointly influence employee Attrition?
SELECT 
    WorkLifeBalance,
    CASE 
        WHEN DistanceFromHome <= 5 THEN 'Near (0-5 km)'
        WHEN DistanceFromHome BETWEEN 6 AND 15 THEN 'Moderate (6-15 km)'
        ELSE 'Far (>15 km)'
    END AS Distance_Group,
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY WorkLifeBalance, Distance_Group, OverTime
ORDER BY Attrition_Rate_Percent DESC;
'1','Near (0-5 km)','Yes','1','1','100.00'
'3','Far (>15 km)','Yes','6','4','66.67'
'2','Moderate (6-15 km)','Yes','4','2','50.00'
'3','Near (0-5 km)','Yes','11','4','36.36'
'3','Moderate (6-15 km)','Yes','11','4','36.36'
'2','Far (>15 km)','Yes','6','2','33.33'
'4','Moderate (6-15 km)','No','4','1','25.00'
'4','Near (0-5 km)','No','8','2','25.00'
'2','Near (0-5 km)','Yes','10','2','20.00'
'2','Far (>15 km)','No','10','2','20.00'
'3','Moderate (6-15 km)','No','39','5','12.82'
'2','Near (0-5 km)','No','14','1','7.14'
'4','Moderate (6-15 km)','Yes','2','0','0.00'
'2','Moderate (6-15 km)','No','7','0','0.00'
'4','Near (0-5 km)','Yes','2','0','0.00'
'3','Far (>15 km)','No','16','0','0.00'
'3','Near (0-5 km)','No','37','0','0.00'
'1','Far (>15 km)','Yes','2','0','0.00'
'1','Near (0-5 km)','No','1','0','0.00'
'4','Far (>15 km)','No','2','0','0.00'
'4','Far (>15 km)','Yes','1','0','0.00'
'1','Moderate (6-15 km)','Yes','2','0','0.00'
'1','Moderate (6-15 km)','No','2','0','0.00'
'1','Far (>15 km)','No','1','0','0.00'

--6. Promotion Expectations: How do YearsSinceLastPromotion, YearsWithCurrManager, and PerformanceRating together relate to employee JobSatisfaction?
SELECT 
    PerformanceRating,
    CASE 
        WHEN YearsSinceLastPromotion <= 1 THEN 'Recent (0-1 yr)'
        WHEN YearsSinceLastPromotion BETWEEN 2 AND 4 THEN 'Moderate (2-4 yrs)'
        ELSE 'Long Ago (5+ yrs)'
    END AS Promotion_Recency,
    CASE 
        WHEN YearsWithCurrManager <= 2 THEN 'Short (0-2 yrs)'
        WHEN YearsWithCurrManager BETWEEN 3 AND 5 THEN 'Medium (3-5 yrs)'
        ELSE 'Long (6+ yrs)'
    END AS Manager_Tenure_Group,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(JobSatisfaction), 2) AS Avg_Job_Satisfaction
FROM `employee attrition`
GROUP BY PerformanceRating, Promotion_Recency, Manager_Tenure_Group
ORDER BY Avg_Job_Satisfaction ASC;
'4','Recent (0-1 yr)','Medium (3-5 yrs)','7','1.86'
'3','Long Ago (5+ yrs)','Short (0-2 yrs)','1','2.00'
'3','Moderate (2-4 yrs)','Medium (3-5 yrs)','6','2.33'
'4','Long Ago (5+ yrs)','Long (6+ yrs)','8','2.38'
'4','Recent (0-1 yr)','Short (0-2 yrs)','14','2.50'
'3','Long Ago (5+ yrs)','Medium (3-5 yrs)','2','2.50'
'3','Long Ago (5+ yrs)','Long (6+ yrs)','21','2.67'
'3','Recent (0-1 yr)','Long (6+ yrs)','18','2.67'
'3','Recent (0-1 yr)','Medium (3-5 yrs)','24','2.71'
'3','Moderate (2-4 yrs)','Short (0-2 yrs)','19','2.84'
'3','Recent (0-1 yr)','Short (0-2 yrs)','50','2.92'
'4','Moderate (2-4 yrs)','Medium (3-5 yrs)','1','3.00'
'4','Recent (0-1 yr)','Long (6+ yrs)','9','3.11'
'3','Moderate (2-4 yrs)','Long (6+ yrs)','15','3.13'
'4','Moderate (2-4 yrs)','Short (0-2 yrs)','3','3.67'
'4','Moderate (2-4 yrs)','Long (6+ yrs)','1','4.00'

--7. Attrition by Education & Field: How do Education level andEducationField combined affect overall MonthlyIncome and subsequent Attrition?
SELECT 
    EducationField,
    Education,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Monthly_Income,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY EducationField, Education
ORDER BY EducationField ASC, Education ASC;
'Human Resources','3','2','11837.50','0','0.00'
'Human Resources','4','2','10458.50','1','50.00'
'Life Sciences','1','12','4494.08','1','8.33'
'Life Sciences','2','16','6093.13','3','18.75'
'Life Sciences','3','32','6701.69','6','18.75'
'Life Sciences','4','21','7193.10','4','19.05'
'Life Sciences','5','3','4837.67','0','0.00'
'Marketing','1','1','1675.00','1','100.00'
'Marketing','2','5','4945.60','2','40.00'
'Marketing','3','5','6024.20','1','20.00'
'Marketing','4','8','7368.88','0','0.00'
'Marketing','5','2','6374.50','0','0.00'
'Medical','1','8','4850.63','1','12.50'
'Medical','2','18','5987.28','1','5.56'
'Medical','3','31','4578.65','3','9.68'
'Medical','4','11','8956.91','1','9.09'
'Other','2','4','3262.75','1','25.00'
'Other','3','2','10731.00','0','0.00'
'Other','4','3','8173.00','0','0.00'
'Technical Degree','1','4','2872.25','1','25.00'
'Technical Degree','2','1','9738.00','0','0.00'
'Technical Degree','3','5','7597.80','2','40.00'
'Technical Degree','4','2','8495.00','1','50.00'
'Technical Degree','5','1','4317.00','0','0.00'

---8. Compensation vs. Role & Tenure: How does MonthlyIncome scale with TotalWorkingYears 
SELECT 
    JobRole,
    CASE 
        WHEN TotalWorkingYears < 5 THEN '0-4 Years'
        WHEN TotalWorkingYears BETWEEN 5 AND 10 THEN '5-10 Years'
        WHEN TotalWorkingYears BETWEEN 11 AND 20 THEN '11-20 Years'
        ELSE '20+ Years'
    END AS Experience_Tier,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Monthly_Income,
    MIN(MonthlyIncome) AS Min_Income,
    MAX(MonthlyIncome) AS Max_Income
FROM `employee attrition`
GROUP BY JobRole, Experience_Tier
ORDER BY JobRole ASC, Avg_Monthly_Income ASC;
across different JobRole tiers?

'Healthcare Representative','11-20 Years','5','6817.40','4152','10096'
'Healthcare Representative','5-10 Years','2','8174.50','6465','9884'
'Healthcare Representative','20+ Years','6','10992.33','7484','13734'
'Human Resources','5-10 Years','2','2507.50','2073','2942'
'Human Resources','11-20 Years','2','5684.00','5021','6347'
'Laboratory Technician','0-4 Years','15','2519.40','1102','4014'
'Laboratory Technician','11-20 Years','6','2705.17','2042','4011'
'Laboratory Technician','5-10 Years','21','3309.10','2028','6074'
'Laboratory Technician','20+ Years','1','5381.00','5381','5381'
'Manager','11-20 Years','1','11631.00','11631','11631'
'Manager','20+ Years','12','17857.17','14756','19999'
'Manufacturing Director','5-10 Years','13','6292.38','4011','9980'
'Manufacturing Director','11-20 Years','5','6691.80','4424','10650'
'Manufacturing Director','20+ Years','1','7260.00','7260','7260'
'Research Director','11-20 Years','5','13182.00','11994','13664'
'Research Director','20+ Years','5','18943.20','18172','19545'
'Research Scientist','0-4 Years','8','2544.38','1232','3388'
'Research Scientist','5-10 Years','32','3148.91','2024','6220'
'Research Scientist','11-20 Years','8','4501.50','2451','5605'
'Research Scientist','20+ Years','1','9724.00','9724','9724'
'Sales Executive','0-4 Years','2','4779.00','4559','4999'
'Sales Executive','5-10 Years','18','6680.11','4157','9738'
'Sales Executive','11-20 Years','14','6934.00','4312','10855'
'Sales Executive','20+ Years','4','10550.25','7637','13872'
'Sales Representative','11-20 Years','2','2196.00','2086','2306'
'Sales Representative','0-4 Years','6','2359.83','1675','3140'
'Sales Representative','5-10 Years','2','2819.00','2231','3407'

--9. Environment & Satisfaction interaction: How do EnvironmentSatisfaction, RelationshipSatisfaction, and JobInvolvement collectively impact employee Attrition?
SELECT 
    EnvironmentSatisfaction,
    RelationshipSatisfaction,
    JobInvolvement,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY EnvironmentSatisfaction, RelationshipSatisfaction, JobInvolvement
ORDER BY Attrition_Rate_Percent DESC;

'4','2','2','4','2','50.00'
'4','1','2','2','1','50.00'
'4','4','3','13','2','15.38'
'4','3','3','8','1','12.50'
'4','4','4','3','0','0.00'
'4','1','3','2','0','0.00'
'4','2','4','1','0','0.00'
'4','4','2','1','0','0.00'
'4','3','2','4','0','0.00'
'4','1','1','1','0','0.00'
'4','2','3','6','0','0.00'
'4','3','4','2','0','0.00'
'4','4','1','1','0','0.00'
'3','1','1','1','1','100.00'
'3','2','2','4','2','50.00'
'3','4','2','9','2','22.22'
'3','3','3','12','1','8.33'
'3','4','3','16','1','6.25'
'3','3','2','5','0','0.00'
'3','2','3','6','0','0.00'
'3','1','2','3','0','0.00'
'3','1','3','7','0','0.00'
'3','1','4','2','0','0.00'
'3','2','4','1','0','0.00'
'3','4','4','1','0','0.00'
'2','3','1','1','1','100.00'
'2','2','1','2','2','100.00'
'2','1','2','2','1','50.00'
'2','1','3','6','3','50.00'
'2','3','2','3','1','33.33'
'2','4','3','11','2','18.18'
'2','3','3','12','1','8.33'
'2','4','2','3','0','0.00'
'2','1','4','1','0','0.00'
'2','3','4','1','0','0.00'
'2','2','3','2','0','0.00'
'2','2','4','1','0','0.00'
'2','4','1','1','0','0.00'
'2','4','4','1','0','0.00'
'2','2','2','1','0','0.00'
'1','4','1','2','2','100.00'
'1','3','1','2','1','50.00'
'1','3','2','5','1','20.00'
'1','4','2','5','1','20.00'
'1','1','3','7','1','14.29'
'1','4','4','2','0','0.00'
'1','2','3','1','0','0.00'
'1','3','4','1','0','0.00'
'1','4','3','4','0','0.00'
'1','3','3','7','0','0.00'

--10. Stock Option Retention Effect: Does holding stock options (StockOptionLevel) reduce Attrition differently based on an employee's MaritalStatus and YearsAtCompany?
SELECT 
    MaritalStatus,
    StockOptionLevel,
    CASE 
        WHEN YearsAtCompany < 3 THEN '0-2 Years'
        WHEN YearsAtCompany BETWEEN 3 AND 7 THEN '3-7 Years'
        ELSE '8+ Years'
    END AS Tenure_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Who_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS Attrition_Rate_Percent
FROM `employee attrition`
GROUP BY MaritalStatus, StockOptionLevel, Tenure_Group
ORDER BY MaritalStatus ASC, StockOptionLevel ASC, Tenure_Group ASC;

'Divorced','0','3-7 Years','1','1','100.00'
'Divorced','1','0-2 Years','12','0','0.00'
'Divorced','1','3-7 Years','11','0','0.00'
'Divorced','1','8+ Years','7','0','0.00'
'Divorced','2','0-2 Years','1','0','0.00'
'Divorced','2','3-7 Years','4','0','0.00'
'Divorced','2','8+ Years','1','0','0.00'
'Divorced','3','3-7 Years','2','0','0.00'
'Divorced','3','8+ Years','6','0','0.00'
'Married','0','0-2 Years','9','1','11.11'
'Married','0','3-7 Years','6','2','33.33'
'Married','0','8+ Years','7','1','14.29'
'Married','1','0-2 Years','11','4','36.36'
'Married','1','3-7 Years','17','0','0.00'
'Married','1','8+ Years','19','1','5.26'
'Married','2','0-2 Years','2','0','0.00'
'Married','2','3-7 Years','3','0','0.00'
'Married','2','8+ Years','4','0','0.00'
'Married','3','0-2 Years','1','0','0.00'
'Married','3','3-7 Years','1','1','100.00'
'Married','3','8+ Years','1','0','0.00'
'Single','0','0-2 Years','17','8','47.06'
'Single','0','3-7 Years','29','8','27.59'
'Single','0','8+ Years','27','3','11.11'

