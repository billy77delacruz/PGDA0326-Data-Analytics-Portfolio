CREATE DATABASE IF NOT EXISTS hotel_booking_analysis;

SELECT COUNT(*) AS total_records
FROM hotel_booking_analysis.hotel_bookings;

SELECT COUNT(DISTINCT hotel, arrival_date_year,
arrival_date_month, arrival_date_day_of_month,
lead_time, is_canceled) AS distinct_combinations
FROM hotel_booking_analysis.hotel_bookings;

SHOW COLUMNS FROM hotel_booking_analysis.hotel_bookings;

SHOW VARIABLES LIKE 'local_infile';

SHOW VARIABLES LIKE 'secure_file_priv'; 

SHOW VARIABLES LIKE 'datadir';  

CREATE TABLE IF NOT EXISTS hotel_booking_analysis.hotel_bookings_staging
LIKE hotel_booking_analysis.hotel_bookings;

SELECT COUNT(*) AS staging_records
FROM hotel_booking_analysis.hotel_bookings_staging;

SHOW GRANTS FOR CURRENT_USER();

SELECT CURRENT_USER() AS mysql_user,
       (SELECT COUNT(*)
        FROM information_schema.USER_PRIVILEGES
        WHERE PRIVILEGE_TYPE = 'FILE'
          AND GRANTEE = CONCAT(
              CHAR(39), SUBSTRING_INDEX(CURRENT_USER(), '@', 1),
              CHAR(39), '@', CHAR(39),
              SUBSTRING_INDEX(CURRENT_USER(), '@', -1), CHAR(39)
          )) AS has_file_privilege;
          
SHOW VARIABLES LIKE 'secure_file_priv';

SELECT LOAD_FILE(
'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'
) IS NOT NULL AS file_readable;

SELECT LEFT(
  LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'),
  1000
) AS csv_preview;

SELECT CONVERT(
    LEFT(
        LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'),
        1000
    ) USING utf8mb4
) AS csv_header_preview;

SELECT CONVERT(
  SUBSTRING_INDEX(
    LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'),
    CHAR(10), 1
  ) USING utf8mb4
) AS csv_column_headings;

SELECT ORDINAL_POSITION, COLUMN_NAME
FROM information_schema.COLUMNS
WHERE TABLE_SCHEMA = 'hotel_booking_analysis'
  AND TABLE_NAME = 'hotel_bookings_staging'
ORDER BY ORDINAL_POSITION;

WITH RECURSIVE csv_columns AS (
    SELECT 1 AS position,
           SUBSTRING_INDEX(
             SUBSTRING_INDEX(
               CONVERT(SUBSTRING_INDEX(
                 LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'),
                 CHAR(10), 1
               ) USING utf8mb4),
               ',', 1
             ), ',', -1
           ) AS csv_column
    UNION ALL
    SELECT position + 1,
           SUBSTRING_INDEX(
             SUBSTRING_INDEX(
               CONVERT(SUBSTRING_INDEX(
                 LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'),
                 CHAR(10), 1
               ) USING utf8mb4),
               ',', position + 1
             ), ',', -1
           )
    FROM csv_columns
    WHERE position < 32
)
SELECT c.position, c.csv_column,
       t.COLUMN_NAME AS table_column,
       IF(TRIM(BOTH '\r' FROM c.csv_column) = t.COLUMN_NAME,
          'MATCH', 'MISMATCH') AS comparison
FROM csv_columns c
LEFT JOIN information_schema.COLUMNS t
  ON t.TABLE_SCHEMA = 'hotel_booking_analysis'
 AND t.TABLE_NAME = 'hotel_bookings_staging'
 AND t.ORDINAL_POSITION = c.position
ORDER BY c.position;

SELECT HEX(
  LEFT(
    LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'),
    4
  )
) AS file_start_hex;

LOAD DATA INFILE
'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'
INTO TABLE hotel_booking_analysis.hotel_bookings_staging
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
hotel, is_canceled, lead_time, arrival_date_year,
arrival_date_month, arrival_date_week_number,
arrival_date_day_of_month, stays_in_weekend_nights,
stays_in_week_nights, adults, @children,
babies, meal, country, market_segment,
distribution_channel, is_repeated_guest,
previous_cancellations, previous_bookings_not_canceled,
reserved_room_type, assigned_room_type, booking_changes,
deposit_type, agent, company, days_in_waiting_list,
customer_type, adr, required_car_parking_spaces,
total_of_special_requests, reservation_status,
reservation_status_date)
SET children = CASE
    WHEN TRIM(@children) IN ('NA', '') THEN NULL
    ELSE CAST(@children AS UNSIGNED)
END;

SELECT COUNT(*) AS total_imported_records
FROM hotel_booking_analysis.hotel_bookings_staging;

SELECT COUNT(*) AS staging_records
FROM hotel_booking_analysis.hotel_bookings_staging;

SELECT HEX(
  SUBSTRING(
    LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv'),
    LOCATE(
      CHAR(10),
      LOAD_FILE('C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/archive (2)/hotel_bookings.csv')
    ) - 1,
    2
  )
) AS line_ending_hex;

SELECT
    COUNT(*) AS total_bookings,
    COUNT(*) - COUNT(children) AS missing_children,
    COUNT(children) AS valid_children
FROM hotel_booking_analysis.hotel_bookings_staging;

SELECT
    COUNT(*) AS total_bookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled_bookings,
    SUM(CASE WHEN is_canceled = 0 THEN 1 ELSE 0 END) AS not_cancelled,
    ROUND(100.0 * AVG(is_canceled), 2) AS cancellation_rate_percent
FROM hotel_booking_analysis.hotel_bookings_staging;

SELECT
    hotel,
    COUNT(*) AS total_bookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled_bookings,
    ROUND(100.0 * AVG(is_canceled), 2) AS cancellation_rate_percent
FROM hotel_booking_analysis.hotel_bookings_staging
GROUP BY hotel
ORDER BY cancellation_rate_percent DESC;

SELECT
    CASE
        WHEN lead_time <= 30 THEN '0-30 days'
        WHEN lead_time <= 90 THEN '31-90 days'
        WHEN lead_time <= 180 THEN '91-180 days'
        ELSE '181+ days'
    END AS lead_time_group,
    COUNT(*) AS total_bookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled_bookings,
    ROUND(100.0 * AVG(is_canceled), 2) AS cancellation_rate_percent
FROM hotel_booking_analysis.hotel_bookings_staging
GROUP BY lead_time_group
ORDER BY MIN(lead_time);

SELECT
    arrival_date_month,
    COUNT(*) AS total_bookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled_bookings,
    ROUND(100.0 * AVG(is_canceled), 2) AS cancellation_rate_percent
FROM hotel_booking_analysis.hotel_bookings_staging
GROUP BY arrival_date_month
ORDER BY FIELD(arrival_date_month,
    'January', 'February', 'March', 'April',
    'May', 'June', 'July', 'August',
    'September', 'October', 'November', 'December');
    
    SELECT
    customer_type,
    COUNT(*) AS total_bookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled_bookings,
    ROUND(100.0 * AVG(is_canceled), 2) AS cancellation_rate_percent
FROM hotel_booking_analysis.hotel_bookings_staging
GROUP BY customer_type
ORDER BY cancellation_rate_percent DESC;

SELECT
    COUNT(*) AS total_bookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled,
    SUM(CASE WHEN is_canceled = 0 THEN 1 ELSE 0 END) AS not_cancelled,
    SUM(CASE
        WHEN is_canceled IS NULL
          OR is_canceled NOT IN (0, 1)
        THEN 1 ELSE 0
    END) AS invalid_statuses
FROM hotel_booking_analysis.hotel_bookings_staging;

SHOW CREATE TABLE hotel_booking_analysis.hotel_bookings_staging;