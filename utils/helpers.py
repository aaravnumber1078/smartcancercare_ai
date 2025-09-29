# smartcancercare_ai/utils/helpers.py

"""
A collection of general-purpose helper functions that support various
tasks across the application, such as loading assets, formatting data,
and managing application state.
"""

import base64
from pathlib import Path
import streamlit as st
from typing import Dict, Any

from config.settings import AppConfig

@st.cache_data
def load_custom_css(file_path: Path):
    """
    Loads a CSS file and injects it into the Streamlit app.
    """
    try:
        with open(file_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.error(f"CSS file not found at {file_path}. Please check the path.")

def get_image_as_base64(file_path: Path) -> str:
    """
    Reads an image file and encodes it as a base64 string.
    Useful for embedding images directly into HTML/CSS, for example,
    as background images in Streamlit components.
    """
    try:
        with open(file_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""

def initialize_session_state():
    """
    Initializes the Streamlit session state with default values.
    This function is called once at the beginning of the app's lifecycle
    to ensure that all necessary state variables are defined.
    """
    defaults: Dict[str, Any] = {
        "current_page": "welcome",
        "prediction": None,
        "shap_values": None,
        "patient_data": None,
        "form_submitted": False,
        "show_advanced": False,
        "demo_mode": False,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def set_page_config():
    """
    Configures the Streamlit page with settings defined in the AppConfig.
    This includes the page title, icon, layout, and initial sidebar state.
    """
    st.set_page_config(
        page_title=AppConfig.PAGE_TITLE,
        page_icon=AppConfig.PAGE_ICON,
        layout=AppConfig.LAYOUT,
        initial_sidebar_state=AppConfig.SIDEBAR_STATE,
    )

def display_app_header():
    """
    Displays the main application header, including the logo and title.
    The logo is embedded as a base64 image to avoid external dependencies.
    """
    # The logo part is commented out as we don't have a logo file yet.
    # logo_base64 = get_image_as_base64(AppConfig.PATHS.APP_LOGO)
    st.markdown(f"""
        <div style="text-align: center; margin-bottom: 2rem;">
            <h1 style="margin-top: 0.5rem;">{AppConfig.PAGE_TITLE}</h1>
            <p style="color: #888;">A Decision Support Tool for Breast Cancer Treatment</p>
        </div>
    """, unsafe_allow_html=True)

