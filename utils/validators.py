# smartcancercare_ai/utils/validators.py

"""
Input validation functions to ensure data integrity and robustness.

These validators are used in the prediction form to check that user inputs
are within plausible ranges and conform to the expected data types before
they are processed by the model.
"""

from typing import Any, Dict, Optional, Tuple, Union

from config.medical_constants import FEATURE_RANGES, CATEGORICAL_FEATURES

def validate_numerical_input(
    value: Any,
    feature_name: str
) -> Optional[Union[int, float]]:
    """
    Validates a numerical input against its defined range in medical_constants.

    Args:
        value: The input value from the user.
        feature_name: The name of the feature being validated.

    Returns:
        The validated and converted number (int or float), or None if validation fails.
    """
    try:
        # Attempt to convert to float first to handle all numbers
        num_value = float(value)
    except (ValueError, TypeError):
        return None

    if feature_name not in FEATURE_RANGES:
        # If no range is defined, we only validate that it's a number.
        return num_value

    min_val, max_val = FEATURE_RANGES[feature_name]

    if not (min_val <= num_value <= max_val):
        return None

    # If the range implies an integer, convert it.
    if isinstance(min_val, int) and isinstance(max_val, int) and num_value.is_integer():
        return int(num_value)

    return num_value

def validate_categorical_input(
    value: Any,
    valid_options: Dict[str, int]
) -> Optional[str]:
    """
    Validates a categorical input against a dictionary of allowed options.

    Args:
        value: The input value from the user.
        valid_options: A dictionary mapping human-readable options to encoded values.

    Returns:
        The validated option string, or None if the value is not a valid key.
    """
    if value in valid_options:
        return value
    return None

def validate_prediction_form(form_data: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, str]]:
    """
    Validates the entire prediction form data.

    Args:
        form_data: A dictionary containing all the input fields from the form.

    Returns:
        A tuple containing:
        - A dictionary of cleaned and validated data.
        - A dictionary of error messages for invalid fields.
    """
    cleaned_data = {}
    errors = {}

    for feature, value in form_data.items():
        if feature in CATEGORICAL_FEATURES:
            # For categorical inputs from dropdowns, we assume they are valid strings
            # The inference module will handle the encoding to numbers
            cleaned_data[feature] = value
        elif feature in FEATURE_RANGES: # It's a numerical feature
            validated_value = validate_numerical_input(value, feature)
            if validated_value is None:
                min_val, max_val = FEATURE_RANGES[feature]
                errors[feature] = f"Please enter a value between {min_val} and {max_val}."
            else:
                cleaned_data[feature] = validated_value
        else:
            # Pass through any other fields that don't have specific validation rules
            cleaned_data[feature] = value

    return cleaned_data, errors
