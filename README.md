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

## Verification

Output of `pytest -v`:

```
==================================================================== test session starts =====================================================================
platform win32 -- Python 3.12.10, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\kyoga\reh-onboarding-kevin\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\kyoga\reh-onboarding-kevin
configfile: pyproject.toml
testpaths: tests
plugins: platformdirs-4.15.1
collected 12 items

tests/test_validator.py::test_valid_record_passes PASSED                                                                                                [  8%]
tests/test_validator.py::test_missing_required_field_raises_error PASSED                                                                                [ 16%]
tests/test_validator.py::test_invalid_age_boundary_raises_error PASSED                                                                                  [ 25%]
tests/test_validator.py::test_invalid_age_lower_bounds_raises_error PASSED                                                                              [ 33%]
tests/test_validator.py::test_invalid_gpa_range_raises_error PASSED                                                                                     [ 41%]
tests/test_validator.py::test_invalid_gpa_lower_range_raises_error PASSED                                                                               [ 50%]
tests/test_validator.py::test_skills_type_validation PASSED                                                                                             [ 58%]
tests/test_validator.py::test_skills_not_a_list_raises_error PASSED                                                                                     [ 66%]
tests/test_validator.py::test_boundary_values_pass[age-18] PASSED                                                                                       [ 75%]
tests/test_validator.py::test_boundary_values_pass[age-65] PASSED                                                                                       [ 83%]
tests/test_validator.py::test_boundary_values_pass[gpa-0.0] PASSED                                                                                      [ 91%]
tests/test_validator.py::test_boundary_values_pass[gpa-4.0] PASSED                                                                                      [100%]

===================================================================== 12 passed in 0.03s =====================================================================
```

Output of `git log --graph --oneline --decorate --all` (as of commit `b292b65`):

```
* b292b65 (HEAD -> feat/data-quality-validator, origin/feat/data-quality-validator) docs(PULL_REQUEST): add pull request description with verification evidence
* 8822924 docs: add schema.json describing record fields and limits and filled README file
* 436ae6d chore(setup): add pyproject.toml with pytest and ruff config
* 7169d32 chore: add pyproject.toml and configs/schema.json files
* d6da7cf docs(validator): add RecordValidator class docstring.
* b1fd702 test(validator): cover boundary values and non-list skills
* 6f9b7ec feat(test_validator): add tests for invalid age,gpa and skill ranges
* 3357763 feat(test_validator): add fixtures and Test 1
* a2df30f chore: add test_validator.py
* 37adc79 feat(validator): add info log on success and warnings near-boundaries
* 9f63143 fix(validator): stop rejecting valid skills lists
* 67843d2 feat(validator): add skills type chek and centralise age/gpa ranges
* b8f0c57 feat(validator): add empty string, age and gpa range checks
* c874359 chore: add __init__.py in tests folder
* 2b4f96c feat(validator): add RecordValidator with required field and type checks, add RecordValidator exception
* dfa8f2e chore: add src, tests and configs folders
* f7494ae (origin/main, origin/HEAD, main) chore: set up pre-commit hooks
* ed4b9e7 chore: initialise repository with readme and gitignore
* 122367a docs(ReadMe): add README file
```

## Contributing

Work happens on a feature branch (for example `feat/data-quality-validator`)
and is merged into `main` through a pull request. Commit messages follow
[Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`,
`test:`, `docs:`, `chore:`).
