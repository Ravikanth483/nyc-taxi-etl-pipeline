"""Step 2 - TRANSFORM: clean the raw trips with pandas and add useful columns."""
import pandas as pd

from src import config

PAYMENT_TYPES = {
    0: "Flex fare", 1: "Credit card", 2: "Cash", 3: "No charge",
    4: "Dispute", 5: "Unknown", 6: "Voided trip",
}


def clean(df):
    """Remove bad rows one rule at a time and report how many each rule removed."""
    month_start = pd.Timestamp(config.MONTH + "-01")
    month_end = month_start + pd.offsets.MonthBegin(1)
    duration_min = (df["tpep_dropoff_datetime"] - df["tpep_pickup_datetime"]).dt.total_seconds() / 60

    rules = {
        "pickup outside the month": ~df["tpep_pickup_datetime"].between(month_start, month_end, inclusive="left"),
        "distance not between 0 and 100 miles": ~df["trip_distance"].between(0, 100, inclusive="neither"),
        "fare zero or negative": df["fare_amount"] <= 0,
        "total amount zero or negative": df["total_amount"] <= 0,
        "trip shorter than 1 min or longer than 3 hours": ~duration_min.between(1, 180),
    }

    keep = pd.Series(True, index=df.index)
    report = []
    for name, bad in rules.items():
        newly_removed = (bad & keep).sum()  # count only rows not already removed by an earlier rule
        report.append((name, int(newly_removed)))
        keep &= ~bad
    return df[keep].copy(), report


def add_columns(df):
    df["trip_duration_min"] = (
        (df["tpep_dropoff_datetime"] - df["tpep_pickup_datetime"]).dt.total_seconds() / 60
    ).round(1)
    df["pickup_date"] = df["tpep_pickup_datetime"].dt.date
    df["pickup_hour"] = df["tpep_pickup_datetime"].dt.hour
    df["pickup_weekday"] = df["tpep_pickup_datetime"].dt.day_name()
    df["avg_speed_mph"] = (df["trip_distance"] / (df["trip_duration_min"] / 60)).round(1)
    df["payment_name"] = df["payment_type"].map(PAYMENT_TYPES).fillna("Unknown")
    # Tips are only recorded for card payments, so tip % only makes sense for those
    is_card = df["payment_type"] == 1
    df["tip_pct"] = (df["tip_amount"] / df["fare_amount"] * 100).round(1).where(is_card)
    return df


def run():
    print("[2/5] Transform")
    df = pd.read_parquet(config.RAW_TRIPS)
    rows_in = len(df)
    print(f"  read {rows_in:,} raw rows")

    df, report = clean(df)
    for rule, n in report:
        print(f"  removed {n:>9,}  {rule}")
    df = add_columns(df)
    print(f"  kept {len(df):,} rows ({len(df) / rows_in:.1%} of raw)")

    config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_parquet(config.CLEAN_TRIPS, index=False)
    print(f"  saved {config.CLEAN_TRIPS.name}")


if __name__ == "__main__":
    run()
