# pages/3_Educational_Tools.py

"""
@description
This page provides educational resources and consultation tools, including a
case study gallery, what-if scenarios, and patient journey mapping.

@dependencies
- streamlit
- pandas
- components.ui_components
"""

import streamlit as st
import pandas as pd
from components.ui_components import styled_header, render_divider

# --- Sample Data for Educational Tools ---

def get_case_studies():
    """
    Returns a list of sample case studies for the gallery.
    In a real application, this would come from a database or a file.
    """
    return [
        {
            "id": "Case 001",
            "title": "Early-Stage, Hormone-Positive",
            "patient_summary": "52-year-old female, T1, N0, Grade 1, ER/PR positive.",
            "treatment_plan": "Hormonal Therapy was recommended with a high confidence score. The patient responded well with minimal side effects.",
            "key_factors": ["Low tumor grade", "Positive hormone receptor status", "No lymph node involvement"],
            "image": "https://images.unsplash.com/photo-1576091160550-2173dba999ef?w=400"
        },
        {
            "id": "Case 002",
            "title": "Aggressive, Node-Positive",
            "patient_summary": "45-year-old female, T2, N1, Grade 3, ER/PR negative.",
            "treatment_plan": "Chemotherapy was recommended due to the aggressive nature of the tumor and node involvement. This was followed by radiation.",
            "key_factors": ["High tumor grade", "Negative hormone receptor status", "Lymph node involvement"],
            "image": "https://images.unsplash.com/photo-1550831107-1553da8c8464?w=400"
        },
        {
            "id": "Case 003",
            "title": "Locally Advanced, HER2-Negative",
            "patient_summary": "68-year-old female, T3, N2, Grade 2, ER/PR positive.",
            "treatment_plan": "A combination of Chemotherapy and Hormonal Therapy was considered. The model leaned towards Chemotherapy due to the advanced stage.",
            "key_factors": ["Large tumor size (T3)", "Significant node involvement (N2)"],
            "image": "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?w=400"
        }
    ]

# --- Page Rendering Functions ---

def render_case_study_gallery():
    """
    Renders an interactive gallery of patient case studies.
    """
    st.subheader("Case Study Gallery")
    st.write("Explore real-world examples to understand how different patient characteristics influence treatment recommendations.")

    case_studies = get_case_studies()
    
    # Create a selection box for the case studies
    case_titles = [case["title"] for case in case_studies]
    selected_title = st.selectbox("Select a case study to view details:", case_titles)

    # Find the selected case
    selected_case = next((case for case in case_studies if case["title"] == selected_title), None)

    if selected_case:
        col1, col2 = st.columns([1, 2])
        with col1:
            if selected_case.get("image"):
                st.image(selected_case["image"], caption=selected_case["title"], use_column_width=True)
        
        with col2:
            st.markdown(f"**Patient Profile:** {selected_case['patient_summary']}")
            st.markdown(f"**Recommended Treatment & Outcome:** {selected_case['treatment_plan']}")
            
            st.markdown("**Key Factors Influencing Prediction:**")
            for factor in selected_case['key_factors']:
                st.markdown(f"- {factor}")

def render_what_if_scenarios():
    """
    Placeholder for the 'What-If' scenario tool.
    """
    st.subheader("What-If Scenario Simulator")
    st.info("This feature is under development. It will allow you to modify a patient's data to see how it impacts the prediction.")

def render_patient_journey_mapping():
    """
    Placeholder for the patient journey mapping tool.
    """
    st.subheader("Patient Journey Mapping")
    st.info("This feature is under development. It will visualize typical treatment pathways and timelines.")


def render_educational_tools():
    """
    Main function to render the educational tools page.
    """
    styled_header(
        title="Educational & Consultation Tools",
        subtitle="Interactive resources for learning and decision support.",
        icon="🎓"
    )

    render_case_study_gallery()
    render_divider()
    render_what_if_scenarios()
    render_divider()
    render_patient_journey_mapping()


if __name__ == "__main__":
    st.set_page_config(page_title="Educational Tools", layout="wide")
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    render_educational_tools()
