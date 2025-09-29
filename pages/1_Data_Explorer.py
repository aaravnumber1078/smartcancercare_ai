# pages/1_Data_Explorer.py

"""
@description
This page provides an interactive data exploration dashboard for the breast cancer dataset.
It allows users to visualize patient demographics, treatment distributions, and feature correlations.

@dependencies
- streamlit
- pandas
- plotly.express
- core.data_loader
- components.ui_components
"""

import streamlit as st
import plotly.express as px
from core.data_loader import load_dataset
from components.ui_components import styled_header, render_divider

def render_data_explorer():
    """
    Main function to render the data exploration page.
    """
    styled_header(
        title="Data Explorer",
        subtitle="Interactive analysis of the breast cancer dataset.",
        icon="📊"
    )

    try:
        df = load_dataset()
    except FileNotFoundError:
        st.error("Dataset not found. Please ensure `cleaned_data.csv` is in the `data/` directory.")
        return

    st.write(f"The dataset contains **{df.shape[0]}** records and **{df.shape[1]}** features.")

    render_divider()

    # --- Visualization Section ---
    st.subheader("Patient Demographics")
    col1, col2 = st.columns(2)
    with col1:
        # Age distribution
        fig_age = px.histogram(df, x="Age", title="Age Distribution of Patients", nbins=30)
        st.plotly_chart(fig_age, use_container_width=True)

    with col2:
        # Menopausal Status distribution
        fig_meno = px.pie(df, names="Menopausal_Status", title="Patient Distribution by Menopausal Status")
        st.plotly_chart(fig_meno, use_container_width=True)

    render_divider()

    st.subheader("Clinical Characteristics")
    col3, col4 = st.columns(2)
    with col3:
        # Tumor size distribution
        fig_tumor_size = px.histogram(df, x="Tumor_Size_mm", title="Tumor Size Distribution (mm)")
        st.plotly_chart(fig_tumor_size, use_container_width=True)

    with col4:
        # Treatment distribution (assuming a 'Treatment' column exists)
        if 'Treatment' in df.columns:
            fig_treatment = px.pie(df, names="Treatment", title="Distribution of Recommended Treatments")
            st.plotly_chart(fig_treatment, use_container_width=True)
        else:
            st.info("Treatment data not available for this visualization.")

    render_divider()

    st.subheader("Feature Correlation Heatmap")
    st.write("Analyze the correlation between different numerical features in the dataset.")

    # Select only numerical columns for correlation
    numerical_df = df.select_dtypes(include=['float64', 'int64'])
    corr = numerical_df.corr()

    fig_heatmap = px.imshow(
        corr,
        text_auto=True,
        aspect="auto",
        title="Correlation Matrix of Numerical Features"
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)

    with st.expander("View Raw Data"):
        st.dataframe(df)


if __name__ == "__main__":
    st.set_page_config(page_title="Data Explorer", layout="wide")
    # This allows running the page standalone for development
    # In production, it's run as part of the main app
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    render_data_explorer()
