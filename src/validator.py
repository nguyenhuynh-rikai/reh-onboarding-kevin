from typing import Any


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
            cleaned[field] = value
        return cleaned
