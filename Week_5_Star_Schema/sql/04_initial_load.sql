-- 04_initial_load.sql : day-1 load. 8 zones valid from 2026-01-01, trips Jan-Jun 2026.
USE trips_dw;
SET SESSION cte_max_recursion_depth = 5000;

TRUNCATE stg_zone;
INSERT INTO stg_zone VALUES
 (1,'Midtown',          'Manhattan',    'Yellow Zone'),
 (2,'Downtown',         'Manhattan',    'Yellow Zone'),
 (3,'Williamsburg',     'Brooklyn',     'Boro Zone'),
 (4,'Harbor Point',     'Brooklyn',     'Boro Zone'),
 (5,'Astoria',          'Queens',       'Boro Zone'),
 (6,'Airport Terminal', 'Queens',       'Yellow Zone'),
 (7,'Riverdale',        'Bronx',        'Boro Zone'),
 (8,'St. George',       'Staten Island','Boro Zone');

CALL sp_load_dim_zone('2026-01-01');

-- deterministic synthetic trips: 240 trips between 2026-01-01 and 2026-06-30
TRUNCATE stg_trips;
INSERT INTO stg_trips
WITH RECURSIVE n AS (SELECT 1 AS i UNION ALL SELECT i+1 FROM n WHERE i < 240)
SELECT i,
  TIMESTAMP(DATE('2026-01-01') + INTERVAL MOD(i*7,181) DAY, MAKETIME(MOD(i*5,24), MOD(i*11,60), 0)),
  TIMESTAMP(DATE('2026-01-01') + INTERVAL MOD(i*7,181) DAY, MAKETIME(MOD(i*5,24), MOD(i*11,60), 0))
      + INTERVAL (8 + MOD(i*13,40)) MINUTE,
  1 + MOD(i*3,8), 1 + MOD(i*5+2,8), 1 + MOD(i,4),
  1 + MOD(i,5), ROUND(1 + MOD(i*17,120)/10, 2),
  ROUND(6 + MOD(i*17,120)*0.9, 2), ROUND(MOD(i*7,90)/10, 2)
FROM n;

CALL sp_load_fact_trips();

SELECT zone_key, zone_id, zone_name, borough, service_zone, effective_start_date, effective_end_date, is_current, version_no
FROM dim_zone ORDER BY zone_id, version_no;
SELECT COUNT(*) AS fact_rows FROM fact_trips;
