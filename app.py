# app.py — robust, guaranteed-switch version
# Replace your current app.py with this exact file, save, then restart Streamlit.

import streamlit as st
import sys
from pathlib import Path
from datetime import datetime

# Ensure project root in path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Your helpers (keep them)
from utils.helpers import set_page_config, initialize_session_state, load_custom_css
from components.ui_components import render_divider
from config.settings import AppConfig

# Streamlit config
st.set_page_config(page_title="SmartCancerCare AI", layout="wide")

# Debug banner
_debug_ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
st.markdown(
    f"<div style='background:#e0f2fe; color:#082f49; padding:8px 14px; "
    f"border-radius:6px; margin-bottom:8px; font-size:14px; font-weight:600;'>"
    f"🧪 App file loaded: <b>app.py</b> — version: reliable — {_debug_ts}</div>",
    unsafe_allow_html=True,
)

# Exact filenames in pages/ — make sure these match what you have in the pages folder
PAGE_MAP = {
    "Prediction_Studio": "pages/0_Prediction_Studio.py",
    "Data_Explorer": "pages/1_Data_Explorer.py",
    "Model_Evaluation": "pages/2_Model_Evaluation.py",
    "Educational_Tools": "pages/3_Educational_Tools.py",
    "Presentation_Tools": "pages/4_Presentation_Tools.py",
}


def try_switch_to_page_from_query():
    """If ?page=KEY present, attempt to st.switch_page to the mapped file."""
    q = st.query_params
    if "page" not in q:
        return False
    raw = q["page"]
    val = raw[0] if isinstance(raw, list) else raw
    if not val:
        return False

    target = PAGE_MAP.get(val)
    if not target:
        # tolerant fallback
        if val.startswith("pages/") and val.endswith(".py"):
            target = val
        elif val.endswith(".py"):
            target = f"pages/{val}"
        else:
            target = f"pages/{val}.py"

    try:
        st.switch_page(target)
        return True
    except Exception as e:
        st.error(f"Unable to switch to page `{target}`: {e}")
        return True


def render_welcome_page():
    """Render hero + real Streamlit buttons (guaranteed) + disclaimer + footer."""
    # HERO (visual)
    st.markdown(
        """
        <style>
        .sc-hero { border-radius:16px; padding:28px; margin:8px auto 6px auto;
                  max-width:1100px; box-shadow:0 8px 30px rgba(15,23,42,0.08);
                  background:linear-gradient(180deg, rgba(31,111,235,0.08), rgba(255,255,255,0.95)); }
        .sc-badge { display:inline-block; background:linear-gradient(90deg,#1f6feb,#5aa3ff);
                     color:white; padding:6px 10px; border-radius:999px; font-weight:600; font-size:13px; }
        .sc-title { font-size:46px; margin:12px 0 6px 0; color:#06224A; font-weight:800; line-height:1.02; }
        .sc-sub { font-size:18px; font-weight:600; margin-bottom:12px; color:#0f172a; }
        .sc-desc { color:#334155; font-size:15px; line-height:1.5; margin-bottom:18px; max-width:760px; }
        .sc-cta-row { margin-top: 6px; }
        </style>

        <div class="sc-hero">
          <div class="sc-badge">Clinical decision support • Explainable AI</div>
          <div class="sc-title">SmartCancerCare AI</div>
          <div class="sc-sub">Evidence-driven treatment pathway suggestions for breast cancer</div>
          <div class="sc-desc">
            Fast, interpretable predictions to help clinicians explore patient-specific treatment options.
            Interactive SHAP explanations let you inspect which features influenced each recommendation.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- REAL streamlit buttons (these call st.switch_page directly) ---
    st.markdown("<div style='max-width:1100px; margin: 0 auto 6px auto;'>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        if st.button("Try Prediction Studio →", key="btn_prediction", help="Open Prediction Studio page"):
            try:
                st.switch_page(PAGE_MAP["Prediction_Studio"])
            except Exception as e:
                st.error(f"Error opening Prediction Studio: {e}")
    with c2:
        if st.button("Open Data Explorer", key="btn_data", help="Open Data Explorer page"):
            try:
                st.switch_page(PAGE_MAP["Data_Explorer"])
            except Exception as e:
                st.error(f"Error opening Data Explorer: {e}")
    with c3:
        if st.button("Model Evaluation", key="btn_eval", help="Open Model Evaluation page"):
            try:
                st.switch_page(PAGE_MAP["Model_Evaluation"])
            except Exception as e:
                st.error(f"Error opening Model Evaluation: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

    # Compact disclaimer right below Buttons
    st.markdown(
        """
        <div style="max-width:1100px;margin:6px auto;padding:10px 14px;background:#fff8d6;
                    border-left:6px solid #f59e0b;border-radius:6px;color:#000;font-weight:500;">
            ⚠️ <b>Disclaimer:</b> This is an educational tool. All treatment decisions must be made by a qualified medical professional.
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_divider()

    # Footer
    st.markdown(
        "<div style='text-align:center;color:#64748b;font-size:0.9rem;margin-top:6px;'>"
        "SmartCancerCare AI v1.0.0 | Built with ❤️ for Smart India Hackathon<br>"
        "<em>Empowering Healthcare Through AI Innovation</em></div>",
        unsafe_allow_html=True,
    )


def main():
    # initialize your helpers (session state, custom css)
    set_page_config()
    initialize_session_state()
    load_custom_css(AppConfig.PATHS.CUSTOM_CSS)

    # If URL has ?page=... try switching first (so direct links work)
    attempted = try_switch_to_page_from_query()
    if attempted:
        return

    # otherwise render welcome
    render_welcome_page()


if __name__ == "__main__":
    main()
