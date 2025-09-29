# pages/4_Presentation_Tools.py

"""
@description
This page contains tools specifically for the hackathon presentation,
such as a demo mode toggle and the ability to export results.

@dependencies
- streamlit
- components.ui_components
"""

import streamlit as st
from components.ui_components import styled_header, render_divider

def render_presentation_tools():
    """
    Main function to render the presentation tools page.
    """
    styled_header(
        title="Presentation Tools",
        subtitle="Features to assist with the hackathon demonstration.",
        icon="🎤"
    )

    st.write("Use the sidebar to control presentation features.")

    # --- Demo Mode Toggle ---
    st.sidebar.title("Presentation Controls")
    demo_mode = st.sidebar.toggle(
        "Enable Demo Mode",
        value=st.session_state.get("demo_mode", False),
        help="Pre-fills the prediction form with sample data for a quick demonstration."
    )
    st.session_state.demo_mode = demo_mode

    if demo_mode:
        st.sidebar.success("Demo Mode is ON")
        st.sidebar.info("Navigate to the **Prediction Studio** to see the pre-filled form.")
    else:
        st.sidebar.warning("Demo Mode is OFF")

    render_divider()

    # --- Export Results ---
    st.subheader("Export Results")
    st.write("Export the latest prediction and explanation as a PDF for your presentation materials.")

    if st.session_state.get("prediction"):
        st.success("Prediction data is available to be exported.")
        if st.button("Generate PDF Report (Coming Soon)"):
            st.info("This feature is under development.")
    else:
        st.warning("No prediction has been made yet. Please run a prediction in the **Prediction Studio** first.")


if __name__ == "__main__":
    st.set_page_config(page_title="Presentation Tools", layout="wide")
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from utils.helpers import initialize_session_state
    
    initialize_session_state()
    render_presentation_tools()
