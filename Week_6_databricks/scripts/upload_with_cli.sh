#!/usr/bin/env bash
# Upload the data files to the UC volume with the Databricks CLI (v0.200+).
# Prereq:  databricks auth login --host https://<your-workspace>.cloud.databricks.com
set -euo pipefail
cd "$(dirname "$0")/.."
VOL="dbfs:/Volumes/trips_catalog/raw/landing"
for n in trips zones payment_types; do
  databricks fs mkdir "$VOL/$n"
  databricks fs cp "data/$n.csv" "$VOL/$n/$n.csv" --overwrite
done
databricks fs ls "$VOL"
