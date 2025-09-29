# smartcancercare_ai/core/explainer.py

"""
This module is responsible for generating and visualizing SHAP (SHapley
Additive exPlanations) values to provide transparency into the model's
predictions.
"""

import shap
import pandas as pd
import numpy as np
import streamlit as st
from typing import Any, Dict, Tuple

from core.data_loader import load_model_and_encoders
from core.inference import preprocess_for_prediction

# Create a global explainer object, cached for performance.
# The explainer is computationally expensive to create, so we only do it once.
@st.cache_resource
def get_explainer(_model: Any) -> shap.TreeExplainer:
    """
    Creates and returns a SHAP TreeExplainer for the given model.
    """
    return shap.TreeExplainer(_model)

def generate_shap_values(
    input_data: Dict[str, Any]
) -> Tuple[Any, Any]:
    """
    Generates SHAP values for a single prediction.

    Args:
        input_data: The dictionary of feature-value pairs from the form.

    Returns:
        A tuple containing:
        - The raw SHAP values.
        - The base value (expected model output over the dataset).
    """
    try:
        model, _ = load_model_and_encoders()  # We don't need encoders anymore
        explainer = get_explainer(model)

        # Preprocess the data just as we do for prediction
        processed_df = preprocess_for_prediction(input_data)

        # Calculate SHAP values
        shap_values = explainer.shap_values(processed_df)
        base_value = explainer.expected_value

        # For binary classification, shap_values is a list of arrays for each class
        # We want the SHAP values for the positive class (class 1)
        if isinstance(shap_values, list):
            # Take the SHAP values for the positive class (index 1)
            shap_vals = shap_values[1][0]
            base_val = base_value[1] if isinstance(base_value, (list, tuple)) else base_value
            return shap_vals, base_val
        else:
            # For single output, take the first row
            return shap_values[0], base_value
    except Exception as e:
        st.error(f"Could not generate SHAP explanations: {e}")
        return None, None

def plot_shap_force_plot(
    base_value: float,
    shap_values: Any,
    feature_names: list
) -> Any:
    """
    Creates a SHAP force plot, which is a powerful visualization for
    understanding a single prediction.

    Args:
        base_value: The expected model output.
        shap_values: The SHAP values for the prediction.
        feature_names: The list of feature names corresponding to the shap_values.

    Returns:
        A SHAP force plot object that can be rendered in Streamlit.
    """
    try:
        # Try SHAP v0.20+ syntax first
        if hasattr(shap, 'plots') and hasattr(shap.plots, 'force'):
            return shap.plots.force(
                base_value,
                shap_values,
                feature_names=feature_names
            )
        else:
            # Fallback to legacy force_plot for older SHAP versions
            return shap.force_plot(
                base_value,
                shap_values,
                feature_names=feature_names,
                matplotlib=False
            )
    except Exception as e:
        # If force plot fails, create a simple bar chart as alternative
        st.warning(f"Could not generate SHAP force plot: {e}")
        st.write("**Alternative: Feature Importance Bar Chart**")
        
        import plotly.graph_objects as go
        
        # Ensure shap_values is a 1D array
        if hasattr(shap_values, 'flatten'):
            shap_vals_flat = shap_values.flatten()
        elif isinstance(shap_values, (list, tuple)):
            shap_vals_flat = np.array(shap_values).flatten()
        else:
            shap_vals_flat = shap_values
        
        # Ensure we have the right number of values
        if len(shap_vals_flat) != len(feature_names):
            # If mismatch, take the first N values or pad with zeros
            if len(shap_vals_flat) > len(feature_names):
                shap_vals_flat = shap_vals_flat[:len(feature_names)]
            else:
                # Pad with zeros if we have fewer values
                padding = [0] * (len(feature_names) - len(shap_vals_flat))
                shap_vals_flat = np.concatenate([shap_vals_flat, padding])
        
        # Create a simple bar chart of feature importance
        feature_importance = list(zip(feature_names, shap_vals_flat))
        feature_importance.sort(key=lambda x: abs(float(x[1])), reverse=True)
        
        top_features = feature_importance[:10]  # Show top 10 features
        names, values = zip(*top_features)
        
        colors = ['red' if v < 0 else 'blue' for v in values]
        
        fig = go.Figure(data=[
            go.Bar(x=list(values), y=list(names), orientation='h',
                   marker_color=colors)
        ])
        fig.update_layout(
            title="Top Feature Contributions to Prediction",
            xaxis_title="SHAP Value (Impact on Prediction)",
            yaxis_title="Features",
            height=400
        )
        
        return fig
