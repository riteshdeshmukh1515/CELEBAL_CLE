"""Local sanity check of the query logic with DuckDB (NOT Databricks).
Databricks' read_files(...) is replaced by DuckDB read_csv; the SQL logic is the same."""
import duckdb, os
os.chdir(os.path.join(os.path.dirname(__file__), ".."))
c = duckdb.connect()
for n in ("trips","zones","payment_types"):
    c.sql(f"CREATE VIEW {n} AS SELECT * FROM read_csv('data/{n}.csv', header=true, auto_detect=true)")
def show(title, q):
    print(f"\n== {title}"); print(c.sql(q).fetchdf().to_string(index=False))
show("row counts", "SELECT 'trips' t, COUNT(*) n FROM trips UNION ALL SELECT 'zones',COUNT(*) FROM zones UNION ALL SELECT 'payment_types',COUNT(*) FROM payment_types")
show("03-C revenue by payment_code", "SELECT payment_code, COUNT(*) trips, ROUND(SUM(fare_amount+tip_amount),2) revenue FROM trips GROUP BY 1 ORDER BY 1")
show("03-D pickups by borough", "SELECT z.borough, COUNT(*) pickups, ROUND(SUM(t.fare_amount),2) fare FROM trips t JOIN zones z ON z.zone_id=t.pickup_zone_id GROUP BY 1 ORDER BY 2 DESC")
show("05 revenue by month/payment (first 8 rows)", "SELECT strftime(t.pickup_ts,'%Y-%m') year_month, p.payment_desc, COUNT(*) trips, ROUND(SUM(fare_amount+tip_amount),2) revenue FROM trips t JOIN payment_types p USING(payment_code) GROUP BY 1,2 ORDER BY 1, revenue DESC LIMIT 8")
show("05 weekday vs weekend", "SELECT CASE WHEN dayofweek(pickup_ts) IN (0,6) THEN 'Weekend' ELSE 'Weekday' END day_type, COUNT(*) trips, ROUND(AVG(fare_amount),2) avg_fare, ROUND(AVG(tip_amount),2) avg_tip FROM trips GROUP BY 1")
