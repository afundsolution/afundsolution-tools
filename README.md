# afundsolution-tools

Tools, scripts, and utilities for A Fund Solution.

## Requirements

- Python 3.11 or 3.12

## Quickstart

Clone and install in editable mode with dev dependencies:

```bash
git clone https://github.com/afundsolution/afundsolution-tools.git
cd afundsolution-tools
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Development

Run the test suite:

```bash
pytest
```

Lint and format:

```bash
ruff check .
ruff format .
```

## Project layout

```
src/afundsolution_tools/   # package source
tests/                     # pytest suite
pyproject.toml             # project metadata, build, ruff, pytest config
```
