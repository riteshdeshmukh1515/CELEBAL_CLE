"""Read CSV, JSON and Parquet files into pandas (Week 2 / Task 1)."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)

SUPPORTED_SUFFIXES = {".csv", ".json", ".parquet"}


def read_any(path: str | Path) -> pd.DataFrame:
    """Load a file into a DataFrame, choosing the reader from the file extension.

    Raises:
        FileNotFoundError: the path does not exist.
        ValueError: the extension is not csv / json / parquet.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
    elif suffix == ".json":
        df = pd.read_json(path)
    elif suffix == ".parquet":
        df = pd.read_parquet(path)
    else:
        raise ValueError(
            f"Unsupported file type '{suffix}'. Use one of {sorted(SUPPORTED_SUFFIXES)}"
        )

    logger.info("Read %s rows x %s cols from %s", len(df), df.shape[1], path)
    return df
