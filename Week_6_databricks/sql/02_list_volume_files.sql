-- 02_list_volume_files.sql
-- Run AFTER you have uploaded the files (see docs/upload_files_to_volume.md).
-- Volume path pattern: /Volumes/<catalog>/<schema>/<volume>/<path>
LIST 'trips_catalog/raw/Volumes/landing/';
LIST 'trips_catalog/raw/Volumes/landing/trips.csv/';
