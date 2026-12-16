-- 05_scd2_change_demo.sql : zone master data changes on 2026-07-01 -> SCD Type 2 in action
USE trips_dw;
SET SESSION cte_max_recursion_depth = 5000;

-- Source system now says:
--   zone 4  Harbor Point : borough Brooklyn -> Queens   (boundary reclassification)
--   zone 6  Airport Terminal : service_zone Yellow Zone -> Airports
--   zone 9  Tech Park : brand-new zone
--   all other zones unchanged
TRUNCATE stg_zone;
INSERT INTO stg_zone VALUES
 (1,'Midtown',          'Manhattan',    'Yellow Zone'),
 (2,'Downtown',         'Manhattan',    'Yellow Zone'),
 (3,'Williamsburg',     'Brooklyn',     'Boro Zone'),
 (4,'Harbor Point',     'Queens',       'Boro Zone'),
 (5,'Astoria',          'Queens',       'Boro Zone'),
 (6,'Airport Terminal', 'Queens',       'Airports'),
 (7,'Riverdale',        'Bronx',        'Boro Zone'),
 (8,'St. George',       'Staten Island','Boro Zone'),
 (9,'Tech Park',        'Queens',       'Boro Zone');

CALL sp_load_dim_zone('2026-07-01');

-- Re-running with the same data must change nothing (idempotent)
CALL sp_load_dim_zone('2026-07-01');

-- New trips (Jul-Aug 2026): 120 trips, ids 241..360
TRUNCATE stg_trips;
INSERT INTO stg_trips
WITH RECURSIVE n AS (SELECT 241 AS i UNION ALL SELECT i+1 FROM n WHERE i < 360)
SELECT i,
  TIMESTAMP(DATE('2026-07-01') + INTERVAL MOD(i*7,62) DAY, MAKETIME(MOD(i*5,24), MOD(i*11,60), 0)),
  TIMESTAMP(DATE('2026-07-01') + INTERVAL MOD(i*7,62) DAY, MAKETIME(MOD(i*5,24), MOD(i*11,60), 0))
      + INTERVAL (8 + MOD(i*13,40)) MINUTE,
  1 + MOD(i*3,9), 1 + MOD(i*5+2,9), 1 + MOD(i,4),
  1 + MOD(i,5), ROUND(1 + MOD(i*17,120)/10, 2),
  ROUND(6 + MOD(i*17,120)*0.9, 2), ROUND(MOD(i*7,90)/10, 2)
FROM n;

CALL sp_load_fact_trips();

-- Full history of the zones that changed (old rows kept, closed; new rows current)
SELECT zone_key, zone_id, zone_name, borough, service_zone, effective_start_date, effective_end_date, is_current, version_no
FROM dim_zone WHERE zone_id IN (4,6,9) ORDER BY zone_id, version_no;

-- Whole dimension
SELECT zone_key, zone_id, zone_name, borough, service_zone, effective_start_date, effective_end_date, is_current, version_no
FROM dim_zone ORDER BY zone_id, version_no;
