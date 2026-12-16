# Databricks Unity Catalog: Catalog, Schema, Volume, Files, SQL Editor, Git Folders

## Tasks covered
1. Create a **catalog, schema and volume** in Unity Catalog
2. **Upload files** to the volume and **query them in the SQL editor**
3. **Link a GitHub repo** using **Git folders**

## Structure
```
sql/
  01_create_catalog_schema_volume.sql   trips_catalog > raw > landing (managed volume)
  02_list_volume_files.sql              LIST the uploaded files
  03_query_files_in_volume.sql          query CSVs directly with read_files / csv.`path`
  04_create_tables_from_volume.sql      CTAS into Delta tables (trips_catalog.curated.*)
  05_analysis_queries.sql               analysis on the tables
  99_cleanup.sql                        drop everything
data/                                   trips.csv (360 rows), zones.csv, payment_types.csv
notebooks/01_setup_upload_and_query.py  same steps as a notebook (run from the Git folder)
scripts/upload_with_cli.sh              upload files via Databricks CLI
docs/upload_files_to_volume.md          3 ways to upload + SQL editor steps
docs/link_github_with_git_folders.md    GitHub + Git folder steps
validation/                             local DuckDB check of the query logic and its output
```

## Quick start (follow in order)
1. **Push to GitHub and create the Git folder** - `docs/link_github_with_git_folders.md`
2. **SQL Editor** > select a SQL warehouse > run `sql/01_create_catalog_schema_volume.sql`
   (Object model: `catalog.schema.volume` -> files at `/Volumes/trips_catalog/raw/landing/...`)
3. **Upload** `data/trips.csv`, `zones.csv`, `payment_types.csv` into folders `trips/`, `zones/`, `payment_types/`
   of the volume (Catalog Explorer > Upload to this volume) - `docs/upload_files_to_volume.md`
4. Run `sql/02` then `sql/03` (query files in the volume), `sql/04` (create tables), `sql/05` (analysis)
5. Take screenshots of: the catalog/schema/volume in Catalog Explorer, the uploaded files, query results,
   and the Git folder linked to GitHub - useful as assignment evidence.

## Notes
- `CREATE CATALOG` needs metastore privileges. If you get an error asking for a storage location, add
  `MANAGED LOCATION '<cloud path>'` to the statement, or ask your admin (Free Edition/default-storage workspaces normally work as is).
- If `trips_catalog` already exists or you cannot create catalogs, replace the name in the scripts with a catalog you can use.
- **Honesty note:** I could not connect to a Databricks workspace, so the Databricks SQL itself has not been executed.
  The query logic was checked with the same CSV files in DuckDB (`validation/local_validation_output.txt`); the numbers
  match the MySQL star-schema project (e.g. 360 trips, Jan revenue by payment type). Databricks-specific parts
  (`read_files`, Volumes paths, Git folders) follow the documented syntax.
