# smartcancercare_ai/components/dashboard_display.py

"""
This module provides components for displaying the prediction results
and other data visualizations on the dashboard.
"""

import streamlit as st
from typing import Dict, Any

from components.ui_components import styled_header, result_card, show_patient_context
from components.shap_viz import render_shap_explanation

def display_prediction_results(
    prediction: str,
    confidence: float,
    patient_data: Dict[str, Any],
    shap_values: Any,
    base_value: float
):
    """
    Renders the complete prediction output section, including the recommended
    treatment, confidence score, and the SHAP explanation.

    Args:
        prediction: The predicted treatment name.
        confidence: The model's confidence in the prediction.
        patient_data: The original input data from the user.
        shap_values: The calculated SHAP values for the prediction.
        base_value: The base value from the SHAP explainer.
    """
    styled_header(
        title="Prediction Results",
        subtitle="AI-powered treatment recommendation and explanation.",
        icon="🎯"
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        result_card(
            title="Recommended Treatment",
            value=prediction,
            icon="💊"
        )

    with col2:
        result_card(
            title="Confidence Score",
            value=f"{confidence:.1%}",
            icon="📈"
        )

    st.info(
        "**Disclaimer:** This is an educational tool. All treatment decisions must be made by a qualified medical professional.",
        icon="⚠️"
    )

    render_shap_explanation(shap_values, base_value, patient_data)

    show_patient_context(patient_data)
