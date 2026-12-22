"""Step 4 - LOAD: put the clean data into a DuckDB database file (a small local warehouse)."""
import duckdb

from src import config


def run():
    print("[4/5] Load")
    config.WAREHOUSE_DIR.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(config.DB_PATH))

    # Dimension table: one row per taxi zone (names for the zone ID numbers)
    con.execute(
        "CREATE OR REPLACE TABLE dim_zone AS "
        "SELECT LocationID AS zone_id, Borough AS borough, Zone AS zone_name, service_zone "
        "FROM read_csv_auto(?)",
        [str(config.RAW_ZONES)],
    )

    # Fact table: one row per trip
    con.execute(
        "CREATE OR REPLACE TABLE fact_trips AS SELECT * FROM read_parquet(?)",
        [str(config.CLEAN_TRIPS)],
    )

    for table in ["dim_zone", "fact_trips"]:
        n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"  {table}: {n:,} rows")
    con.close()


if __name__ == "__main__":
    run()
