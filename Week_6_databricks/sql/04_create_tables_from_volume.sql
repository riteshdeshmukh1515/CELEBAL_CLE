-- 04_create_tables_from_volume.sql : turn the files into governed Delta tables
USE CATALOG trips_catalog;
CREATE SCHEMA IF NOT EXISTS curated COMMENT 'Cleaned Delta tables';

CREATE OR REPLACE TABLE curated.trips AS
SELECT CAST(trip_id AS INT) trip_id,
       CAST(pickup_ts AS TIMESTAMP) pickup_ts, CAST(dropoff_ts AS TIMESTAMP) dropoff_ts,
       CAST(pickup_zone_id AS INT) pickup_zone_id, CAST(dropoff_zone_id AS INT) dropoff_zone_id,
       CAST(payment_code AS INT) payment_code, CAST(passenger_count AS INT) passenger_count,
       CAST(trip_distance_mi AS DECIMAL(6,2)) trip_distance_mi,
       CAST(fare_amount AS DECIMAL(8,2)) fare_amount, CAST(tip_amount AS DECIMAL(8,2)) tip_amount
FROM read_files('/Volumes/trips_catalog/raw/landing/trips/trips.csv', format => 'csv', header => true);

CREATE OR REPLACE TABLE curated.zones AS
SELECT CAST(zone_id AS INT) zone_id, zone_name, borough, service_zone
FROM read_files('/Volumes/trips_catalog/raw/landing/zones/zones.csv', format => 'csv', header => true);

CREATE OR REPLACE TABLE curated.payment_types AS
SELECT CAST(payment_code AS INT) payment_code, payment_desc
FROM read_files('/Volumes/trips_catalog/raw/landing/payment_types/payment_types.csv', format => 'csv', header => true);

SELECT 'trips' t, COUNT(*) n FROM curated.trips
UNION ALL SELECT 'zones', COUNT(*) FROM curated.zones
UNION ALL SELECT 'payment_types', COUNT(*) FROM curated.payment_types;
