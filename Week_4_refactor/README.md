# 🚀 Week 4 – Python Package Refactoring & Testing

### Modular Python • Configuration • Pytest • Ruff • Type Hints • CLI Packaging

## 📌 Overview

This assignment focuses on transforming a single Python script into a clean, modular, reusable, and testable Python package.

The Week 2 data-processing script is refactored into smaller modules with clearly defined responsibilities. Configuration is managed using environment variables, unit tests are implemented using Pytest, and code quality is maintained using Ruff.

The package also includes an installable command-line interface (CLI) for executing data-processing operations.

**Session:** 4 | **Tasks:** 1–4

## 🎯 1. Assignment Objectives

- Refactor a single Python script into separate modules.
- Follow the Single Responsibility Principle.
- Manage application settings using environment variables.
- Use `.env` files for local configuration.
- Write unit tests using Pytest.
- Mock HTTP requests during API testing.
- Apply linting and code formatting using Ruff.
- Add type hints to functions.
- Package the application using `pyproject.toml`.
- Create an installable command-line interface.

## 📚 2. Topics Covered

### 01. Python Code Refactoring
- Convert a single-file script into multiple modules.
- Create small, reusable functions.
- Follow the Single Responsibility Principle.
- Separate data reading, cleaning, API operations, and pipeline logic.

### 02. Configuration Management
- Use environment variables for application settings.
- Implement a `Settings` dataclass.
- Load local configuration through `.env`.
- Avoid hard-coded paths and sensitive information.

### 03. Unit Testing with Pytest
- Write unit tests for individual functions.
- Use fixtures for reusable test data.
- Use `tmp_path` for temporary files.
- Apply parametrized testing.
- Mock HTTP requests to test API functionality without internet access.

### 04. Code Quality with Ruff
- Perform code linting.
- Automatically format Python code.
- Enforce type hints using Ruff's `ANN` rules.
- Maintain consistent coding standards.

### 05. Python Packaging
- Configure the package using `pyproject.toml`.
- Define dependencies and development tools.
- Create an installable Python package.
- Configure a command-line entry point.

## 📝 3. Task Implementation

| No. | Task | Implementation | Location |
|:---:|---|---|---|
| 01 | Refactor Python script | Split the script into reusable modules and functions | `src/taxi_pipeline/` |
| 02 | Configuration management | Use a Settings dataclass and environment variables | `config.py`, `.env.example` |
| 03 | Unit testing | Implement 3 required cleaning tests and additional tests | `tests/` |
| 04 | Linting and type hints | Configure Ruff, formatting, and ANN rules | `pyproject.toml` |

### Task 1 – Modular Code Refactoring

The original Week 2 Python script was divided into smaller modules:

- `readers.py` – Reads CSV, JSON, and Parquet files.
- `clean.py` – Handles missing values, dates, and duplicate records.
- `api_client.py` – Fetches data from REST APIs and saves JSON.
- `pipeline.py` – Coordinates the data-processing workflow.
- `cli.py` – Provides command-line operations.

### Task 2 – Configuration Management

Application settings are managed using a `Settings` dataclass and environment variables.

Configuration includes:
- Data directory.
- Logging level.
- Log file location.
- API request timeout.
- API retry count.

Sensitive configuration values are kept outside the source code.

### Task 3 – Unit Testing

Pytest is used to verify the functionality of the package.

Testing includes:
- Data cleaning tests.
- File-reading tests.
- Pipeline tests.
- API client tests with mocked HTTP requests.

A total of **12 tests** are included, covering the required tests and additional functionality.

### Task 4 – Ruff and Type Hints

Ruff is used to maintain code quality through:
- Code linting.
- Automatic formatting.
- Missing type-hint checks.
- Consistent Python coding standards.

Type annotations are applied to functions to improve readability and maintainability.

## 📂 4. Project Structure

```text
week4_refactor/
│
├── pyproject.toml
│
├── src/
│   └── taxi_pipeline/
│       ├── __init__.py
│       ├── config.py
│       ├── logging_setup.py
│       ├── readers.py
│       ├── clean.py
│       ├── api_client.py
│       ├── pipeline.py
│       ├── sample_data.py
│       └── cli.py
│
└── tests/
    ├── test_clean.py
    ├── test_readers_and_pipeline.py
    └── test_api_client.py
```

### Module Description

| Module | Responsibility |
|---|---|
| `config.py` | Application settings and environment variables |
| `logging_setup.py` | Console and file logging |
| `readers.py` | Reading CSV, JSON, and Parquet files |
| `clean.py` | Data cleaning and transformation |
| `api_client.py` | REST API requests, retries, and JSON saving |
| `pipeline.py` | Complete data-processing workflow |
| `sample_data.py` | Generates sample data for testing |
| `cli.py` | Command-line interface |
| `tests/` | Unit and integration-style tests |

## 🛠️ 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and cleaning |
| Requests | REST API integration |
| PyArrow | Parquet file handling |
| Pytest | Unit testing |
| Ruff | Linting and formatting |
| Python-dotenv | Environment variable configuration |
| Logging | Application monitoring |
| `pyproject.toml` | Package and tool configuration |

## ⚙️ 6. Installation and Setup

### Step 1 – Navigate to the project folder

```bash
cd week4_refactor
```

### Step 2 – Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 3 – Install the package and development tools

```bash
pip install -e ".[dev]"
```

### Step 4 – Configure environment variables (Optional)

Copy the example configuration file:

```powershell
Copy-Item ..\.env.example .env
```

Edit `.env` according to your local requirements.

**Note:** The `.env` file should not be committed to GitHub.

## ▶️ 7. How to Execute

### Generate Sample Data

```bash
taxi-pipeline sample-data
```

### Run the Data Cleaning Pipeline

```bash
taxi-pipeline clean --input data/raw/trips.csv
```

### Process a CSV, JSON, or Parquet File

```bash
taxi-pipeline clean --input path/to/input.parquet --output data/processed/cleaned.parquet
```

### Fetch Weather Data from a Public API

```bash
taxi-pipeline fetch-weather --start 2024-01-01 --end 2024-01-31
```

The CLI can also be executed through the Python module:

```bash
python -m taxi_pipeline.cli clean --input path/to/input.csv
```

## 🧪 8. Running Unit Tests

Execute the following command:

```bash
pytest -v
```

**Expected Result:** 12 tests passed.

The test suite checks data cleaning, file reading, pipeline execution, and API functionality.

HTTP requests are mocked where required, so API unit tests do not depend on an actual internet connection.

## 🔍 9. Linting and Formatting

Run Ruff to check code quality:

```bash
ruff check .
```

Format the code:

```bash
ruff format .
```

Automatically fix supported issues:

```bash
ruff check . --fix
```

**Expected Result:** All checks passed!

Ruff also checks the configured type-annotation rules for source code.

## 🔐 10. Configuration Reference

| Environment Variable | Default | Description |
|---|---|---|
| `TAXI_DATA_DIR` | `data` | Base data directory |
| `TAXI_LOG_LEVEL` | `INFO` | Logging level |
| `TAXI_LOG_FILE` | None | Optional log file path |
| `TAXI_API_TIMEOUT` | `30` | API request timeout in seconds |
| `TAXI_API_RETRIES` | `3` | Number of API retry attempts |

## 🏗️ 11. Design and Implementation Details

### Single Responsibility Principle

Each module performs a specific task, making the application easier to understand, maintain, and extend.

### Error Handling

The application handles common errors such as:
- `FileNotFoundError`
- `ValueError`
- `ApiError`

Errors are logged with useful information. The CLI provides clear error messages and exits with a failure status when processing fails.

### API Retry Mechanism

The API client uses exponential backoff for network errors, timeouts, HTTP 429 responses, and server errors (5xx).

Client errors (4xx) fail immediately rather than being repeatedly retried.

### Unit Testing

Pure functions in `clean.py` make data-cleaning logic easy to test independently without depending on external services.

### Code Quality

Ruff enforces linting, formatting, and configured type-annotation rules to maintain consistent and readable code.


## 🎓 12. Learning Outcomes

Through this assignment, I gained practical experience in:

- Refactoring Python scripts into modular packages.
- Applying the Single Responsibility Principle.
- Managing configuration using environment variables.
- Writing unit tests using Pytest.
- Mocking HTTP requests during testing.
- Improving code quality using Ruff.
- Adding type hints to Python functions.
- Packaging Python applications using `pyproject.toml`.
- Building and using command-line interfaces.
- Writing maintainable and testable Python applications.

## 🏁 13. Conclusion

This assignment demonstrates the transformation of a basic Python data-processing script into a modular, reusable, and testable Python package.

By implementing separate modules, configuration management, automated testing, linting, type hints, and CLI packaging, the application becomes easier to maintain, test, and extend.

The assignment strengthens practical knowledge of Python software development and introduces professional coding practices used in real-world development environments.

---

**🚀 Week 4 – Refactor, Test, Package & Improve**