-- 06_analytics_queries.sql : star-join queries and data-quality checks
USE trips_dw;

-- Q1. Trips & revenue per month and payment type
SELECT d.month_num, d.month_name, p.payment_desc,
       COUNT(*) AS trips, ROUND(SUM(f.total_amount),2) AS revenue
FROM fact_trips f
JOIN dim_date d ON d.date_key = f.pickup_date_key
JOIN dim_payment_type p ON p.payment_type_key = f.payment_type_key
GROUP BY d.month_num, d.month_name, p.payment_desc
ORDER BY d.month_num, revenue DESC;

-- Q2. Top pickup zones (current name)
SELECT cz.zone_name, COUNT(*) AS trips, ROUND(SUM(f.total_amount),2) AS revenue, ROUND(AVG(f.trip_distance_mi),2) AS avg_miles
FROM fact_trips f
JOIN dim_zone z  ON z.zone_key = f.pickup_zone_key
JOIN dim_zone cz ON cz.zone_id = z.zone_id AND cz.is_current = 1
GROUP BY cz.zone_name ORDER BY trips DESC;

-- Q3. SCD2 payoff: borough AS-WAS (version valid at trip time) vs AS-IS (today's borough)
-- Zone 4 moved Brooklyn -> Queens on 2026-07-01. History must keep its old trips under Brooklyn.
SELECT 'AS-WAS (historical)' AS view_type, z.borough, COUNT(*) AS pickups, ROUND(SUM(f.total_amount),2) AS revenue
FROM fact_trips f JOIN dim_zone z ON z.zone_key = f.pickup_zone_key
GROUP BY z.borough
UNION ALL
SELECT 'AS-IS (current)', cz.borough, COUNT(*), ROUND(SUM(f.total_amount),2)
FROM fact_trips f JOIN dim_zone z ON z.zone_key = f.pickup_zone_key
JOIN dim_zone cz ON cz.zone_id = z.zone_id AND cz.is_current = 1
GROUP BY cz.borough
ORDER BY view_type, borough;

-- Q4. Zone 4 (Harbor Point) pickups split by version
SELECT z.zone_name, z.borough, z.version_no, z.effective_start_date, z.effective_end_date, COUNT(f.trip_key) AS pickups
FROM dim_zone z LEFT JOIN fact_trips f ON f.pickup_zone_key = z.zone_key
WHERE z.zone_id = 4 GROUP BY z.zone_key, z.zone_name, z.borough, z.version_no, z.effective_start_date, z.effective_end_date;

-- Q5. Weekday vs weekend
SELECT IF(d.is_weekend,'Weekend','Weekday') AS day_type, COUNT(*) AS trips,
       ROUND(AVG(f.fare_amount),2) AS avg_fare, ROUND(AVG(f.tip_amount),2) AS avg_tip
FROM fact_trips f JOIN dim_date d ON d.date_key = f.pickup_date_key GROUP BY day_type;

-- Q6. Top 5 pickup -> dropoff routes (role-playing dimension)
SELECT pz.zone_name AS pickup_zone, dz.zone_name AS dropoff_zone, COUNT(*) AS trips
FROM fact_trips f JOIN dim_zone pz ON pz.zone_key = f.pickup_zone_key
JOIN dim_zone dz ON dz.zone_key = f.dropoff_zone_key
GROUP BY pz.zone_name, dz.zone_name ORDER BY trips DESC, pickup_zone LIMIT 5;

-- ===== DATA QUALITY / SCD2 INTEGRITY CHECKS (every 'issues' value should be 0) =====
SELECT 'zones with != 1 current row' AS check_name, COUNT(*) AS issues FROM
  (SELECT zone_id FROM dim_zone GROUP BY zone_id HAVING SUM(is_current) <> 1) x
UNION ALL
SELECT 'overlapping version date ranges', COUNT(*) FROM dim_zone a JOIN dim_zone b
  ON a.zone_id=b.zone_id AND a.version_no<b.version_no
  AND a.effective_start_date <= b.effective_end_date AND b.effective_start_date <= a.effective_end_date
UNION ALL
SELECT 'current rows not open-ended', COUNT(*) FROM dim_zone WHERE is_current=1 AND effective_end_date<>'9999-12-31'
UNION ALL
SELECT 'fact pickup zone version not valid on trip date', COUNT(*) FROM fact_trips f
  JOIN dim_zone z ON z.zone_key=f.pickup_zone_key
  WHERE DATE(f.pickup_datetime) NOT BETWEEN z.effective_start_date AND z.effective_end_date
UNION ALL
SELECT 'staging trips missing from fact', COUNT(*) FROM stg_trips s WHERE NOT EXISTS (SELECT 1 FROM fact_trips f WHERE f.trip_id=s.trip_id);

SELECT (SELECT COUNT(*) FROM fact_trips) AS fact_trips_rows, (SELECT COUNT(*) FROM dim_zone) AS dim_zone_rows,
       (SELECT COUNT(*) FROM dim_date) AS dim_date_rows, (SELECT COUNT(*) FROM dim_payment_type) AS dim_payment_rows;
