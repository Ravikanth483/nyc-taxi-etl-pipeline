"""Step 3 - QUALITY CHECKS: stop the pipeline if the clean data breaks a rule.
Real pipelines do this so bad data never reaches the reports."""
import pandas as pd

from src import config


def run():
    print("[3/5] Quality checks")
    df = pd.read_parquet(config.CLEAN_TRIPS)

    checks = {
        "table is not empty": len(df) > 0,
        "no missing pickup times": df["tpep_pickup_datetime"].notna().all(),
        "no missing pickup zones": df["PULocationID"].notna().all(),
        "all fares are positive": (df["fare_amount"] > 0).all(),
        "all durations between 1 and 180 min": df["trip_duration_min"].between(1, 180).all(),
        "dropoff always after pickup": (df["tpep_dropoff_datetime"] > df["tpep_pickup_datetime"]).all(),
    }

    failed = [name for name, ok in checks.items() if not ok]
    for name, ok in checks.items():
        print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    if failed:
        raise SystemExit(f"Quality checks failed: {failed}")


if __name__ == "__main__":
    run()
