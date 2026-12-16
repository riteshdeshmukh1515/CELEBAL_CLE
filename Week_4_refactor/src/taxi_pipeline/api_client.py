"""Pull data from a public REST API and save it as JSON (Week 2 / Tasks 3-4).

Default source: Open-Meteo historical weather for New York City (free, no API key).
"""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path
from typing import Any

import requests

logger = logging.getLogger(__name__)

JsonData = dict[str, Any] | list[Any]  # what a JSON API can return

WEATHER_URL = "https://archive-api.open-meteo.com/v1/archive"
NYC_LAT, NYC_LON = 40.7128, -74.0060


class ApiError(RuntimeError):
    """Raised when the API cannot be reached after all retries."""


def fetch_json(
    url: str,
    params: dict[str, Any] | None = None,
    timeout: int = 30,
    retries: int = 3,
    backoff: float = 1.0,
) -> JsonData:
    """GET ``url`` and return parsed JSON, retrying on network errors / 5xx / 429.

    4xx errors (other than 429) are not retried - they are caller mistakes.
    """
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, params=params, timeout=timeout)
            if response.status_code == 429 or response.status_code >= 500:
                raise requests.HTTPError(f"HTTP {response.status_code}", response=response)
            response.raise_for_status()
            logger.info("GET %s -> %s (attempt %s)", url, response.status_code, attempt)
            return response.json()
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status is not None and 400 <= status < 500 and status != 429:
                raise ApiError(f"Client error {status} for {url}") from exc
            last_error = exc
        except (requests.ConnectionError, requests.Timeout, ValueError) as exc:
            last_error = exc

        logger.warning("Attempt %s/%s failed: %s", attempt, retries, last_error)
        if attempt < retries:
            time.sleep(backoff * 2 ** (attempt - 1))

    raise ApiError(f"Giving up on {url} after {retries} attempts: {last_error}") from last_error


def save_json(data: JsonData, path: str | Path) -> Path:
    """Write ``data`` to ``path`` as pretty JSON, creating folders as needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    logger.info("Saved JSON to %s", path)
    return path


def fetch_nyc_weather(
    start_date: str, end_date: str, timeout: int = 30, retries: int = 3
) -> JsonData:
    """Fetch daily NYC weather between two ``YYYY-MM-DD`` dates."""
    params = {
        "latitude": NYC_LAT,
        "longitude": NYC_LON,
        "start_date": start_date,
        "end_date": end_date,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "America/New_York",
    }
    return fetch_json(WEATHER_URL, params=params, timeout=timeout, retries=retries)
