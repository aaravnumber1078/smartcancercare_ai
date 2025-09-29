# smartcancercare_ai/utils/__init__.py

"""
The utils package provides a collection of helper modules that perform
common, reusable tasks across the application. These utilities are designed
to be self-contained and focused on a single responsibility, promoting
the DRY (Don't Repeat Yourself) principle.

Modules included:
- helpers: General-purpose functions like data formatters or CSS loaders.
- security: Functions for sanitizing inputs and outputs to prevent vulnerabilities.
- validators: Functions for validating user inputs against predefined rules.
"""

from . import helpers
from . import security
from . import validators

__all__ = [
    "helpers",
    "security",
    "validators",
]
