"""Command-line entry point: ``taxi-pipeline <command>``."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from taxi_pipeline.api_client import ApiError, fetch_nyc_weather, save_json
from taxi_pipeline.config import get_settings
from taxi_pipeline.logging_setup import setup_logging
from taxi_pipeline.pipeline import run_pipeline
from taxi_pipeline.sample_data import write_samples

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="taxi-pipeline", description="NYC Taxi pipeline")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("sample-data", help="write a small messy sample dataset to data/raw")

    clean = sub.add_parser("clean", help="read a csv/json/parquet file, clean it, save Parquet")
    clean.add_argument("--input", required=True, type=Path)
    clean.add_argument("--output", type=Path, help="default: data/processed/<name>_clean.parquet")

    weather = sub.add_parser("fetch-weather", help="download NYC weather JSON from Open-Meteo")
    weather.add_argument("--start", required=True, help="YYYY-MM-DD")
    weather.add_argument("--end", required=True, help="YYYY-MM-DD")
    weather.add_argument("--output", type=Path, help="default: data/raw/weather.json")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    settings = get_settings()
    setup_logging(settings.log_level, settings.log_file)

    try:
        if args.command == "sample-data":
            for path in write_samples(settings.raw_dir):
                logger.info("Created %s", path)
        elif args.command == "clean":
            output = args.output or settings.processed_dir / f"{args.input.stem}_clean.parquet"
            run_pipeline(args.input, output)
        elif args.command == "fetch-weather":
            data = fetch_nyc_weather(
                args.start, args.end, timeout=settings.api_timeout, retries=settings.api_retries
            )
            save_json(data, args.output or settings.raw_dir / "weather.json")
    except (FileNotFoundError, ValueError, ApiError) as exc:
        logger.error("%s", exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
