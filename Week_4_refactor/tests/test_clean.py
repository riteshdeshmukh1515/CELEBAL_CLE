"""The 3 core unit tests for Week 4 / Task 3 (cleaning logic)."""

import pandas as pd

from taxi_pipeline.clean import add_trip_duration, clean_trips, drop_missing_required


def _trip(**overrides):
    row = {
        "tpep_pickup_datetime": "2024-01-01 10:00:00",
        "tpep_dropoff_datetime": "2024-01-01 10:30:00",
        "PULocationID": 1.0,
        "DOLocationID": 2.0,
        "fare_amount": 20.0,
    }
    row.update(overrides)
    return row


def test_clean_trips_removes_exact_duplicates():
    df = pd.DataFrame([_trip(), _trip(), _trip(fare_amount=35.0)])
    result = clean_trips(df)
    assert len(result) == 2


def test_drop_missing_required_removes_null_rows():
    df = pd.DataFrame([_trip(), _trip(fare_amount=None), _trip(PULocationID=None)])
    result = drop_missing_required(df)
    assert len(result) == 1


def test_trip_duration_is_computed_and_negative_trips_dropped():
    df = pd.DataFrame(
        [
            _trip(),  # 30 minutes
            _trip(tpep_dropoff_datetime="2024-01-01 09:00:00"),  # ends before it starts
        ]
    )
    df["tpep_pickup_datetime"] = pd.to_datetime(df["tpep_pickup_datetime"])
    df["tpep_dropoff_datetime"] = pd.to_datetime(df["tpep_dropoff_datetime"])
    result = add_trip_duration(df)
    assert len(result) == 1
    assert result["trip_duration_min"].iloc[0] == 30.0
