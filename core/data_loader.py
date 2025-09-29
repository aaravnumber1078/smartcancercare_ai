# smartcancercare_ai/core/data_loader.py

"""
Handles loading of all necessary data assets, including the trained model,
label encoders, and the dataset itself. Uses Streamlit's caching to optimize
performance by avoiding redundant file I/O.
"""

import pandas as pd
import joblib
import streamlit as st
from pathlib import Path
from typing import Any, Tuple, Dict

from config.settings import AppConfig

@st.cache_resource
def load_model_and_encoders() -> Tuple[Any, Dict[str, Any]]:
    """
    Loads the pre-trained XGBoost model and associated label encoders from disk.

    The `st.cache_resource` decorator ensures that the model and encoders are loaded
    only once per session, which is crucial for performance.

    Returns:
        A tuple containing:
        - The loaded model object.
        - A dictionary of loaded label encoders.

    Raises:
        FileNotFoundError: If the model or encoder files are not found.
    """
    model_path = AppConfig.PATHS.XGB_MODEL_FILE
    encoders_path = AppConfig.PATHS.LABEL_ENCODER_FILE

    if not model_path.exists():
        st.error(f"Fatal Error: Model file not found at {model_path}")
        raise FileNotFoundError(f"Model file not found at {model_path}")

    if not encoders_path.exists():
        st.error(f"Fatal Error: Encoders file not found at {encoders_path}")
        raise FileNotFoundError(f"Encoders file not found at {encoders_path}")

    try:
        model = joblib.load(model_path)
        encoders = joblib.load(encoders_path)
        return model, encoders
    except Exception as e:
        st.error(f"Error loading model or encoders: {e}")
        raise

@st.cache_data
def load_dataset() -> pd.DataFrame:
    """
    Loads the cleaned breast cancer dataset.

    The `st.cache_data` decorator caches the DataFrame, so the CSV file is read
    from disk only once.

    Returns:
        A pandas DataFrame containing the dataset.

    Raises:
        FileNotFoundError: If the data file is not found.
    """
    data_path = AppConfig.PATHS.CLEANED_DATA_FILE
    if not data_path.exists():
        st.error(f"Fatal Error: Dataset file not found at {data_path}")
        raise FileNotFoundError(f"Dataset file not found at {data_path}")

    try:
        df = pd.read_csv(data_path)
        return df
    except Exception as e:
        st.error(f"Error loading dataset: {e}")
        raise

def get_feature_info() -> Dict[str, Any]:
    """
    Provides metadata about the features in the dataset, such as unique values
    for categorical features and min/max for numerical ones. This is useful
    for dynamically populating UI elements like sliders and dropdowns.

    Returns:
        A dictionary where keys are feature names and values are their metadata.
    """
    df = load_dataset()
    info = {}
    for col in df.columns:
        if df[col].dtype == 'object' or df[col].nunique() < 20: # Heuristic for categorical
            info[col] = {
                "type": "categorical",
                "values": df[col].unique().tolist()
            }
        else: # Numerical
            info[col] = {
                "type": "numerical",
                "min": df[col].min(),
                "max": df[col].max()
            }
    return info
