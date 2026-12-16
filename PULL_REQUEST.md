# feat: data quality validator for tabular records

**Branch:** `feat/data-quality-validator` -> `main`
**Merge strategy:** Squash & Merge

## Summary

Adds `RecordValidator`, a small validator that checks a record (a `dict`)
against a schema of required fields and types, plus value rules for `name`,
`age`, `gpa` and `skills`. Failures raise `RecordValidationError`. The change
also adds a pytest suite, project configuration and documentation.

## What changed

| Area | Files | Description |
| ---- | ----- | ----------- |
| Feature | `src/validator.py` | `RecordValidator`, `RecordValidationError`, type hints, docstrings, `logging`. |
| Tests | `tests/test_validator.py` | 12 pytest tests (see below). |
| Config | `pyproject.toml`, `configs/schema.json` | Project metadata, pytest and ruff settings, schema description. |
| Docs | `README.md`, `PULL_REQUEST.md` | Setup guide, usage, rules, and this description. |

### Validation rules

- Every field in the schema is required and must have the declared type.
- `name` (string): must not be empty after stripping whitespace.
- `age` (int): 18 to 65, inclusive.
- `gpa` (float): 0.0 to 4.0, inclusive.
- `skills` (list): every item must be a string. An empty list is allowed.

### Logging

- `INFO` when a record passes validation.
- `WARNING` when a valid `age` or `gpa` is close to a limit (within 2 years or
  0.2 grade points).
- Failures are reported through the exception only. They are not logged.

## How to verify

```bash
pytest -v
ruff check src tests
ruff format --check src tests
```

## Verification evidence

### Tests: 12 passed, 0 warnings

```
tests/test_validator.py::test_valid_record_passes PASSED                 [  8%]
tests/test_validator.py::test_missing_required_field_raises_error PASSED [ 16%]
tests/test_validator.py::test_invalid_age_boundary_raises_error PASSED   [ 25%]
tests/test_validator.py::test_invalid_age_lower_bounds_raises_error PASSED [ 33%]
tests/test_validator.py::test_invalid_gpa_range_raises_error PASSED      [ 41%]
tests/test_validator.py::test_invalid_gpa_lower_range_raises_error PASSED [ 50%]
tests/test_validator.py::test_skills_type_validation PASSED              [ 58%]
tests/test_validator.py::test_skills_not_a_list_raises_error PASSED      [ 66%]
tests/test_validator.py::test_boundary_values_pass[age-18] PASSED        [ 75%]
tests/test_validator.py::test_boundary_values_pass[age-65] PASSED        [ 83%]
tests/test_validator.py::test_boundary_values_pass[gpa-0.0] PASSED       [ 91%]
tests/test_validator.py::test_boundary_values_pass[gpa-4.0] PASSED       [100%]

============================= 12 passed in 0.02s ==============================
```

What the tests cover:

- Happy path: a valid record passes and is returned unchanged.
- Missing field: a record without `name` raises `RecordValidationError`.
- Out-of-range values: age 17 and 66, gpa -0.1 and 4.1, each just outside a limit.
- Inclusive limits: age 18 and 65, gpa 0.0 and 4.0 are accepted.
- Invalid types: a non-string skill (`123`) and a non-list `skills` (`"Python"`).

### Lint and format

```
$ ruff check src tests
All checks passed!

$ ruff format --check src tests
4 files already formatted
```

The pre-commit hooks (trailing whitespace, end-of-file, YAML check, large-file
check, ruff, ruff format) also pass on all files.

### Git history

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

The branch has 16 commits on top of `main`. A few early messages are loose
(for example `feat(test_validator)` where `test` is the right type, and a typo
in `67843d2`). They are not worth rewriting after the push, because Squash &
Merge collapses the branch into one clean commit on `main`.

## Review checklist

- [x] Branch name follows the convention: `feat/data-quality-validator`
- [x] `src/validator.py` has type annotations, docstrings and logging
- [x] `tests/test_validator.py` has more than 4 tests, all passing
- [x] `ruff check` and `ruff format --check` pass with no errors
- [x] Pre-commit hooks are installed and pass
- [x] `.gitignore` excludes `.venv/`, `__pycache__/`, `.pytest_cache/` and OS files
- [x] `README.md` documents setup, usage, rules and how to run the tests
- [ ] Reviewer approval
- [ ] CI (`ruff check` and `pytest`) green on the pull request

## Known limitations and notes for review

- `configs/schema.json` describes the rules but the validator does not read it.
  The limits live in `RANGES` in `src/validator.py`, so the two must be kept in
  sync by hand.
- Fields that are not in the schema are silently dropped from the returned
  record.
- The near-boundary margins (2 years, 0.2 grade points) are my own choice and
  are open to change.
- There is no CI configuration in this repository yet. The "CI" item in the
  checklist depends on a workflow being set up on the hosting platform.
