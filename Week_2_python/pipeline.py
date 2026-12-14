"""Data cleaning pipeline in one file.

Reads CSV, JSON and Parquet with pandas, cleans nulls, dates and duplicates,
saves Parquet, and saves JSON from a public REST API.

    pip install pandas pyarrow requests
    python pipeline.py

Results go to output/. The made-up sample inputs are written to output/input/.
For your own data, edit the DATASETS list in main().
Slash dates are read day first (03/11/2026 is 3 November).
"""
import json
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

log = logging.getLogger("pipeline")


# ---------- Sample data ----------
ORDERS_CSV = """Order ID,Customer ID,Order Date,Amount,City
1001,C01,2026-11-02,250.50,Mumbai
1002,C02,03/11/2026,"1,200", Pune
1002,C02,03/11/2026,"1,200", Pune
1003,C03,05-Nov-2026,N/A,Delhi
1004,,2026-11-07,99,Chennai
1005,C04,not a date,410,
,,,,
1006,C01,2026-11-09,abc,Mumbai
"""

CUSTOMERS = [
    {"customer_id": "C01", "name": "Asha Rao", "signup_date": "2025-01-15", "email": "asha@example.com"},
    {"customer_id": "C02", "name": "  Vikram Shah ", "signup_date": "20/02/2025", "email": ""},
    {"customer_id": "C03", "name": "Meera Iyer", "signup_date": None, "email": "meera@example.com"},
    {"customer_id": "C03", "name": "Meera Iyer", "signup_date": None, "email": "meera@example.com"},
    {"customer_id": None, "name": "Unknown", "signup_date": "2025-04-01", "email": None},
    {"customer_id": "C04", "name": "Rahul Das", "signup_date": "31/02/2025", "email": "null"},
]

PRODUCTS = pd.DataFrame({
    "product_id": ["P1", "P2", "P2", "P3", None],
    "product_name": ["Keyboard", "Mouse ", "Mouse", None, "Cable"],
    "launch_date": ["2024-06-01", "2024-07-15", "2024-07-15", "", "2025-01-01"],
    "price": ["1500", "600", "600", "2200", "150"],
})


def make_sample_data(folder: Path) -> None:
    """Write the three messy sample files."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "orders.csv").write_text(ORDERS_CSV, encoding="utf-8")
    (folder / "customers.json").write_text(json.dumps(CUSTOMERS, indent=2), encoding="utf-8")
    PRODUCTS.to_parquet(folder / "products.parquet", index=False)


# ---------- Read and write ----------
READERS = {
    # Read text as-is so IDs like "007" survive; types are fixed during cleaning.
    ".csv": lambda p: pd.read_csv(p, dtype=str),
    ".json": lambda p: pd.read_json(p, dtype=False, convert_dates=False),
    ".parquet": pd.read_parquet,
}


def read_file(path) -> pd.DataFrame:
    """Read a CSV, JSON or Parquet file, chosen by its extension."""
    path = Path(path)
    reader = READERS.get(path.suffix.lower())
    if reader is None:
        raise ValueError(f"Unsupported file type: {path.suffix!r} ({path.name})")
    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path}")
    df = reader(path)
    log.info("Read %s: %d rows, %d columns", path.name, *df.shape)
    return df


def save_parquet(df: pd.DataFrame, path) -> Path:
    """Write to a temp file first, so a failure never leaves a half-written output."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    df.to_parquet(tmp, index=False)
    tmp.replace(path)
    log.info("Saved %s (%d rows)", path.name, len(df))
    return path


def save_json(data, path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)
    log.info("Saved %s", path.name)
    return path


# ---------- Cleaning ----------
NULL_TOKENS = {"", "na", "n/a", "null", "none", "nan", "-"}
# Tried in order. Slash dates are read as day/month/year.
DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y")


def _normalise(value):
    """Trim text and turn placeholder strings into real nulls."""
    if isinstance(value, str):
        value = value.strip()
        if value.lower() in NULL_TOKENS:
            return None
    return value


def parse_dates(series: pd.Series) -> pd.Series:
    """Parse a column that mixes the formats above. Anything else becomes NaT."""
    if pd.api.types.is_datetime64_any_dtype(series):
        return series
    result = pd.Series(pd.NaT, index=series.index, dtype="datetime64[ns]")
    for fmt in DATE_FORMATS:
        result = result.fillna(pd.to_datetime(series, format=fmt, errors="coerce"))
    return result


def clean(df: pd.DataFrame, *, date_columns=(), numeric_columns=(),
          required_columns=(), fill_values=None):
    """Return (cleaned_df, stats). The input DataFrame is not modified.

    Order matters: values are standardised before de-duplication, so rows that
    differ only by spacing or date format are still recognised as duplicates.
    """
    df = df.copy()
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]
    if df.columns.duplicated().any():
        raise ValueError(f"Column names collide after normalising: {list(df.columns)}")

    wanted = [*date_columns, *numeric_columns, *required_columns, *(fill_values or {})]
    missing = sorted(set(wanted) - set(df.columns))
    if missing:
        raise KeyError(f"Columns not found: {missing}")

    stats = {"rows_in": len(df), "invalid_dates": {}, "invalid_numbers": {}}

    for col in df.columns:
        if df[col].dtype == object or pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].astype(object).map(_normalise)

    before = len(df)
    df = df.dropna(how="all")
    stats["empty_rows_dropped"] = before - len(df)

    for col in date_columns:
        parsed = parse_dates(df[col])
        stats["invalid_dates"][col] = int((parsed.isna() & df[col].notna()).sum())
        df[col] = parsed

    for col in numeric_columns:
        text = df[col].map(lambda v: v.replace(",", "") if isinstance(v, str) else v)
        parsed = pd.to_numeric(text, errors="coerce")
        stats["invalid_numbers"][col] = int((parsed.isna() & df[col].notna()).sum())
        df[col] = parsed

    before = len(df)
    df = df.dropna(subset=list(required_columns))
    stats["missing_required_dropped"] = before - len(df)

    if fill_values:
        df = df.fillna(value=fill_values)

    before = len(df)
    # astype(str) lets nested JSON values (lists, dicts) be compared too.
    df = df[~df.astype(str).duplicated()].reset_index(drop=True)
    stats["duplicates_dropped"] = before - len(df)
    stats["rows_out"] = len(df)

    for kind in ("invalid_dates", "invalid_numbers"):
        for col, n in stats[kind].items():
            if n:
                log.warning("%d %s value(s) in '%s' set to null", n, kind.split("_")[1][:-1], col)
    log.info("Cleaned: %d -> %d rows", stats["rows_in"], stats["rows_out"])
    return df, stats


# ---------- REST API ----------
def fetch_json(url: str, params=None, timeout: float = 15, retries: int = 3):
    """GET a URL and return the decoded JSON.

    Retries connection errors and 429/5xx responses with increasing delays.
    Raises requests.RequestException on HTTP failure, ValueError on non-JSON.
    """
    retry = Retry(total=retries, backoff_factor=1,
                  status_forcelist=(429, 500, 502, 503, 504))
    with requests.Session() as session:
        session.mount("https://", HTTPAdapter(max_retries=retry))
        log.info("GET %s", url)
        response = session.get(url, params=params, timeout=timeout,
                               headers={"Accept": "application/json"})
        response.raise_for_status()
        try:
            return response.json()
        except ValueError as exc:
            raise ValueError(f"Response from {url} is not valid JSON") from exc


# ---------- Reusable pipeline function ----------
def _start_logging(log_file: Path):
    log_file.parent.mkdir(parents=True, exist_ok=True)
    fmt = logging.Formatter("%(asctime)s | %(levelname)-7s | %(name)s | %(message)s")
    handlers = [logging.StreamHandler(sys.stdout),
                logging.FileHandler(log_file, mode="w", encoding="utf-8")]
    log.setLevel(logging.INFO)
    for handler in handlers:
        handler.setFormatter(fmt)
        log.addHandler(handler)
    return handlers


def run_pipeline(datasets, output_dir="output", api_url=None, api_name="api_response"):
    """Read, clean and save each dataset, then optionally save an API response.

    datasets: list of dicts, each with "path" plus any keyword arguments of clean().
    Returns a report dict (also saved as output_dir/report.json).
    A failing step is logged and recorded; the remaining steps still run.
    """
    output_dir = Path(output_dir)
    handlers = _start_logging(output_dir / "pipeline.log")
    report = {"started_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "datasets": {}, "api": None, "errors": []}
    try:
        used_names = set()
        for spec in datasets:
            rules = dict(spec)
            path = None
            try:
                path = Path(rules.pop("path"))
                if path.stem in used_names:
                    raise ValueError(f"Two inputs are named '{path.stem}'; rename one")
                used_names.add(path.stem)
                df, stats = clean(read_file(path), **rules)
                save_parquet(df, output_dir / f"{path.stem}_clean.parquet")
                report["datasets"][path.name] = stats
            except Exception as exc:  # one bad file must not stop the others
                name = path.name if path else "<no path>"
                log.exception("Failed on %s", name)
                report["errors"].append({"step": name, "error": f"{type(exc).__name__}: {exc}"})

        if api_url:
            try:
                target = output_dir / f"{api_name}.json"
                save_json(fetch_json(api_url), target)
                report["api"] = {"url": api_url, "saved_to": target.name}
            except Exception as exc:
                log.exception("API step failed")
                report["errors"].append({"step": "api", "error": f"{type(exc).__name__}: {exc}"})

        report["status"] = "failed" if report["errors"] else "success"
        save_json(report, output_dir / "report.json")
        log.info("Finished: %s (%d error(s))", report["status"], len(report["errors"]))
        return report
    finally:
        for handler in handlers:
            log.removeHandler(handler)
            handler.close()


# ---------- Run ----------
def main() -> int:
    root = Path(__file__).parent
    output = root / "output"
    inputs = output / "input"
    make_sample_data(inputs)  # delete this line when using your own files

    # One entry per input file, with its cleaning rules.
    DATASETS = [
        {"path": inputs / "orders.csv",
         "date_columns": ["order_date"], "numeric_columns": ["amount"],
         "required_columns": ["order_id", "customer_id"],
         "fill_values": {"city": "Unknown"}},
        {"path": inputs / "customers.json",
         "date_columns": ["signup_date"], "required_columns": ["customer_id"]},
        {"path": inputs / "products.parquet",
         "date_columns": ["launch_date"], "numeric_columns": ["price"],
         "required_columns": ["product_id"],
         "fill_values": {"product_name": "Unknown"}},
    ]

    report = run_pipeline(DATASETS, output, api_name="api_data",
                          api_url="https://pypi.org/pypi/requests/json")
    return 0 if report["status"] == "success" else 1


if __name__ == "__main__":
    sys.exit(main())