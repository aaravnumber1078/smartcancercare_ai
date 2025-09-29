# smartcancercare_ai/components/ui_components.py

"""
A collection of reusable, generic UI components that can be used across
different pages of the application to maintain a consistent look and feel.
"""

import streamlit as st

def styled_header(title: str, subtitle: str, icon: str = "✅"):
    """
    Displays a consistently styled header with an icon, title, and subtitle.
    """
    st.markdown(f"""
        <div style="display: flex; align-items: center; margin-bottom: 1rem;">
            <span style="font-size: 2.5rem; margin-right: 1rem;">{icon}</span>
            <div>
                <h2 style="margin: 0; padding: 0;">{title}</h2>
                <p style="margin: 0; padding: 0; color: #888;">{subtitle}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

def result_card(title: str, value: str, unit: str = "", icon: str = "💡"):
    """
    Displays a single, important result in a visually distinct card.
    """
    st.markdown(f"""
        <div style="
            background-color: #f0f2f6;
            border-left: 5px solid #1E90FF;
            padding: 1rem 1.5rem;
            border-radius: 5px;
            margin-bottom: 1rem;
        ">
            <p style="font-size: 0.9rem; color: #555; margin: 0;">{title}</p>
            <p style="font-size: 1.75rem; font-weight: bold; margin: 0;">
                {value} <span style="font-size: 1rem; font-weight: normal;">{unit}</span>
            </p>
        </div>
    """, unsafe_allow_html=True)

def display_error_messages(errors: dict):
    """
    Displays a list of error messages in a styled error box.
    """
    if errors:
        st.error("Please correct the following errors:")
        for field, message in errors.items():
            st.write(f"- **{field.replace('_', ' ').title()}:** {message}")

def show_patient_context(patient_data: dict):
    """
    Displays the submitted patient data for context next to the results.
    """
    if patient_data:
        with st.expander("Show Submitted Patient Data", expanded=False):
            st.json(patient_data)

def render_divider():
    """
    Renders a horizontal line to visually separate sections.
    """
    st.markdown("---")
