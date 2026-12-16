"""Cleaning rules for taxi trips (Week 2 / Task 2)."""

from __future__ import annotations

import logging

import pandas as pd

logger = logging.getLogger(__name__)

PICKUP_COL = "tpep_pickup_datetime"
DROPOFF_COL = "tpep_dropoff_datetime"
REQUIRED_COLS = [PICKUP_COL, DROPOFF_COL, "PULocationID", "DOLocationID", "fare_amount"]


def parse_datetimes(df: pd.DataFrame) -> pd.DataFrame:
    """Convert pickup/dropoff columns to datetime; unparseable values become NaT."""
    out = df.copy()
    for col in (PICKUP_COL, DROPOFF_COL):
        out[col] = pd.to_datetime(out[col], errors="coerce")
    return out


def drop_missing_required(df: pd.DataFrame, required: list[str] | None = None) -> pd.DataFrame:
    """Drop rows where any required column is null."""
    required = required or REQUIRED_COLS
    return df.dropna(subset=required)


def add_trip_duration(df: pd.DataFrame) -> pd.DataFrame:
    """Add ``trip_duration_min`` and drop trips that end before they start."""
    out = df.copy()
    out["trip_duration_min"] = (out[DROPOFF_COL] - out[PICKUP_COL]).dt.total_seconds() / 60
    return out[out["trip_duration_min"] > 0]


def clean_trips(df: pd.DataFrame) -> pd.DataFrame:
    """Run the full cleaning chain: dates -> nulls -> duplicates -> durations."""
    start = len(df)
    out = parse_datetimes(df)
    out = drop_missing_required(out)
    after_nulls = len(out)
    out = out.drop_duplicates()
    after_dupes = len(out)
    out = add_trip_duration(out)

    logger.info(
        "Cleaning: %s in -> %s after null/date drop -> %s after dedupe -> %s final",
        start,
        after_nulls,
        after_dupes,
        len(out),
    )
    return out.reset_index(drop=True)
