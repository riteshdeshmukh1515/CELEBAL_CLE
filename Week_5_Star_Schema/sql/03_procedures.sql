-- 03_procedures.sql : SCD Type 2 loader for dim_zone + fact loader
USE trips_dw;
DROP PROCEDURE IF EXISTS sp_load_dim_zone;
DROP PROCEDURE IF EXISTS sp_load_fact_trips;
DELIMITER $$

/* SCD TYPE 2 on dim_zone.
   p_effective_date = date the change becomes valid in the business.
   Step 1: close the current row of every zone whose tracked attributes changed.
   Step 2: insert a new current row for changed zones AND brand-new zones.
   Unchanged zones are left untouched.  <=> makes the comparison NULL-safe. */
CREATE PROCEDURE sp_load_dim_zone(IN p_effective_date DATE)
BEGIN
  DECLARE v_closed INT DEFAULT 0;
  DECLARE v_new    INT DEFAULT 0;

  UPDATE dim_zone d
  JOIN stg_zone s ON s.zone_id = d.zone_id
  SET d.effective_end_date = p_effective_date - INTERVAL 1 DAY,
      d.is_current = 0
  WHERE d.is_current = 1
    AND NOT (d.zone_name    <=> s.zone_name
         AND d.borough      <=> s.borough
         AND d.service_zone <=> s.service_zone);
  SET v_closed = ROW_COUNT();

  INSERT INTO dim_zone (zone_id, zone_name, borough, service_zone,
                        effective_start_date, effective_end_date, is_current, version_no)
  SELECT s.zone_id, s.zone_name, s.borough, s.service_zone,
         p_effective_date, '9999-12-31', 1,
         COALESCE((SELECT MAX(x.version_no) FROM dim_zone x WHERE x.zone_id = s.zone_id), 0) + 1
  FROM stg_zone s
  LEFT JOIN dim_zone d ON d.zone_id = s.zone_id AND d.is_current = 1
  WHERE d.zone_key IS NULL;
  SET v_new = ROW_COUNT();

  SELECT p_effective_date AS effective_date, v_closed AS versions_closed, v_new AS versions_inserted;
END$$

/* Loads new trips. Each trip is tied to the zone VERSION that was valid
   on the trip's pickup date (point-in-time surrogate key lookup). */
CREATE PROCEDURE sp_load_fact_trips()
BEGIN
  INSERT INTO fact_trips (trip_id, pickup_date_key, pickup_zone_key, dropoff_zone_key,
        payment_type_key, pickup_datetime, dropoff_datetime, passenger_count,
        trip_distance_mi, trip_duration_min, fare_amount, tip_amount, total_amount)
  SELECT t.trip_id,
         YEAR(t.pickup_ts)*10000 + MONTH(t.pickup_ts)*100 + DAY(t.pickup_ts),
         pz.zone_key, dz.zone_key, p.payment_type_key,
         t.pickup_ts, t.dropoff_ts, t.passenger_count, t.trip_distance_mi,
         TIMESTAMPDIFF(MINUTE, t.pickup_ts, t.dropoff_ts),
         t.fare_amount, t.tip_amount, t.fare_amount + t.tip_amount
  FROM stg_trips t
  JOIN dim_zone pz ON pz.zone_id = t.pickup_zone_id
       AND DATE(t.pickup_ts) BETWEEN pz.effective_start_date AND pz.effective_end_date
  JOIN dim_zone dz ON dz.zone_id = t.dropoff_zone_id
       AND DATE(t.pickup_ts) BETWEEN dz.effective_start_date AND dz.effective_end_date
  JOIN dim_payment_type p ON p.payment_code = t.payment_code
  WHERE NOT EXISTS (SELECT 1 FROM fact_trips f WHERE f.trip_id = t.trip_id);
  SELECT ROW_COUNT() AS trips_loaded;
END$$
DELIMITER ;
SHOW PROCEDURE STATUS WHERE Db='trips_dw';
