import logging
from typing import Any

RANGES = {"age": (18, 65), "gpa": (0.0, 4.0)}
# A valid value this close to either limit triggers a warning.
NEAR_BOUNDARY_MARGIN = {"age": 2, "gpa": 0.2}
logger = logging.getLogger(__name__)


class RecordValidationError(ValueError):
    """
    Exception raised when a record fails validation against the schema.
    """


class RecordValidator:
    """
    Validate records (dicts) against a schema of required fields and types.

    Beyond the type check, string fields must be non-empty after stripping
    whitespace, "age" must be within 18..65 and "gpa" within 0.0..4.0
    (both inclusive), and every item in "skills" must be a string. Valid
    values close to a limit are logged as warnings.

    Args:
        required_fields (dict): Maps each required field name to its type.
    """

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
                    if not isinstance(skill, str):
                        raise RecordValidationError(
                            f"All skills must be strings, got {type(skill).__name__}"
                        )

            if field in RANGES and isinstance(value, (int, float)):
                low, high = RANGES[field]
                margin = NEAR_BOUNDARY_MARGIN[field]
                if value - low <= margin or high - value <= margin:
                    logger.warning(
                        "Field '%s' is near the boundary (%s..%s): %s",
                        field,
                        low,
                        high,
                        value,
                    )

            cleaned[field] = value

        logger.info("Record validated successfully")
        return cleaned
