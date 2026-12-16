# Databricks notebook source
# MAGIC %md
# MAGIC # Unity Catalog: catalog, schema, volume, file upload and query
# MAGIC Run this notebook from a **Git folder** (Workspace > Create > Git folder) on UC-enabled compute / serverless.

# COMMAND ----------
CATALOG, SCHEMA, VOLUME = "trips_catalog", "raw", "landing"
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SCHEMA}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {CATALOG}.{SCHEMA}.{VOLUME}")
display(spark.sql(f"SHOW VOLUMES IN {CATALOG}.{SCHEMA}"))

# COMMAND ----------
# Upload the CSVs that live in this Git folder (../data) into the volume
import os, shutil
nb_dir = os.path.dirname(dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get())
data_dir = f"/Workspace{os.path.dirname(nb_dir)}/data"   # <git folder>/data
vol_root = f"/Volumes/{CATALOG}/{SCHEMA}/{VOLUME}"
for name in ["trips", "zones", "payment_types"]:
    os.makedirs(f"{vol_root}/{name}", exist_ok=True)
    shutil.copy(f"{data_dir}/{name}.csv", f"{vol_root}/{name}/{name}.csv")
display(dbutils.fs.ls(vol_root))

# COMMAND ----------
# Query the files straight from the volume
df = spark.read.csv(f"{vol_root}/trips/trips.csv", header=True, inferSchema=True)
display(df.limit(10))
df.createOrReplaceTempView("trips_raw")

# COMMAND ----------
# MAGIC %sql
# MAGIC SELECT payment_code, COUNT(*) trips, ROUND(SUM(fare_amount + tip_amount),2) revenue
# MAGIC FROM trips_raw GROUP BY payment_code ORDER BY payment_code
