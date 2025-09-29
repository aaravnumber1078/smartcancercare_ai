"""
@description 
Configuration package for SmartCancerCare AI
This package contains all configuration files, constants, and settings 
used throughout the application.

Key modules:
- settings: Application configuration and environment settings
- medical_constants: Medical domain constants and validation rules

@dependencies
- None (base package)

@notes
- This package should be imported by all other modules that need configuration
- All constants and settings should be centralized here for maintainability
"""

from .settings import *
from .medical_constants import *

__version__ = "1.0.0"
__author__ = "SmartCancerCare AI Team"
__description__ = "Configuration package for breast cancer treatment prediction dashboard"