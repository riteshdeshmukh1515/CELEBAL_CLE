"""End-to-end pipeline: read -> clean -> save Parquet."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

from taxi_pipeline.clean import clean_trips
from taxi_pipeline.readers import read_any

logger = logging.getLogger(__name__)


def run_pipeline(input_path: str | Path, output_path: str | Path) -> pd.DataFrame:
    """Read ``input_path`` (csv/json/parquet), clean it, write Parquet to ``output_path``.

    Errors are logged with context and re-raised so callers / schedulers can react.
    """
    output_path = Path(output_path)
    try:
        raw = read_any(input_path)
        cleaned = clean_trips(raw)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cleaned.to_parquet(output_path, index=False)
    except Exception:
        logger.exception("Pipeline failed for input=%s", input_path)
        raise

    logger.info("Wrote %s clean rows to %s", len(cleaned), output_path)
    return cleaned
