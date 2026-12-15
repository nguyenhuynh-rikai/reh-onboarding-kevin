# reh-onboarding-kevin

A small data quality validator for tabular records. `RecordValidator` checks
that a record (a Python `dict`) has the required fields, that each field has
the right type, and that values fall within allowed limits.

## Requirements

- Python 3.12 or newer
- Git

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows PowerShell
# source .venv/bin/activate       # macOS / Linux

# 2. Install the development tools
pip install pytest ruff pre-commit

# 3. Install the git hooks
pre-commit install
```

## Usage

```python
from src.validator import RecordValidationError, RecordValidator

validator = RecordValidator(
    required_fields={"name": str, "age": int, "gpa": float, "skills": list}
)

record = {"name": "Jane Doe", "age": 30, "gpa": 3.5, "skills": ["Python"]}
print(validator.validate(record))
# {'name': 'Jane Doe', 'age': 30, 'gpa': 3.5, 'skills': ['Python']}

try:
    validator.validate({**record, "age": 17})
except RecordValidationError as error:
    print(error)
# Field 'age' must be between 18 and 65
```

`validate` returns a new dict containing only the required fields (string
values are stripped of surrounding whitespace). Any failure raises
`RecordValidationError`, a subclass of `ValueError`.

## Validation rules

| Field    | Type    | Rule                                          |
| -------- | ------- | --------------------------------------------- |
| `name`   | `str`   | Must not be empty after stripping whitespace. |
| `age`    | `int`   | 18 to 65, inclusive.                          |
| `gpa`    | `float` | 0.0 to 4.0, inclusive.                        |
| `skills` | `list`  | Every item must be a string. May be empty.    |

Every field in the schema is required. The same rules are described in
[`configs/schema.json`](configs/schema.json), which is documentation only; the
validator does not read it.

## Logging

The validator uses the standard `logging` module (logger name
`src.validator`):

- `INFO` when a record passes validation.
- `WARNING` when a valid `age` or `gpa` is close to a limit (within 2 years or
  0.2 grade points).

Python only shows `WARNING` and above by default. To see the `INFO` messages,
call `logging.basicConfig(level=logging.INFO)` in your own program.

## Running the tests

```bash
pytest -v
```

## Linting and formatting

```bash
ruff check src tests
ruff format src tests
```

The same checks run automatically on each commit through the pre-commit hooks
in `.pre-commit-config.yaml`.

## Project layout

```
src/validator.py          Validation logic
tests/test_validator.py   Pytest test suite
configs/schema.json       Schema description (documentation only)
pyproject.toml            Project metadata, pytest and ruff settings
.pre-commit-config.yaml   Lint and format hooks
PULL_REQUEST.md           Pull request description
```

## Contributing

Work happens on a feature branch (for example `feat/data-quality-validator`)
and is merged into `main` through a pull request. Commit messages follow
[Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`,
`test:`, `docs:`, `chore:`).
