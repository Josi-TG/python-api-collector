# Python API Data Collector

A command-line Python application that fetches posts from a public API, processes the returned JSON data, and saves selected results locally.

## Features

- Fetches data from JSONPlaceholder.
- Filters posts by user ID.
- Selects relevant fields from API responses.
- Saves processed data as JSON.
- Handles HTTP, connection, and file errors.
- Uses Python logging.
- Includes automated tests with pytest.

## Requirements

- Python 3.10+
- pip

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd python-api-collector
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project:

```bash
python -m pip install -e ".[dev]"
```

## Usage

Run the application:

```bash
python -m api_collector.main
```

Processed results are saved to `data/posts.json`.

## Running Tests

```bash
python -m pytest -v
```

## Project Structure

```text
python-api-collector/
├── src/
│   └── api_collector/
│       ├── __init__.py
│       └── main.py
├── tests/
│   └── test_main.py
├── data/
├── pyproject.toml
├── requirements.txt
├── README.md
└── .gitignore
```

## API

Data is retrieved from [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## License

MIT