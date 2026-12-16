"""Central settings, read from environment variables (and an optional .env file).

Nothing secret is hard-coded: copy ``.env.example`` to ``.env`` and edit it.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """Runtime configuration for the pipeline."""

    data_dir: Path
    log_level: str
    log_file: Path | None
    api_timeout: int
    api_retries: int

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw"

    @property
    def processed_dir(self) -> Path:
        return self.data_dir / "processed"


def get_settings() -> Settings:
    """Build :class:`Settings` from the environment, applying safe defaults."""
    load_dotenv()  # no-op if there is no .env file
    log_file = os.getenv("TAXI_LOG_FILE")
    return Settings(
        data_dir=Path(os.getenv("TAXI_DATA_DIR", "data")),
        log_level=os.getenv("TAXI_LOG_LEVEL", "INFO").upper(),
        log_file=Path(log_file) if log_file else None,
        api_timeout=int(os.getenv("TAXI_API_TIMEOUT", "30")),
        api_retries=int(os.getenv("TAXI_API_RETRIES", "3")),
    )
