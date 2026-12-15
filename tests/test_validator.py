import pytest


@pytest.fixture
def sample_valid_record():
    return {
        "name": "Jane Doe",
        "age": 30,
        "gpa": 3.8,
        "skills": ["JavaScript", "Web Development"],
    }


def test_valid_record_passes(validator, sample_valid_record):
    result = validator.validate(sample_valid_record)
    assert result == sample_valid_record
