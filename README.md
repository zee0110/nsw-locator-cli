# nsw-locator

A command-line tool for **NSW suburb and postcode lookups, distance calculation, and
nearest-neighbour search** — packaged as an installable, versioned Python package with a
full unit-test suite.

> Built as a portfolio project to demonstrate clean Python packaging, a stdlib-only CLI
> (argparse), pure testable logic, and multi-version CI.

---

## What it demonstrates

- **Proper Python packaging** — `pyproject.toml`, `src/` layout, a console-script entry
  point, installable with `pip install -e .` and publishable to PyPI.
- **CLI design** — subcommands (`lookup`, `distance`, `nearest`) with argparse, sensible
  exit codes, and `--version`.
- **Separation of concerns** — all logic lives in pure functions in `core.py`, so it is
  unit-tested independently of the CLI layer.
- **Testing** — 17 pytest tests covering lookup logic, the haversine geo math, error
  paths, and CLI dispatch (via `capsys`).
- **CI across Python 3.10–3.12** with ruff linting.

---

## Install

```bash
pip install -e ".[dev]"     # editable install with dev extras
```

This exposes a `nsw-locator` command.

## Usage

```bash
# Look up a suburb by name (substring, case-insensitive)
nsw-locator lookup Parramatta

# Look up by postcode
nsw-locator lookup 2000 --postcode

# Distance between two suburbs (great-circle, km)
nsw-locator distance Sydney Newcastle
#  → Distance from Sydney to Newcastle: 117.3 km

# Nearest suburbs to a given one
nsw-locator nearest Parramatta --count 3
```

---

## How it works

Distances use the **haversine formula** for great-circle distance between two
latitude/longitude points. Suburb data is bundled as a representative sample; the lookup
logic works identically against the full Australia Post / data.NSW locality dataset — only
the data file would change.

## Project structure

```
nsw-locator-cli/
├── src/nsw_locator/
│   ├── __init__.py     # version
│   ├── data.py         # Suburb dataclass + sample dataset
│   ├── core.py         # lookup + haversine logic (pure, tested)
│   └── cli.py          # argparse CLI
├── tests/              # 17 tests
├── pyproject.toml      # packaging + entry point
└── .github/workflows/ci.yml
```

## Running tests

```bash
pytest --cov=nsw_locator
```

## License

MIT
