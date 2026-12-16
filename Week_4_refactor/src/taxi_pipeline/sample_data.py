"""Generate a small, deliberately messy taxi dataset (runs without the full download)."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def make_sample_trips(n: int = 1_000, seed: int = 42) -> pd.DataFrame:
    """Return ``n`` fake trips with nulls, duplicates and bad dates mixed in."""
    rng = np.random.default_rng(seed)
    pickup = pd.Timestamp("2024-01-01") + pd.to_timedelta(
        rng.integers(0, 31 * 24 * 60, n), unit="m"
    )
    duration = pd.to_timedelta(rng.integers(3, 60, n), unit="m")
    df = pd.DataFrame(
        {
            "VendorID": rng.integers(1, 3, n),
            "tpep_pickup_datetime": pickup.astype(str),
            "tpep_dropoff_datetime": (pickup + duration).astype(str),
            "passenger_count": rng.integers(1, 5, n).astype(float),
            "trip_distance": rng.uniform(0.3, 20, n).round(2),
            "PULocationID": rng.integers(1, 264, n).astype(float),
            "DOLocationID": rng.integers(1, 264, n).astype(float),
            "payment_type": rng.integers(1, 5, n),
            "fare_amount": rng.uniform(3, 80, n).round(2),
        }
    )
    df.loc[df.sample(frac=0.03, random_state=1).index, "fare_amount"] = np.nan  # null fares
    df.loc[df.sample(frac=0.02, random_state=2).index, "PULocationID"] = np.nan  # null zones
    df.loc[df.sample(frac=0.02, random_state=3).index, "tpep_pickup_datetime"] = "not-a-date"
    swap = df.sample(frac=0.02, random_state=4).index  # dropoff before pickup
    df.loc[swap, "tpep_dropoff_datetime"] = "2023-12-31 00:00:00"
    return pd.concat([df, df.sample(frac=0.05, random_state=5)], ignore_index=True)  # duplicates


def write_samples(out_dir: Path) -> list[Path]:
    """Write the sample as CSV, JSON and Parquet into ``out_dir``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    df = make_sample_trips()
    paths = [out_dir / "trips.csv", out_dir / "trips.json", out_dir / "trips.parquet"]
    df.to_csv(paths[0], index=False)
    df.to_json(paths[1], orient="records")
    df.to_parquet(paths[2], index=False)
    return paths
