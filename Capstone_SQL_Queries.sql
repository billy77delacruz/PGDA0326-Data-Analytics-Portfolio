-- Contract_Analysis
SELECT Contract,
               COUNT(*) AS Customers,
               SUM(ChurnFlag) AS Churned,
               ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY Contract
        ORDER BY ChurnRate DESC;

-- Internet_Analysis
SELECT InternetService,
               COUNT(*) AS Customers,
               SUM(ChurnFlag) AS Churned,
               ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY InternetService
        ORDER BY ChurnRate DESC;

-- Payment_Analysis
SELECT PaymentMethod,
               COUNT(*) AS Customers,
               SUM(ChurnFlag) AS Churned,
               ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY PaymentMethod
        ORDER BY ChurnRate DESC;

-- Tenure_Analysis
SELECT
            CASE
                WHEN tenure <= 12 THEN '0-12 months'
                WHEN tenure <= 24 THEN '13-24 months'
                WHEN tenure <= 48 THEN '25-48 months'
                ELSE '49+ months'
            END AS TenureGroup,
            COUNT(*) AS Customers,
            SUM(ChurnFlag) AS Churned,
            ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY TenureGroup
        ORDER BY ChurnRate DESC;

