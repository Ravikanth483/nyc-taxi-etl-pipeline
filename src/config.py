"""All settings in one place. Change MONTH to process a different month."""
from pathlib import Path

# Which month of NYC taxi data to process (format: YYYY-MM)
MONTH = "2024-01"

# Public data published by the NYC Taxi & Limousine Commission (TLC)
# Data page: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
TRIPS_URL = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{MONTH}.parquet"
ZONES_URL = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"

# Folders (all relative to the project root)
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
WAREHOUSE_DIR = ROOT / "warehouse"
SQL_DIR = ROOT / "sql"
OUTPUT_DIR = ROOT / "outputs"

# Files
RAW_TRIPS = RAW_DIR / f"yellow_tripdata_{MONTH}.parquet"
RAW_ZONES = RAW_DIR / "taxi_zone_lookup.csv"
CLEAN_TRIPS = PROCESSED_DIR / f"trips_clean_{MONTH}.parquet"
DB_PATH = WAREHOUSE_DIR / "taxi.duckdb"
