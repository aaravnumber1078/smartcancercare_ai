# smartcancercare_ai/config/medical_constants.py

"""
Central repository for medical domain-specific constants, validation ranges,
and categorical mappings.

This module provides a single source of truth for clinical data constraints
and definitions, ensuring consistency across the application, from data
validation in the input forms to the logic within the ML model's core processing.
"""

from typing import Dict, List, Tuple, Union

# --- Feature Validation Ranges ---
# Defines the plausible physiological or clinical range for each numerical feature.
# Used by:
# - `utils.validators.py` to validate user inputs.
# - Frontend components to set limits on sliders/number inputs.
# Format: "feature_name": (min_value, max_value)
FEATURE_RANGES: Dict[str, Tuple[Union[int, float], Union[int, float]]] = {
    "Age": (18, 100),
    "Tumor_Size_mm": (1, 200),  # Tumor size in millimeters
    "Number_of_Children": (0, 10),
    "Age_at_Menarche": (8, 18),
    "Lymph_Node_Status": (0, 1),  # Binary: 0 = No, 1 = Yes
    "Hormone_Receptor_Status": (0, 1),  # Binary: 0 = Negative, 1 = Positive
    "Smoking_Status": (0, 1),  # Binary: 0 = No, 1 = Yes
    "Alcohol_Intake": (0, 1),  # Binary: 0 = No, 1 = Yes
    "Menopausal_Status": (0, 1),  # Binary: 0 = Pre-menopausal, 1 = Post-menopausal
    "Breast_Lump": (0, 1),  # Binary: 0 = No, 1 = Yes
    "Breast_Pain": (0, 1),  # Binary: 0 = No, 1 = Yes
}

# --- Categorical Feature Mappings ---
# Provides explicit mappings from human-readable labels to the numerical values
# expected by the model, and vice-versa.
# Used by:
# - `core.inference.py` to encode inputs before prediction.
# - Frontend components to display user-friendly dropdown options.

# Cancer Stage - One-hot encoded in the model
CANCER_STAGE_OPTIONS = ["Stage II", "Stage III", "Stage IV", "Unknown"]

# Binary feature mappings
BINARY_OPTIONS = {
    "No": 0,
    "Yes": 1
}

SMOKING_STATUS_MAP = BINARY_OPTIONS
ALCOHOL_INTAKE_MAP = BINARY_OPTIONS
LYMPH_NODE_STATUS_MAP = BINARY_OPTIONS
HORMONE_RECEPTOR_STATUS_MAP = {
    "Negative": 0,
    "Positive": 1
}
MENOPAUSAL_STATUS_MAP = {
    "Pre-menopausal": 0,
    "Post-menopausal": 1
}
BREAST_LUMP_MAP = BINARY_OPTIONS
BREAST_PAIN_MAP = BINARY_OPTIONS

# --- Model Feature Order ---
# Defines the exact order of features that the trained XGBoost model expects.
# This is CRITICAL for prediction to work correctly.
# Based on the actual training data feature_names from the error message
MODEL_FEATURE_ORDER: List[str] = [
    "Age",
    "Tumor_Size_mm", 
    "Cancer_Stage_Stage II",
    "Cancer_Stage_Stage III", 
    "Cancer_Stage_Stage IV",
    "Cancer_Stage_Unknown",
    "Lymph_Node_Status",
    "Hormone_Receptor_Status", 
    "Smoking_Status",
    "Alcohol_Intake",
    "Menopausal_Status",
    "Breast_Lump",
    "Breast_Pain", 
    "Number_of_Children",
    "Age_at_Menarche"
]

# --- Treatment Mappings ---
# Maps the model's output predictions to human-readable treatment names.
# Used in the prediction output display.
TREATMENT_MAP: Dict[int, str] = {
    0: "Chemotherapy + Hormone Therapy",
    1: "Chemotherapy + Surgery", 
    2: "Chemotherapy + Targeted Therapy",
    3: "PARP Inhibitors + Chemotherapy",
    4: "Regular Monitoring or Minor Surgery",
    5: "Surgery + Hormone Therapy (Aromatase Inhibitors)",
    6: "Surgery + Hormone Therapy (Tamoxifen)",
    7: "Surgery + Radiation"
}

# --- Feature Descriptions and Tooltips ---
# Provides user-friendly descriptions for each feature, used in UI tooltips.
# Key: feature_name (as used in the model)
# Value: User-friendly description
FEATURE_DESCRIPTIONS: Dict[str, str] = {
    "Age": "Patient's age at the time of diagnosis.",
    "Tumor_Size_mm": "The size of the primary tumor in millimeters.",
    "Cancer_Stage": "The stage of cancer (Stage II, Stage III, Stage IV, or Unknown).",
    "Lymph_Node_Status": "Whether cancer has spread to nearby lymph nodes (Yes/No).",
    "Hormone_Receptor_Status": "Whether the cancer cells have hormone receptors (Positive/Negative).",
    "Smoking_Status": "Whether the patient is a smoker (Yes/No).",
    "Alcohol_Intake": "Whether the patient consumes alcohol (Yes/No).",
    "Menopausal_Status": "Whether the patient is pre-menopausal or post-menopausal.",
    "Breast_Lump": "Whether the patient has a breast lump (Yes/No).",
    "Breast_Pain": "Whether the patient experiences breast pain (Yes/No).",
    "Number_of_Children": "The number of children the patient has.",
    "Age_at_Menarche": "The age when the patient first menstruated.",
}

# --- List of All Categorical and Numerical Features ---
# Used for validation and ensuring all required inputs are present.
CATEGORICAL_FEATURES: List[str] = [
    "Cancer_Stage",
    "Lymph_Node_Status",
    "Hormone_Receptor_Status",
    "Smoking_Status",
    "Alcohol_Intake",
    "Menopausal_Status",
    "Breast_Lump",
    "Breast_Pain",
]

NUMERICAL_FEATURES: List[str] = [
    "Age",
    "Tumor_Size_mm",
    "Number_of_Children",
    "Age_at_Menarche",
]

# The target variable for the prediction model
TARGET_VARIABLE: str = "Treatment"
