-- 01_create_schema.sql : database + star schema (1 fact, 3 dimensions) + staging
DROP DATABASE IF EXISTS trips_dw;
CREATE DATABASE trips_dw CHARACTER SET utf8mb4;
USE trips_dw;

-- ---------- DIMENSION 1: DATE ----------
CREATE TABLE dim_date (
  date_key      INT          NOT NULL PRIMARY KEY,   -- yyyymmdd
  full_date     DATE         NOT NULL UNIQUE,
  year_num      SMALLINT     NOT NULL,
  quarter_num   TINYINT      NOT NULL,
  month_num     TINYINT      NOT NULL,
  month_name    VARCHAR(10)  NOT NULL,
  day_of_month  TINYINT      NOT NULL,
  day_of_week   TINYINT      NOT NULL,               -- 1=Sun .. 7=Sat
  day_name      VARCHAR(10)  NOT NULL,
  is_weekend    TINYINT(1)   NOT NULL
) ENGINE=InnoDB;

-- ---------- DIMENSION 2: PAYMENT TYPE ----------
CREATE TABLE dim_payment_type (
  payment_type_key  TINYINT      NOT NULL AUTO_INCREMENT PRIMARY KEY,
  payment_code      TINYINT      NOT NULL UNIQUE,
  payment_desc      VARCHAR(30)  NOT NULL
) ENGINE=InnoDB;

-- ---------- DIMENSION 3: ZONE  (SCD TYPE 2) ----------
CREATE TABLE dim_zone (
  zone_key             INT          NOT NULL AUTO_INCREMENT PRIMARY KEY, -- surrogate key (one per VERSION)
  zone_id              INT          NOT NULL,                            -- natural / business key
  zone_name            VARCHAR(60)  NOT NULL,
  borough              VARCHAR(30)  NOT NULL,
  service_zone         VARCHAR(30)  NOT NULL,
  effective_start_date DATE         NOT NULL,
  effective_end_date   DATE         NOT NULL DEFAULT '9999-12-31',
  is_current           TINYINT(1)   NOT NULL DEFAULT 1,
  version_no           INT          NOT NULL DEFAULT 1,
  UNIQUE KEY uq_zone_version (zone_id, version_no),
  KEY ix_zone_lookup (zone_id, effective_start_date, effective_end_date)
) ENGINE=InnoDB;

-- ---------- FACT: TRIPS ----------
CREATE TABLE fact_trips (
  trip_key          BIGINT        NOT NULL AUTO_INCREMENT PRIMARY KEY,
  trip_id           INT           NOT NULL UNIQUE,         -- degenerate dimension (source id)
  pickup_date_key   INT           NOT NULL,
  pickup_zone_key   INT           NOT NULL,                -- role-playing dim_zone
  dropoff_zone_key  INT           NOT NULL,                -- role-playing dim_zone
  payment_type_key  TINYINT       NOT NULL,
  pickup_datetime   DATETIME      NOT NULL,
  dropoff_datetime  DATETIME      NOT NULL,
  passenger_count   TINYINT       NOT NULL,
  trip_distance_mi  DECIMAL(6,2)  NOT NULL,
  trip_duration_min INT           NOT NULL,
  fare_amount       DECIMAL(8,2)  NOT NULL,
  tip_amount        DECIMAL(8,2)  NOT NULL,
  total_amount      DECIMAL(8,2)  NOT NULL,
  CONSTRAINT fk_f_date  FOREIGN KEY (pickup_date_key)  REFERENCES dim_date(date_key),
  CONSTRAINT fk_f_pz    FOREIGN KEY (pickup_zone_key)  REFERENCES dim_zone(zone_key),
  CONSTRAINT fk_f_dz    FOREIGN KEY (dropoff_zone_key) REFERENCES dim_zone(zone_key),
  CONSTRAINT fk_f_pay   FOREIGN KEY (payment_type_key) REFERENCES dim_payment_type(payment_type_key)
) ENGINE=InnoDB;

-- ---------- STAGING ----------
CREATE TABLE stg_zone (
  zone_id INT PRIMARY KEY, zone_name VARCHAR(60), borough VARCHAR(30), service_zone VARCHAR(30)
);
CREATE TABLE stg_trips (
  trip_id INT PRIMARY KEY, pickup_ts DATETIME, dropoff_ts DATETIME,
  pickup_zone_id INT, dropoff_zone_id INT, payment_code TINYINT,
  passenger_count TINYINT, trip_distance_mi DECIMAL(6,2),
  fare_amount DECIMAL(8,2), tip_amount DECIMAL(8,2)
);
SHOW TABLES;
