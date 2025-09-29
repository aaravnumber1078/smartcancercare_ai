# smartcancercare_ai/components/prediction_form.py

"""
This module contains the function to render the main prediction form
where users input patient data.
"""

import streamlit as st
from typing import Dict, Any

from config.medical_constants import (
    FEATURE_RANGES, CANCER_STAGE_OPTIONS,
    SMOKING_STATUS_MAP, ALCOHOL_INTAKE_MAP, LYMPH_NODE_STATUS_MAP,
    HORMONE_RECEPTOR_STATUS_MAP, MENOPAUSAL_STATUS_MAP, 
    BREAST_LUMP_MAP, BREAST_PAIN_MAP
)
from components.ui_components import styled_header

# Sample data for demo mode
DEMO_DATA = {
    "Age": 62,
    "Tumor_Size_mm": 35,
    "Cancer_Stage": "Stage III",
    "Lymph_Node_Status": "Yes",
    "Hormone_Receptor_Status": "Negative",
    "Smoking_Status": "No",
    "Alcohol_Intake": "No",
    "Menopausal_Status": "Post-menopausal",
    "Breast_Lump": "Yes",
    "Breast_Pain": "No",
    "Number_of_Children": 2,
    "Age_at_Menarche": 13,
}

def render_prediction_form() -> Dict[str, Any]:
    """
    Renders the patient data input form and returns the collected data.

    The form uses a variety of Streamlit input widgets, including sliders,
    select boxes, and number inputs, to provide a user-friendly experience.
    The layout is organized into columns for better readability.

    Returns:
        A dictionary containing the data entered by the user.
    """
    styled_header(
        title="Patient Data Input",
        subtitle="Enter the patient's clinical information for treatment prediction.",
        icon="📝"
    )

    form_data = {}
    use_demo_data = st.session_state.get("demo_mode", False)

    with st.form("prediction_form"):
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Demographics")
            form_data["Age"] = st.number_input(
                "Age",
                min_value=int(FEATURE_RANGES["Age"][0]),
                max_value=int(FEATURE_RANGES["Age"][1]),
                value=DEMO_DATA["Age"] if use_demo_data else 55,
                help="Patient's age at time of diagnosis"
            )
            
            form_data["Number_of_Children"] = st.number_input(
                "Number of Children",
                min_value=int(FEATURE_RANGES["Number_of_Children"][0]),
                max_value=int(FEATURE_RANGES["Number_of_Children"][1]),
                value=DEMO_DATA["Number_of_Children"] if use_demo_data else 2,
                help="Number of children the patient has"
            )
            
            form_data["Age_at_Menarche"] = st.number_input(
                "Age at Menarche",
                min_value=int(FEATURE_RANGES["Age_at_Menarche"][0]),
                max_value=int(FEATURE_RANGES["Age_at_Menarche"][1]),
                value=DEMO_DATA["Age_at_Menarche"] if use_demo_data else 13,
                help="Age when patient first menstruated"
            )

            st.subheader("Tumor Information")
            form_data["Tumor_Size_mm"] = st.number_input(
                "Tumor Size (mm)",
                min_value=float(FEATURE_RANGES["Tumor_Size_mm"][0]),
                max_value=float(FEATURE_RANGES["Tumor_Size_mm"][1]),
                value=float(DEMO_DATA["Tumor_Size_mm"]) if use_demo_data else 20.0,
                step=1.0,
                help="Size of the primary tumor in millimeters"
            )
            
            form_data["Cancer_Stage"] = st.selectbox(
                "Cancer Stage",
                options=CANCER_STAGE_OPTIONS,
                index=CANCER_STAGE_OPTIONS.index(DEMO_DATA["Cancer_Stage"]) if use_demo_data else 0,
                help="The stage of cancer progression"
            )

        with col2:
            st.subheader("Medical Status")
            form_data["Lymph_Node_Status"] = st.selectbox(
                "Lymph Node Status",
                options=list(LYMPH_NODE_STATUS_MAP.keys()),
                index=list(LYMPH_NODE_STATUS_MAP.keys()).index(DEMO_DATA["Lymph_Node_Status"]) if use_demo_data else 0,
                help="Whether cancer has spread to nearby lymph nodes"
            )
            
            form_data["Hormone_Receptor_Status"] = st.selectbox(
                "Hormone Receptor Status",
                options=list(HORMONE_RECEPTOR_STATUS_MAP.keys()),
                index=list(HORMONE_RECEPTOR_STATUS_MAP.keys()).index(DEMO_DATA["Hormone_Receptor_Status"]) if use_demo_data else 0,
                help="Whether cancer cells have hormone receptors"
            )
            
            form_data["Menopausal_Status"] = st.selectbox(
                "Menopausal Status",
                options=list(MENOPAUSAL_STATUS_MAP.keys()),
                index=list(MENOPAUSAL_STATUS_MAP.keys()).index(DEMO_DATA["Menopausal_Status"]) if use_demo_data else 0,
                help="Patient's menopausal status"
            )

            st.subheader("Lifestyle & Symptoms")
            form_data["Smoking_Status"] = st.selectbox(
                "Smoking Status",
                options=list(SMOKING_STATUS_MAP.keys()),
                index=list(SMOKING_STATUS_MAP.keys()).index(DEMO_DATA["Smoking_Status"]) if use_demo_data else 0,
                help="Whether the patient is a smoker"
            )
            
            form_data["Alcohol_Intake"] = st.selectbox(
                "Alcohol Intake",
                options=list(ALCOHOL_INTAKE_MAP.keys()),
                index=list(ALCOHOL_INTAKE_MAP.keys()).index(DEMO_DATA["Alcohol_Intake"]) if use_demo_data else 0,
                help="Whether the patient consumes alcohol"
            )
            
            form_data["Breast_Lump"] = st.selectbox(
                "Breast Lump",
                options=list(BREAST_LUMP_MAP.keys()),
                index=list(BREAST_LUMP_MAP.keys()).index(DEMO_DATA["Breast_Lump"]) if use_demo_data else 0,
                help="Whether the patient has a breast lump"
            )
            
            form_data["Breast_Pain"] = st.selectbox(
                "Breast Pain",
                options=list(BREAST_PAIN_MAP.keys()),
                index=list(BREAST_PAIN_MAP.keys()).index(DEMO_DATA["Breast_Pain"]) if use_demo_data else 0,
                help="Whether the patient experiences breast pain"
            )

        submitted = st.form_submit_button("Predict Treatment", use_container_width=True)
        if submitted:
            st.session_state.form_submitted = True

    return form_data if st.session_state.get("form_submitted", False) else None
