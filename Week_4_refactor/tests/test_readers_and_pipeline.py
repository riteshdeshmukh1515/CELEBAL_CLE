import pandas as pd
import pytest

from taxi_pipeline.pipeline import run_pipeline
from taxi_pipeline.readers import read_any
from taxi_pipeline.sample_data import write_samples


def test_read_any_rejects_unknown_extension(tmp_path):
    bad = tmp_path / "data.txt"
    bad.write_text("x")
    with pytest.raises(ValueError):
        read_any(bad)


def test_read_any_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_any(tmp_path / "nope.csv")


@pytest.mark.parametrize("name", ["trips.csv", "trips.json", "trips.parquet"])
def test_pipeline_handles_every_format(tmp_path, name):
    paths = {p.name: p for p in write_samples(tmp_path / "raw")}
    out = tmp_path / "out" / "clean.parquet"
    cleaned = run_pipeline(paths[name], out)
    assert out.exists()
    assert len(pd.read_parquet(out)) == len(cleaned) > 0
    assert cleaned["trip_duration_min"].min() > 0
