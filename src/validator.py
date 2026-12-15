from typing import Any

RANGES = {"age": (18, 65), "gpa": (0.0, 4.0)}


class RecordValidationError(ValueError):
    """
    Exception raised when a record fails validation against the schema.
    """


class RecordValidator:
    def __init__(self, required_fields: dict[str, type]):
        self.required_fields = required_fields

    def validate(self, record: dict[str, Any]) -> dict[str, Any]:
        """
        Validate a record against the schema.

        Args:
            record (dict): The record to validate.

        Returns:
            dict: The validated record.

        Raises:
            RecordValidationError: If the record is invalid.
        """
        cleaned: dict[str, Any] = {}

        for field, expected_type in self.required_fields.items():
            if field not in record:
                raise RecordValidationError(f"Missing required field: {field}")
            value = record[field]
            if not isinstance(record[field], expected_type):
                raise RecordValidationError(
                    f"Field '{field}' must be of type {expected_type.__name__}, got {type(value).__name__}"
                )

            if isinstance(value, str):
                value = value.strip()
                if not value:
                    raise RecordValidationError(f"Field '{field}' cannot be empty")

            elif field == "age" and (
                value < RANGES["age"][0] or value > RANGES["age"][1]
            ):
                raise RecordValidationError(
                    f"Field '{field}' must be between {RANGES['age'][0]} and {RANGES['age'][1]}"
                )

            elif field == "gpa" and (
                value < RANGES["gpa"][0] or value > RANGES["gpa"][1]
            ):
                raise RecordValidationError(
                    f"Field '{field}' must be between {RANGES['gpa'][0]} and {RANGES['gpa'][1]}"
                )

            if field == "skills":
                for skill in value:
                    if not isinstance(skill, str) or not skill.strip():
                        raise RecordValidationError(
                            f"All skills must be non-empty strings, got {type(skill).__name__}"
                        )
                raise RecordValidationError(f"Field '{field}' must be a list")

            cleaned[field] = value

        return cleaned
