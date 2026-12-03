--10 univariate questions
--1. What is the total number of transactions?
SELECT COUNT (*)
total_transaction
FROM retail_sales_dataset
--total transaction : 1000

--2 What is the total sales revenue?
SELECT SUM(`Total Amount`)AS
total_sales_revenue
FROM retail_sales_dataset;
--total_sales_revenue:456000

--3. What is the average transaction value?
SELECT AVG(`Total Amount`)AS
average_transaction_value
FROM retail_sales_dataset
--average_transaction_value : '456.0000'

--4. What is the average quantity purchased?
SELECT AVG(`Quantity`)AS
average_quantity_purchased
FROM retail_sales_dataset
--average_quantity_purchased : 2.5140

--5. What is the highest transaction amount?
SELECT MAX(`Total Amount`)AS
highest_transaction_amount
FROM retail_sales_dataset
--highest_transaction_amount : 2000

--6. What is the lowest transaction amount?
SELECT MIN(`Total Amount`)AS
lowest_transaction_amount
FROM retail_sales_dataset
--lowest_transaction_amount : '25'

--7. How many unique customers are there?
SELECT COUNT(DISTINCT`Customer ID`)AS unique_customers
FROM retail_sales_dataset
-- unique_customers :1000

--8. How many unique products are there?
SELECT COUNT(DISTINCT`Product Category`)AS unique_products
FROM retail_sales_dataset
--unique_products : 3

--9. What is the most common product category?
SELECT `Product Category`,
COUNT(*)AS
number_of_transactions
FROM retail_sales_dataset
GROUP BY `Product Category`
ORDER BY number_of_transactions
DESC
LIMIT 1;
--Product Category number_of_transactions
--Clothing : 351

--10. What is the distribution of customer ages?
SELECT`Age`, COUNT(*) AS
number_of_customers
FROM retail_sales_dataset
GROUP BY `Age`
ORDER BY`Age`;
Age number_of_customers
'64.     31
 63.     17
 62.     27
 61.     18
-- the rest refer to result grid

--Bivariate questions 
--1.What is the total revenue by product category?
SELECT
    `Product Category`,
    SUM(`Total Amount`) AS total_revenue
FROM retail_sales_dataset
GROUP BY `Product Category`
ORDER BY total_revenue DESC;
--Product Category` total_revenue
--Electronics.       156905
--Clothing.          155580
--Beauty             143515

--2. What is the average transaction value by gender?
SELECT
    Gender,
    AVG(`Total Amount`) AS average_transaction_value
FROM retail_sales_dataset
GROUP BY Gender
ORDER BY average_transaction_value DESC;
--Gender,   average_transaction_value
--Female.   456.5490
--Male      455.4286

--3. What is the total quantity sold by product category?
SELECT
    `Product Category`,
    SUM(Quantity) AS total_quantity_sold
FROM retail_sales_dataset
GROUP BY `Product Category`
ORDER BY Product Categoryd DESC;
--Product Category.  total_quantity_sold
--Beauty               771
--Clothing             894
--Electronics.         849

--4. How does revenue vary by month?
SELECT
    DATE_FORMAT(`Date`, '%Y-%m') AS sales_month,
    SUM(`Total Amount`) AS monthly_revenue
FROM retail_sales_dataset
GROUP BY DATE_FORMAT(`Date`, '%Y-%m')
ORDER BY sales_month;
--sales by month  monthly revenue
--2024-01.         1530
--2023-12.         44690 
--2023-11          34920
--2023-10.         46580
--2023-09.         23620
--2023-08          36960
--2023-07          35465
--2023-06          36715
--2023-05          53150
--2023-04          33870
--2023-03          28990
--2023-02          44060
--2023-01          35450

--5. What is the average amount spent by customer age group?
SELECT
    CASE
        WHEN Age BETWEEN 18 AND 29 THEN '18–29'
        WHEN Age BETWEEN 30 AND 39 THEN '30–39'
        WHEN Age BETWEEN 40 AND 49 THEN '40–49'
        WHEN Age BETWEEN 50 AND 59 THEN '50–59'
        ELSE '60 and above'
    END AS age_group,
    AVG(`Total Amount`) AS average_amount_spent
FROM retail_sales_dataset
GROUP BY age_group
ORDER BY age_group;
--age_group.  average_amount_spent
--'18–29',    '490.6574'
--'30–39',    '504.3194'
--'40–49',    '420.5631'
--'50–59',    '444.9774'
--'60 and above','389.6957'

--6.Which product has generated the most revenue?
SELECT `Product Category`,
       SUM(`Total Amount`) AS total_revenue
FROM retail_sales_dataset
GROUP BY `Product Category`
ORDER BY total_revenue DESC
LIMIT 1;
--Product Category`  total_revenue
--Electronics.         156905

--7. What is the average price by product category?
SELECT `Product Category`,
       AVG(`Price per Unit`) AS average_price
FROM retail_sales_dataset
GROUP BY `Product Category`
ORDER BY average_price DESC;
--Product Category  average_price
--Beauty              184.0554
--Electronics         181.9006
--Clothing            174.2877

--8. Which customer has spent the most money?
SELECT `Customer ID`,
       SUM(`Total Amount`) AS total_spent
FROM retail_sales_dataset
GROUP BY `Customer ID`
ORDER BY total_spent DESC
LIMIT 1;
--Customer ID.   total_spent
--CUST015          2000

--9. How does quantity purchased relate to total sales?
SELECT `Quantity`,
       SUM(`Total Amount`) AS total_sales
FROM retail_sales_dataset
GROUP BY `Quantity`
ORDER BY `Quantity`;
--Quantity.   total_sales
--1            44805
--2            81050
--3            144285
--4            185860

--10. Which day of the week generates the most revenue?
SELECT DAYNAME(`Date`) AS day_of_week,
       SUM(`Total Amount`) AS total_revenue
FROM retail_sales_dataset
GROUP BY DAYNAME(`Date`)
ORDER BY total_revenue DESC
LIMIT 1;
--day_of_week.    total_revenue
--Saturday.         78815

--Multivariate questions
--1. What is the total revenue by product category and gender?
SELECT `Product Category`,
       `Gender`,
       SUM(`Total Amount`) AS total_revenue
FROM retail_sales_dataset
GROUP BY `Product Category`, `Gender`
ORDER BY `Product Category`, total_revenue DESC;
--Product Category  Gender    total_revenue
--Beauty            Female      74830
--Beauty            Male        68685
--Clothing          Female      81275
--Clothing          Male        74305
--Electronics       Male.       80170
--Electronics       Female      76735
--2. What is the average spending by age group, gender and category?
SELECT
    CASE
        WHEN `Age` BETWEEN 18 AND 29 THEN '18-29'
        WHEN `Age` BETWEEN 30 AND 39 THEN '30-39'
        WHEN `Age` BETWEEN 40 AND 49 THEN '40-49'
        WHEN `Age` BETWEEN 50 AND 59 THEN '50-59'
        ELSE '60 and above'
    END AS age_group,
    `Gender`,
    `Product Category`,
    AVG(`Total Amount`) AS average_spending
FROM retail_sales_dataset
GROUP BY age_group, `Gender`, `Product Category`
ORDER BY age_group, `Gender`, `Product Category`;
--age_group  Gender product category  average spending
  '18-29','Female','Beauty','418.0851'
'18-29','Female','Clothing','637.3684'
'18-29','Female','Electronics','446.7045'
'18-29','Male','Beauty','572.3684'
'18-29','Male','Clothing','466.5957'
'18-29','Male','Electronics','431.0811'
'30-39','Female','Beauty','594.8438'
'30-39','Female','Clothing','475.2000'
'30-39','Female','Electronics','509.1667'
'30-39','Male','Beauty','448.4375'
'30-39','Male','Clothing','512.7778'
'30-39','Male','Electronics','475.6667'
'40-49','Female','Beauty','461.0000'
'40-49','Female','Clothing','401.8000'
'40-49','Female','Electronics','335.5556'
'40-49','Male','Beauty','617.0000'
'40-49','Male','Clothing','331.3889'
'40-49','Male','Electronics','417.7143'
'50-59','Female','Beauty','457.8205'
'50-59','Female','Clothing','385.6757'
'50-59','Female','Electronics','515.2778'
'50-59','Male','Beauty','461.3043'
'50-59','Male','Clothing','430.9756'
'50-59','Male','Electronics','430.7778'
'60 and above','Female','Beauty','165.7692'
'60 and above','Female','Clothing','450.6250'
'60 and above','Female','Electronics','451.1111'
'60 and above','Male','Beauty','192.5000'
'60 and above','Male','Clothing','253.8235'
'60 and above','Male','Electronics','637.8000'

--3. Which products generate the most revenue in each month?
3. Which products generate the most revenue in each month?
 WITH monthly_revenue AS (
 SELECT
        MONTHNAME(`Date`) AS month_name,
        MONTH(`Date`) AS month_number,
        `Product Category`,
        SUM(`Total Amount`) AS total_revenue,
        ROW_NUMBER() OVER (
            PARTITION BY MONTH(`Date`)
            ORDER BY SUM(`Total Amount`) DESC
        ) AS ranking
    FROM retail_sales_dataset
    GROUP BY
        MONTHNAME(`Date`),
        MONTH(`Date`),
        `Product Category`
)

SELECT
    month_name,
    `Product Category`,
    total_revenue
FROM monthly_revenue
WHERE ranking = 1
ORDER BY month_number;
--monthly name. Product category.  total revenue
'January','      Beauty','           13930'
'February','     Electronics','      15465'
'March','        Clothing','         15065'
'April','        Clothing','         13940'
'May','          Electronics','      23245'
'June','         Electronics','      15550'
'July','         Beauty','           16090'
'August','       Electronics','      14715'
'September','    Clothing','         9975'
'October','      Electronics','      17910'
'November','     Clothing','         15200'
'December','     Electronics','      20220'

--4. What is the monthly quantity sold by product category?
SELECT
    MONTHNAME(`Date`) AS month_name,
    `Product Category`,
    `Gender`,
    SUM(`Total Amount`) AS total_revenue
FROM retail_sales_dataset
GROUP BY
    MONTHNAME(`Date`),
    MONTH(`Date`),
    `Product Category`,
    `Gender`
ORDER BY
    MONTH(`Date`),
    `Product Category`,
    `Gender`;
--Monthly name  Product categgory   gender.   total revenue
'January','       Beauty','         Female','     9405'
'January','       Beauty','         Male','       4525'
'January','       Clothing',       'Female',     '7375'
'January','       Clothing','       Male','       5750'
'January','       Electronics','    Female','     7945'
'January','       Electronics','    Male','       1980'
'February','      Beauty','         Female','     3600'
'February','      Beauty','         Male','       10435'
'February','      Clothing','       Female','     5370'
'February','      Clothing','       Male','       9190'
'February','      Electronics','    Female','     5425'
'February','      Electronics','    Male','       10040'
'March','         Beauty','         Female','     7845'
'March','         Beauty','         Male','       2700'
'March','         Clothing','       Female','     3995'
'March','         Clothing','       Male','       11070'
'March','         Electronics','    Female','     1480'
'March','         Electronics','    Male','       1900'
'April','         Beauty','         Female','     6165'
'April','         Beauty','         Male','       5740'
'April','         Clothing','       Female',   '  8020'
'April','         Clothing','       Male','       5920'
'April','         Electronics','    Female','     3115'
'April','         Electronics','    Male','       4910'
'May','           Beauty','         Female','     7965'
'May','           Beauty','         Male','       4485'
'May','           Clothing','       Female','     8110'
'May','           Clothing','       Male','       9345'
'May','           Electronics','    Female','     7855'
'May','           Electronics','    Male','       15390'
'June','          Beauty','         Female','     6320'
'June','          Beauty','         Male','       4675'
'June','          Clothing','       Female','     3835'
'June','          Clothing','       Male','       6335'
'June','          Electronics','    Female','     6720'
'June','          Electronics','    Male','       8830'
'July','          Beauty','         Female','     8390'
'July','          Beauty','         Male','       7700'
'July','          Clothing','       Female','     5350'
'July','          Clothing',       'Male','       2900'
'July','          Electronics','    Female','     3145'
'July','          Electronics','    Male','       7980'
'August','        Beauty','         Female','     4200'
'August','        Beauty','         Male','       5590'
'August','        Clothing','       Female','     7325'
'August',        'Clothing','       Male','       5130'
'August','        Electronics','    Female','     10555'
'August','        Electronics','    Male','       4160'
'September','     Beauty','         Female','     2475'
'September',      Beauty','         Male','       3845'
'September','     Clothing','       Female','     8465'
'September','     Clothing',       'Male','       1510'
'September','     Electronics','    Female','     5595'
'September','     Electronics','    Male','       1730'
'October','       Beauty','         Female','     8050'
'October','       Beauty','         Male','       7305'
'October','       Clothing','       Female','     9065'
'October','       Clothing','       Male','       4250'
'October','       Electronics','    Female','     9485'
'October','       Electronics','    Male','       8425'
'November','      Beauty','         Female','     4565'
'November','      Beauty','         Male','       5135'
'November','      Clothing','       Female','     7475'
'November','      Clothing','       Male','       7725'
'November','      Electronics','    Female','     2850'
'November','      Electronics',     Male','      7170'
'December','      Beauty','         Female',    '5850'
'December','      Beauty','         Male','      6550'
'December','      Clothing',       'Female','    6890'
'December','      Clothing',       'Male','      5180'
'December','      Electronics','    Female','    12565'
'December','      Electronics',    'Male','      7655'

--5. Which customer groups purchase the highest quantities in each category?
SELECT 
    `Product Category`,
    Gender,
    SUM(Quantity) AS total_quantity
FROM retail_sales_dataset
GROUP BY `Product Category`, Gender
ORDER BY `Product Category`, total_quantity DESC;
--Product Category. Gender.   Total quantity
--Beauty.           Female        418
--Beauty            Male          353
--Clothing          Male          453
--Clothing          Female        441
--Electronics       Female        439
--Electronics.      Male          410

--6. What is the average transaction amount by gender, category and month?
SELECT 
    MONTH(`Date`) AS month_number,
    MONTHNAME(`Date`) AS month_name,
    `Product Category`,
    Gender,
    AVG(`Total Amount`) AS average_transaction_amount
FROM retail_sales_dataset
GROUP BY 
    MONTH(`Date`),
    MONTHNAME(`Date`),
    `Product Category`,
    Gender
ORDER BY 
    month_number,
    `Product Category`,
    Gender;
--'1','January','Beauty','Female','587.8125'
'1','January','Beauty','Male','452.5000'
'1','January','Clothing','Female','670.4545'
'1','January','Clothing','Male','383.3333'
'1','January','Electronics','Female','611.1538'
'1','January','Electronics','Male','152.3077'
'2','February','Beauty','Female','300.0000'
'2','February','Beauty','Male','745.3571'
'2','February','Clothing','Female','447.5000'
'2','February','Clothing','Male','437.6190'
'2','February','Electronics','Female','452.0833'
'2','February','Electronics','Male','717.1429'
'3','March','Beauty','Female','560.3571'
'3','March','Beauty','Male','385.7143'
'3','March','Clothing','Female','221.9444'
'3','March','Clothing','Male','553.5000'
'3','March','Electronics','Female','164.4444'
'3','March','Electronics','Male','380.0000'
'4','April','Beauty','Female','324.4737'
'4','April','Beauty','Male','574.0000'
'4','April','Clothing','Female','364.5455'
'4','April','Clothing','Male','422.8571'
'4','April','Electronics','Female','346.1111'
'4','April','Electronics','Male','409.1667'
'5','May','Beauty','Female','497.8125'
'5','May','Beauty','Male','373.7500'
'5','May','Clothing','Female','540.6667'
'5','May','Clothing','Male','424.7727'
'5','May','Electronics','Female','561.0714'
'5','May','Electronics','Male','591.9231'
'6','June','Beauty','Female','574.5455'
'6','June','Beauty','Male','333.9286'
'6','June','Clothing','Female','239.6875'
'6','June','Clothing','Male','527.9167'
'6','June','Electronics','Female','560.0000'
'6','June','Electronics','Male','735.8333'
'7','July','Beauty','Female','645.3846'
'7','July','Beauty','Male','550.0000'
'7','July','Clothing','Female','445.8333'
'7','July','Clothing','Male','414.2857'
'7','July','Electronics','Female','262.0833'
'7','July','Electronics','Male','570.0000'
'8','August','Beauty','Female','350.0000'
'8','August','Beauty','Male','465.8333'
'8','August','Clothing','Female','523.2143'
'8','August','Clothing','Male','285.0000'
'8','August','Electronics','Female','439.7917'
'8','August','Electronics','Male','297.1429'
'9','September','Beauty','Female','275.0000'
'9','September','Beauty','Male','349.5455'
'9','September','Clothing','Female','705.4167'
'9','September','Clothing','Male','188.7500'
'9','September','Electronics','Female','399.6429'
'9','September','Electronics','Male','157.2727'
'10','October','Beauty','Female','575.0000'
'10','October','Beauty','Male','429.7059'
'10','October','Clothing','Female','697.3077'
'10','October','Clothing','Male','250.0000'
'10','October','Electronics','Female','592.8125'
'10','October','Electronics','Male','443.4211'
'11','November','Beauty','Female','326.0714'
'11','November','Beauty','Male','466.8182'
'11','November','Clothing','Female','498.3333'
'11','November','Clothing','Male','702.2727'
'11','November','Electronics','Female','285.0000'
'11','November','Electronics','Male','421.7647'
'12','December','Beauty','Female','365.6250'
'12','December','Beauty','Male','727.7778'
'12','December','Clothing','Female','492.1429'
'12','December','Clothing','Male','431.6667'
'12','December','Electronics','Female','502.6000'
'12','December','Electronics','Male','510.3333'

--7. Which products perform best by month and customer age group?
WITH product_performance AS (
    SELECT
        MONTH(`Date`) AS month_number,
        MONTHNAME(`Date`) AS month_name,

        CASE
            WHEN Age < 30 THEN 'Under 30'
            WHEN Age BETWEEN 30 AND 49 THEN '30-49'
            ELSE '50 and above'
        END AS age_group,

        `Product Category`,
        SUM(`Total Amount`) AS total_sales
    FROM retail_sales_dataset
    GROUP BY
        MONTH(`Date`),
        MONTHNAME(`Date`),
        age_group,
        `Product Category`
),

ranked_products AS (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY month_number, age_group
            ORDER BY total_sales DESC
        ) AS product_rank
    FROM product_performance
)

SELECT
    month_name,
    age_group,
    `Product Category`,
    total_sales
FROM ranked_products
WHERE product_rank = 1
ORDER BY month_number, age_group;
--'January','30-49','Beauty','9655'
'January','50 and above','Electronics','3205'
'January','Under 30','Clothing','4575'
'February','30-49','Electronics','6975'
'February','50 and above','Electronics','5850'
'February','Under 30','Clothing','8360'
'March','30-49','Clothing','4070'
'March','50 and above','Clothing','6230'
'March','Under 30','Clothing','4765'
'April','30-49','Clothing','10460'
'April','50 and above','Electronics','2510'
'April','Under 30','Clothing','2560'
'May','30-49','Electronics','10710'
'May','50 and above','Clothing','10160'
'May','Under 30','Beauty','4820'
'June','30-49','Electronics','6650'
'June','50 and above','Electronics','5700'
'June','Under 30','Clothing','5120'
'July','30-49','Clothing','5250'
'July','50 and above','Beauty','5490'
'July','Under 30','Beauty','7250'
'August','30-49','Beauty','3720'
'August','50 and above','Electronics','10540'
'August','Under 30','Clothing','2940'
'September','30-49','Beauty','4730'
'September','50 and above','Clothing','4340'
'September','Under 30','Electronics','3965'
'October','30-49','Beauty','7520'
'October','50 and above','Electronics','8855'
'October','Under 30','Electronics','4635'
'November','30-49','Electronics','4600'
'November','50 and above','Clothing','4850'
'November','Under 30','Clothing','5900'
'December','30-49','Beauty','10180'
'December','50 and above','Electronics','9550'
'December','Under 30','Clothing','2480'

--8. How do quantity and price affect total sales by category?
SELECT
    `Product Category`,
    SUM(Quantity) AS total_quantity,
    AVG(`Price per Unit`) AS average_price,
    SUM(`Total Amount`) AS total_sales
FROM retail_sales_dataset
GROUP BY `Product Category`
ORDER BY total_sales DESC;
--Product category.  total_quantity. average_price  total_sales
--Electronics           849          181.9006        156905
--Clothing              894          174.2877        155580
--Beauty                771          184.0554        143515

--9. Which categories generate the highest revenue among different age groups and genders?
SELECT
    CASE
        WHEN Age < 30 THEN 'Under 30'
        WHEN Age BETWEEN 30 AND 49 THEN '30-49'
        ELSE '50 and above'
    END AS age_group,
    Gender,
    `Product Category`,
    SUM(`Total Amount`) AS total_revenue
FROM retail_sales_dataset
GROUP BY
    age_group,
    Gender,
    `Product Category`
ORDER BY
    age_group,
    Gender,
    total_revenue DESC;

--'30-49','Female','Beauty','35170'
'30-49','Female','Clothing','31970'
'30-49','Female','Electronics','30410'
'30-49','Male','Beauty','32860'
'30-49','Male','Clothing','30390'
'30-49','Male','Electronics','28890'
'50 and above','Female','Electronics','26670'
'50 and above','Female','Clothing','25085'
'50 and above','Female','Beauty','20010'
'50 and above','Male','Electronics','35330'
'50 and above','Male','Clothing','21985'
'50 and above','Male','Beauty','14075'
'Under 30','Female','Clothing','24220'
'Under 30','Female','Electronics','19655'
'Under 30','Female','Beauty','19650'
'Under 30','Male','Clothing','21930'
'Under 30','Male','Beauty','21750'
'Under 30','Male','Electronics','15950'

--10.What are the top five products by revenue within each category and month?
WITH category_revenue AS (
    SELECT
        MONTH(`Date`) AS month_number,
        MONTHNAME(`Date`) AS month_name,
        `Product Category`,
        SUM(`Total Amount`) AS total_revenue
    FROM retail_sales_dataset
    GROUP BY
        MONTH(`Date`),
        MONTHNAME(`Date`),
        `Product Category`
),

ranked_categories AS (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY month_number
            ORDER BY total_revenue DESC
        ) AS revenue_rank
    FROM category_revenue
)

SELECT
    month_name,
    `Product Category`,
    total_revenue,
    revenue_rank
FROM ranked_categories
WHERE revenue_rank <= 3
ORDER BY
    month_number,
    revenue_rank;
--'January','Beauty','13930','1'
'January','Clothing','13125','2'
'January','Electronics','9925','3'
'February','Electronics','15465','1'
'February','Clothing','14560','2'
'February','Beauty','14035','3'
'March','Clothing','15065','1'
'March','Beauty','10545','2'
'March','Electronics','3380','3'
'April','Clothing','13940','1'
'April','Beauty','11905','2'
'April','Electronics','8025','3'
'May','Electronics','23245','1'
'May','Clothing','17455','2'
'May','Beauty','12450','3'
'June','Electronics','15550','1'
'June','Beauty','10995','2'
'June','Clothing','10170','3'
'July','Beauty','16090','1'
'July','Electronics','11125','2'
'July','Clothing','8250','3'
'August','Electronics','14715','1'
'August','Clothing','12455','2'
'August','Beauty','9790','3'
'September','Clothing','9975','1'
'September','Electronics','7325','2'
'September','Beauty','6320','3'
'October','Electronics','17910','1'
'October','Beauty','15355','2'
'October','Clothing','13315','3'
'November','Clothing','15200','1'
'November','Electronics','10020','2'
'November','Beauty','9700','3'
'December','Electronics','20220','1'
'December','Beauty','12400','2'
'December','Clothing','12070','3'

