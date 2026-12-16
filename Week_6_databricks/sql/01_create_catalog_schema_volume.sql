-- 01_create_catalog_schema_volume.sql
-- Run in the Databricks SQL editor (SQL warehouse) or a notebook on UC-enabled compute.
-- Needs privileges: CREATE CATALOG on the metastore (metastore admin / workspace admin).

-- 1) Catalog
-- If your metastore has no default storage you must add:  MANAGED LOCATION 'abfss://...' / 's3://...' / 'gs://...'
CREATE CATALOG IF NOT EXISTS trips_catalog
  COMMENT 'Catalog for the trips assignment';

-- 2) Schema (database) inside the catalog
CREATE SCHEMA IF NOT EXISTS trips_catalog.raw
  COMMENT 'Raw landing area for trip files';

-- 3) Managed volume: Unity Catalog governed storage for non-tabular files (CSV, JSON, images...)
CREATE VOLUME IF NOT EXISTS trips_catalog.raw.landing
  COMMENT 'Managed volume holding uploaded trip CSV files';

-- Verify
SHOW CATALOGS LIKE 'trips_catalog';
SHOW SCHEMAS IN trips_catalog;
SHOW VOLUMES IN trips_catalog.raw;
DESCRIBE VOLUME trips_catalog.raw.landing;
