-- 02_load_static_dims.sql : dim_date (all of 2026) and dim_payment_type
USE trips_dw;
SET SESSION cte_max_recursion_depth = 5000;

INSERT INTO dim_date
WITH RECURSIVE d AS (
  SELECT DATE('2026-01-01') AS dt
  UNION ALL SELECT dt + INTERVAL 1 DAY FROM d WHERE dt < '2026-12-31'
)
SELECT YEAR(dt)*10000 + MONTH(dt)*100 + DAY(dt), dt, YEAR(dt), QUARTER(dt), MONTH(dt),
       MONTHNAME(dt), DAY(dt), DAYOFWEEK(dt), DAYNAME(dt),
       IF(DAYOFWEEK(dt) IN (1,7),1,0)
FROM d;

INSERT INTO dim_payment_type (payment_code, payment_desc) VALUES
 (1,'Credit card'),(2,'Cash'),(3,'Digital wallet'),(4,'No charge / dispute');

SELECT COUNT(*) AS dim_date_rows, MIN(full_date) AS first_day, MAX(full_date) AS last_day FROM dim_date;
SELECT * FROM dim_payment_type;
