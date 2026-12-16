-- 03_query_files_in_volume.sql : query the files directly (no table needed) in the SQL editor
-- Uploaded layout expected:
--   /Volumes/trips_catalog/raw/landing/trips/trips.csv
--   /Volumes/trips_catalog/raw/landing/zones/zones.csv
--   /Volumes/trips_catalog/raw/landing/payment_types/payment_types.csv

-- A) Preview raw trips with read_files (schema inferred from the header)
SELECT * FROM read_files(
  '/Volumes/trips_catalog/raw/landing/trips/trips.csv',
  format => 'csv', header => true
) LIMIT 10;

-- B) Same file with a short-hand path query
SELECT * FROM csv.`/Volumes/trips_catalog/raw/landing/zones/zones.csv` LIMIT 10;

-- C) Aggregate directly on the file
SELECT payment_code, COUNT(*) AS trips, ROUND(SUM(fare_amount + tip_amount), 2) AS revenue
FROM read_files('/Volumes/trips_catalog/raw/landing/trips/trips.csv', format => 'csv', header => true)
GROUP BY payment_code
ORDER BY payment_code;

-- D) Join two files in the volume
SELECT z.borough, COUNT(*) AS pickups, ROUND(SUM(t.fare_amount), 2) AS fare
FROM read_files('/Volumes/trips_catalog/raw/landing/trips/trips.csv', format => 'csv', header => true) t
JOIN read_files('/Volumes/trips_catalog/raw/landing/zones/zones.csv', format => 'csv', header => true) z
  ON z.zone_id = t.pickup_zone_id
GROUP BY z.borough
ORDER BY pickups DESC;
