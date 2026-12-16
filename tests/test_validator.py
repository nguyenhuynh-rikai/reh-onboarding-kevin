import pytest

from src.validator import RecordValidationError, RecordValidator


@pytest.fixture
def validator():
    return RecordValidator(
        required_fields={
            "name": str,
            "age": int,
            "gpa": float,
            "skills": list,
        }
    )


@pytest.fixture
def sample_valid_record():
    return {
        "name": "Jane Doe",
        "age": 30,
        "gpa": 3.5,
        "skills": ["JavaScript", "Web Development"],
    }


# Test 1
def test_valid_record_passes(validator, sample_valid_record):
    result = validator.validate(sample_valid_record)
    assert result == sample_valid_record


# Test 2
def test_missing_required_field_raises_error(validator, sample_valid_record):
    del sample_valid_record["name"]
    with pytest.raises(RecordValidationError) as excinfo:
        validator.validate(sample_valid_record)
    assert "Missing required field: name" in str(excinfo.value)


# Test 3
def test_invalid_age_boundary_raises_error(validator, sample_valid_record):
    sample_valid_record["age"] = 66
    with pytest.raises(RecordValidationError) as excinfo:
        validator.validate(sample_valid_record)
    assert "Field 'age' must be between" in str(excinfo.value)


# Test 3.5
def test_invalid_age_lower_bounds_raises_error(validator, sample_valid_record):
    sample_valid_record["age"] = 17
    with pytest.raises(RecordValidationError) as excinfo:
        validator.validate(sample_valid_record)
    assert "Field 'age' must be between" in str(excinfo.value)


# Test 4
def test_invalid_gpa_range_raises_error(validator, sample_valid_record):
    sample_valid_record["gpa"] = 4.1
    with pytest.raises(RecordValidationError) as excinfo:
        validator.validate(sample_valid_record)
    assert "Field 'gpa' must be between" in str(excinfo.value)


# Test 4.5
def test_invalid_gpa_lower_range_raises_error(validator, sample_valid_record):
    sample_valid_record["gpa"] = -0.1
    with pytest.raises(RecordValidationError) as excinfo:
        validator.validate(sample_valid_record)
    assert "Field 'gpa' must be between" in str(excinfo.value)


# Test 5
def test_skills_type_validation(validator, sample_valid_record):
    sample_valid_record["skills"] = ["Python", 123]  # Invalid skill type
    with pytest.raises(RecordValidationError) as excinfo:
        validator.validate(sample_valid_record)
    assert "All skills must be strings" in str(excinfo.value)


# Test 5.5
def test_skills_not_a_list_raises_error(validator, sample_valid_record):
    sample_valid_record["skills"] = "Python"  # A string, not a list
    with pytest.raises(RecordValidationError) as excinfo:
        validator.validate(sample_valid_record)
    assert "Field 'skills' must be of type list" in str(excinfo.value)


# Test 6: limits are inclusive, so values exactly on the boundary are valid
@pytest.mark.parametrize(
    "field, value",
    [("age", 18), ("age", 65), ("gpa", 0.0), ("gpa", 4.0)],
)
def test_boundary_values_pass(validator, sample_valid_record, field, value):
    sample_valid_record[field] = value
    result = validator.validate(sample_valid_record)
    assert result[field] == value
