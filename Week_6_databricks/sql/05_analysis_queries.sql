-- 05_analysis_queries.sql : queries on the curated tables (save these in the SQL editor)
USE CATALOG trips_catalog; USE SCHEMA curated;

-- Revenue by month and payment type
SELECT date_format(t.pickup_ts,'yyyy-MM') AS year_month, p.payment_desc,
       COUNT(*) trips, ROUND(SUM(t.fare_amount + t.tip_amount),2) revenue
FROM trips t JOIN payment_types p USING (payment_code)
GROUP BY 1,2 ORDER BY 1, revenue DESC;

-- Top pickup zones
SELECT z.zone_name, z.borough, COUNT(*) trips, ROUND(AVG(t.trip_distance_mi),2) avg_miles
FROM trips t JOIN zones z ON z.zone_id = t.pickup_zone_id
GROUP BY 1,2 ORDER BY trips DESC;

-- Weekday vs weekend
SELECT CASE WHEN dayofweek(pickup_ts) IN (1,7) THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       COUNT(*) trips, ROUND(AVG(fare_amount),2) avg_fare, ROUND(AVG(tip_amount),2) avg_tip
FROM trips GROUP BY 1;
