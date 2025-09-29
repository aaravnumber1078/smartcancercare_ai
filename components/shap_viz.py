# smartcancercare_ai/components/shap_viz.py

"""
This module is dedicated to rendering SHAP (SHapley Additive exPlanations)
visualizations within the Streamlit application.
"""

import streamlit as st
import shap
from typing import Any, Dict

from core.explainer import plot_shap_force_plot
from config.medical_constants import MODEL_FEATURE_ORDER

def render_shap_explanation(
    shap_values: Any,
    base_value: float,
    patient_data: Dict[str, Any]
):
    """
    Renders the SHAP force plot and a summary of feature contributions.

    Args:
        shap_values: The raw SHAP values for the prediction.
        base_value: The base value from the SHAP explainer.
        patient_data: The dictionary of feature-value pairs from the form.
    """
    st.subheader("Prediction Explanation")

    if shap_values is not None and base_value is not None:
        # Create the SHAP force plot
        force_plot = plot_shap_force_plot(
            base_value,
            shap_values,
            feature_names=MODEL_FEATURE_ORDER
        )

        # Embed the plot in Streamlit
        if force_plot:
            # Check if it's a SHAP HTML plot or a Plotly figure
            if hasattr(force_plot, 'html'):
                st.components.v1.html(force_plot.html(), height=200)
            else:
                # It's a Plotly figure (our fallback)
                st.plotly_chart(force_plot, use_container_width=True)

        # Display a more detailed breakdown
        with st.expander("View Detailed Feature Contributions"):
            st.write("""
            The plot above shows the factors that influenced the prediction.
            - **Features in blue** pushed the prediction towards Hormonal Therapy.
            - **Features in red** pushed the prediction towards Chemotherapy.
            The length of the bar indicates the magnitude of the feature's impact.
            """)

            # Create a more readable summary of contributions
            # Ensure shap_values is a 1D array
            if hasattr(shap_values, 'flatten'):
                shap_vals_flat = shap_values.flatten()
            else:
                shap_vals_flat = shap_values
                
            feature_contributions = sorted(
                zip(MODEL_FEATURE_ORDER, shap_vals_flat),
                key=lambda x: abs(x[1]),
                reverse=True
            )

            st.write("Top 5 influencing factors for this patient:")
            for feature, shap_value in feature_contributions[:5]:
                direction = "increases risk (towards Chemo)" if shap_value > 0 else "decreases risk (towards Hormonal)"
                st.write(
                    f"- **{feature.replace('_', ' ').title()}**: {patient_data.get(feature, 'N/A')} "
                    f"(Impact: {shap_value:.2f} - {direction})"
                )
    else:
        st.warning("Could not display SHAP explanation for this prediction.")
