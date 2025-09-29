# smartcancercare_ai/core/inference.py

"""
This module contains the core logic for making predictions with the
loaded machine learning model. It preprocesses input data, runs the
prediction, and formats the output.
"""

import pandas as pd
import numpy as np
from typing import Any, Dict, Tuple

from config.medical_constants import (
    MODEL_FEATURE_ORDER, TREATMENT_MAP, CANCER_STAGE_OPTIONS,
    SMOKING_STATUS_MAP, ALCOHOL_INTAKE_MAP, LYMPH_NODE_STATUS_MAP,
    HORMONE_RECEPTOR_STATUS_MAP, MENOPAUSAL_STATUS_MAP, 
    BREAST_LUMP_MAP, BREAST_PAIN_MAP
)
from core.data_loader import load_model_and_encoders

def preprocess_for_prediction(
    input_data: Dict[str, Any]
) -> pd.DataFrame:
    """
    Prepares a single patient's data for prediction.

    This involves:
    1. Converting the input dictionary to a pandas DataFrame.
    2. Manually encoding categorical features.
    3. Creating one-hot encoded columns for Cancer Stage.
    4. Reordering the columns to match the exact order the model was trained on.

    Args:
        input_data: A dictionary of feature-value pairs from the form.

    Returns:
        A pandas DataFrame with one row, ready for the model.
    """
    # Start with the input data
    processed_data = input_data.copy()
    
    # Apply manual encoding for binary/categorical features
    if "Smoking_Status" in processed_data:
        processed_data["Smoking_Status"] = SMOKING_STATUS_MAP.get(processed_data["Smoking_Status"], 0)
    
    if "Alcohol_Intake" in processed_data:
        processed_data["Alcohol_Intake"] = ALCOHOL_INTAKE_MAP.get(processed_data["Alcohol_Intake"], 0)
    
    if "Lymph_Node_Status" in processed_data:
        processed_data["Lymph_Node_Status"] = LYMPH_NODE_STATUS_MAP.get(processed_data["Lymph_Node_Status"], 0)
    
    if "Hormone_Receptor_Status" in processed_data:
        processed_data["Hormone_Receptor_Status"] = HORMONE_RECEPTOR_STATUS_MAP.get(processed_data["Hormone_Receptor_Status"], 0)
    
    if "Menopausal_Status" in processed_data:
        processed_data["Menopausal_Status"] = MENOPAUSAL_STATUS_MAP.get(processed_data["Menopausal_Status"], 0)
    
    if "Breast_Lump" in processed_data:
        processed_data["Breast_Lump"] = BREAST_LUMP_MAP.get(processed_data["Breast_Lump"], 0)
    
    if "Breast_Pain" in processed_data:
        processed_data["Breast_Pain"] = BREAST_PAIN_MAP.get(processed_data["Breast_Pain"], 0)
    
    # Handle Cancer Stage one-hot encoding
    cancer_stage = processed_data.get("Cancer_Stage", "Unknown")
    
    # Create one-hot encoded columns for Cancer Stage
    processed_data["Cancer_Stage_Stage II"] = 1 if cancer_stage == "Stage II" else 0
    processed_data["Cancer_Stage_Stage III"] = 1 if cancer_stage == "Stage III" else 0
    processed_data["Cancer_Stage_Stage IV"] = 1 if cancer_stage == "Stage IV" else 0
    processed_data["Cancer_Stage_Unknown"] = 1 if cancer_stage == "Unknown" else 0
    
    # Remove the original Cancer_Stage column
    if "Cancer_Stage" in processed_data:
        del processed_data["Cancer_Stage"]
    
    # Convert to DataFrame
    df = pd.DataFrame([processed_data])
    
    # Ensure all required columns are present with default values
    for col in MODEL_FEATURE_ORDER:
        if col not in df.columns:
            df[col] = 0  # Default value for missing features
    
    # Reorder columns to match the model's training order
    df = df[MODEL_FEATURE_ORDER]
    
    # Ensure all data types are numeric
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    
    return df

def get_prediction(
    input_data: Dict[str, Any]
) -> Tuple[str, float]:
    """
    Orchestrates the full prediction process for a single patient.

    Args:
        input_data: A dictionary of feature-value pairs from the form.

    Returns:
        A tuple containing:
        - The predicted treatment name (str).
        - The prediction probability (float).

    Raises:
        Exception: If the model fails to load, or if prediction fails.
    """
    try:
        model, _ = load_model_and_encoders() # We don't need encoders anymore here
    except Exception as e:
        raise Exception(f"Failed to load model assets: {e}")

    # Preprocess the raw input data
    processed_df = preprocess_for_prediction(input_data)

    # Make the prediction
    try:
        prediction_proba = model.predict_proba(processed_df)
        prediction_index = np.argmax(prediction_proba)
        confidence = prediction_proba[0][prediction_index]

        # Map the prediction index to the treatment name
        predicted_treatment = TREATMENT_MAP.get(prediction_index, "Unknown Treatment")

        return predicted_treatment, float(confidence)
    except Exception as e:
        raise Exception(f"Prediction failed: {e}")
