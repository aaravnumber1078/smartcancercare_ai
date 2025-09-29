"""
@description 
Application Configuration and Settings
This module contains all global application settings, paths, cache configurations,
UI themes, and environment-specific configurations for SmartCancerCare AI.

Key features:
- File path management for data, models, and assets
- Cache settings and TTL configurations
- UI theme and styling configurations
- Performance and optimization settings
- Security and validation settings

@dependencies
- pathlib: Path management
- os: Environment variable access
- typing: Type hints

@notes
- All file paths are relative to the project root
- Cache settings can be adjusted based on deployment environment
- Security settings should be reviewed for production deployment
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Union
from datetime import timedelta

# Project Root Directory
PROJECT_ROOT = Path(__file__).parent.parent

# Data and Model Paths
class DataPaths:
    """File paths for data and model artifacts"""
    
    # Data directory and files
    DATA_DIR = PROJECT_ROOT / "data"
    CLEANED_DATA_FILE = DATA_DIR / "cleaned_data.csv"
    SYNTHETIC_PATIENTS_FILE = DATA_DIR / "synthetic_patients.json"
    CASE_STUDIES_FILE = DATA_DIR / "case_studies.json"
    MEDICAL_KNOWLEDGE_FILE = DATA_DIR / "medical_knowledge.json"
    
    # Model directory and files
    MODELS_DIR = PROJECT_ROOT / "models"
    XGB_MODEL_FILE = MODELS_DIR / "xgb_model.pkl"
    LABEL_ENCODER_FILE = MODELS_DIR / "label_encoder.pkl"
    FEATURE_COLUMNS_FILE = MODELS_DIR / "feature_columns.json"
    
    # Assets directory
    ASSETS_DIR = PROJECT_ROOT / "assets"
    CUSTOM_CSS = ASSETS_DIR / "custom.css"
    APP_LOGO = ASSETS_DIR / "logo.png" # Placeholder for logo
    IMAGES_DIR = ASSETS_DIR / "images"

# Cache Configuration
class CacheConfig:
    """Caching settings for performance optimization"""
    
    # Cache TTL (Time To Live) settings in seconds
    DATA_CACHE_TTL = 3600  # 1 hour for dataset
    MODEL_CACHE_TTL = None  # Persistent cache for ML models
    SHAP_CACHE_TTL = 1800  # 30 minutes for SHAP computations
    PREDICTION_CACHE_TTL = 300  # 5 minutes for predictions
    
    # Cache size limits
    MAX_CACHE_SIZE_MB = 500  # Maximum cache size in MB
    MAX_SHAP_CACHE_ENTRIES = 100  # Maximum SHAP cache entries
    
    # Cache key prefixes for organization
    CACHE_PREFIXES = {
        'data': 'smartcancer_data_',
        'model': 'smartcancer_model_',
        'shap': 'smartcancer_shap_',
        'prediction': 'smartcancer_pred_'
    }

# UI and Theme Configuration
class UIConfig:
    """User interface and theme settings"""
    
    # Application metadata
    APP_TITLE = "SmartCancerCare AI"
    APP_SUBTITLE = "Intelligent Breast Cancer Treatment Prediction Dashboard"
    APP_ICON = "🩺"
    APP_VERSION = "1.0.0"
    
    # Page layout settings
    LAYOUT = "wide"
    SIDEBAR_STATE = "expanded"
    
    # Theme configuration
    THEMES = {
        'light': {
            'primary_color': '#1e40af',
            'background_color': '#f8fafc',
            'secondary_background': '#ffffff',
            'text_color': '#1e293b'
        },
        'dark': {
            'primary_color': '#3b82f6',
            'background_color': '#0f172a',
            'secondary_background': '#1e293b',
            'text_color': '#f1f5f9'
        }
    }
    
    # Chart and visualization settings
    CHART_CONFIG = {
        'height': 500,
        'width': None,  # Auto-width
        'theme': 'medical',
        'color_palette': ['#1e40af', '#14b8a6', '#f59e0b', '#dc2626', '#16a34a'],
        'font_family': 'Inter, -apple-system, BlinkMacSystemFont, sans-serif'
    }
    
    # Animation and interaction settings
    ANIMATION_CONFIG = {
        'enabled': True,
        'duration': 300,  # milliseconds
        'easing': 'ease-in-out'
    }

# Performance Configuration
class PerformanceConfig:
    """Performance optimization settings"""
    
    # Streamlit configuration
    MAX_MESSAGE_SIZE = 200 * 1024 * 1024  # 200MB
    MAX_UPLOAD_SIZE = 50 * 1024 * 1024   # 50MB
    
    # Data processing limits
    MAX_ROWS_DISPLAY = 10000  # Maximum rows to display in tables
    MAX_PATIENTS_BATCH = 100  # Maximum patients for batch prediction
    
    # SHAP computation limits
    SHAP_TIMEOUT_SECONDS = 30  # Timeout for SHAP computations
    MAX_SHAP_SAMPLES = 1000   # Maximum samples for SHAP background
    
    # Memory management
    MEMORY_THRESHOLD_MB = 1000  # Memory usage threshold for warnings

# Security Configuration
class SecurityConfig:
    """Security and validation settings"""
    
    # Input validation settings
    MAX_INPUT_LENGTH = 1000  # Maximum length for text inputs
    ALLOWED_FILE_TYPES = ['.csv', '.json', '.xlsx']  # Allowed upload file types
    
    # Content Security Policy
    CSP_SETTINGS = {
        'default-src': "'self'",
        'script-src': "'self' 'unsafe-inline'",
        'style-src': "'self' 'unsafe-inline'",
        'img-src': "'self' data: https:",
        'connect-src': "'self'"
    }
    
    # Rate limiting (for future API implementation)
    RATE_LIMIT = {
        'predictions_per_minute': 60,
        'requests_per_hour': 1000
    }

# Logging Configuration
class LoggingConfig:
    """Logging and monitoring settings"""
    
    # Log levels
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Log file settings
    LOG_DIR = PROJECT_ROOT / "logs"
    LOG_FILE = LOG_DIR / "smartcancer.log"
    MAX_LOG_SIZE_MB = 10
    BACKUP_COUNT = 5
    
    # Analytics settings
    ANALYTICS_ENABLED = os.getenv('ANALYTICS_ENABLED', 'true').lower() == 'true'
    
    # Error tracking
    ERROR_TRACKING = {
        'enabled': True,
        'sample_rate': 1.0,  # 100% error tracking in development
        'max_breadcrumbs': 50
    }

# Development and Debug Configuration
class DebugConfig:
    """Development and debugging settings"""
    
    # Debug mode
    DEBUG_MODE = os.getenv('DEBUG', 'false').lower() == 'true'
    
    # Development features
    DEV_FEATURES = {
        'show_debug_info': DEBUG_MODE,
        'enable_profiling': DEBUG_MODE,
        'verbose_logging': DEBUG_MODE,
        'mock_data': False  # Set to True to use synthetic data only
    }
    
    # Testing configuration
    TEST_CONFIG = {
        'run_tests_on_startup': False,
        'test_data_size': 100,  # Number of synthetic test records
        'enable_smoke_tests': True
    }

# Feature Flags
class FeatureFlags:
    """Feature toggle configuration"""
    
    # Core features
    ENABLE_DATA_EXPLORATION = True
    ENABLE_PREDICTIONS = True
    ENABLE_SHAP_EXPLANATIONS = True
    ENABLE_MODEL_EVALUATION = True
    ENABLE_EDUCATIONAL_TOOLS = True
    
    # Advanced features
    ENABLE_DEMO_MODE = True
    ENABLE_BATCH_PREDICTIONS = True
    ENABLE_EXPORT_FEATURES = True
    ENABLE_COMPARISON_TOOLS = True
    
    # Experimental features
    ENABLE_MULTILINGUAL = False  # Hindi/English support
    ENABLE_REAL_TIME_UPDATES = False
    ENABLE_COLLABORATIVE_FEATURES = False

# Environment-specific Settings
class EnvironmentConfig:
    """Environment-specific configuration"""
    
    # Environment detection
    ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')
    
    # Environment-specific settings
    ENVIRONMENTS = {
        'development': {
            'debug': True,
            'cache_ttl_multiplier': 0.1,  # Shorter cache for development
            'enable_hot_reload': True,
            'mock_external_services': True
        },
        'staging': {
            'debug': False,
            'cache_ttl_multiplier': 0.5,
            'enable_hot_reload': False,
            'mock_external_services': False
        },
        'production': {
            'debug': False,
            'cache_ttl_multiplier': 1.0,
            'enable_hot_reload': False,
            'mock_external_services': False
        }
    }
    
    @classmethod
    def get_current_config(cls) -> Dict:
        """Get configuration for current environment"""
        return cls.ENVIRONMENTS.get(cls.ENVIRONMENT, cls.ENVIRONMENTS['development'])

# API Configuration (for future use)
class APIConfig:
    """API configuration for external integrations"""
    
    # External API endpoints (placeholder for future integrations)
    EXTERNAL_APIS = {
        'medical_database': os.getenv('MEDICAL_DB_URL', ''),
        'drug_interactions': os.getenv('DRUG_API_URL', ''),
        'clinical_trials': os.getenv('TRIALS_API_URL', '')
    }
    
    # API timeouts and retries
    REQUEST_TIMEOUT = 30  # seconds
    MAX_RETRIES = 3
    RETRY_DELAY = 1  # seconds

# ... (existing content of APIConfig) ...

# --- Main Application Configuration ---
class AppConfig:
    """
    Master configuration class that aggregates all other settings.
    Provides a single point of access to all application configurations.
    """
    PATHS = DataPaths
    CACHE = CacheConfig
    UI = UIConfig
    SECURITY = SecurityConfig
    FEATURES = FeatureFlags
    PERFORMANCE = PerformanceConfig
    
    # Direct access to common settings
    PAGE_TITLE = UI.APP_TITLE
    PAGE_ICON = UI.APP_ICON
    LAYOUT = UI.LAYOUT
    SIDEBAR_STATE = UI.SIDEBAR_STATE

# Validation Functions
def validate_paths() -> bool:
    """
    Validate that all required paths exist and are accessible.
    
    Returns:
        bool: True if all paths are valid, False otherwise
    """
    required_dirs = [
        DataPaths.DATA_DIR,
        DataPaths.MODELS_DIR,
        DataPaths.ASSETS_DIR
    ]
    
    for path in required_dirs:
        if not path.exists():
            print(f"Warning: Required directory does not exist: {path}")
            return False
    
    return True

def get_config_summary() -> Dict:
    """
    Get a summary of current configuration settings.
    
    Returns:
        Dict: Configuration summary for debugging and monitoring
    """
    return {
        'app_version': UIConfig.APP_VERSION,
        'environment': EnvironmentConfig.ENVIRONMENT,
        'debug_mode': DebugConfig.DEBUG_MODE,
        'cache_ttl': CacheConfig.DATA_CACHE_TTL,
        'paths_valid': validate_paths(),
        'features_enabled': {
            'data_exploration': FeatureFlags.ENABLE_DATA_EXPLORATION,
            'predictions': FeatureFlags.ENABLE_PREDICTIONS,
            'shap_explanations': FeatureFlags.ENABLE_SHAP_EXPLANATIONS,
            'demo_mode': FeatureFlags.ENABLE_DEMO_MODE
        }
    }

# Export commonly used configurations
__all__ = [
    'DataPaths',
    'CacheConfig', 
    'UIConfig',
    'PerformanceConfig',
    'SecurityConfig',
    'LoggingConfig',
    'DebugConfig',
    'FeatureFlags',
    'EnvironmentConfig',
    'APIConfig',
    'validate_paths',
    'get_config_summary'
]