# pages/0_Prediction_Studio.py

"""
Prediction Studio page for SmartCancerCare AI.

- Inputs patient features via the components.prediction_form UI.
- Runs model inference (core.inference.get_prediction).
- Generates SHAP explanations (core.explainer.generate_shap_values).
- Displays:
    * Clear visible result cards (treatment + confidence).
    * SHAP signed bar chart (top contributors).
    * Expanders: "View Detailed Feature Contributions" and "Show Submitted Patient Data".
    * Human-readable explanation + "Generate Clinical Note" feature for doctors.
"""

import streamlit as st
from html import escape
from datetime import datetime

from components.prediction_form import render_prediction_form
from components.dashboard_display import display_prediction_results  # kept for compatibility
from components.ui_components import display_error_messages, render_divider
from core.inference import get_prediction
from core.explainer import generate_shap_values
from utils.validators import validate_prediction_form

def render_prediction_studio():
    # Render form
    form_data = render_prediction_form()
    render_divider()

    # Process form submission
    if form_data:
        cleaned_data, errors = validate_prediction_form(form_data)
        if errors:
            display_error_messages(errors)
            st.session_state.form_submitted = False
        else:
            try:
                st.session_state.patient_data = cleaned_data

                with st.spinner("Running prediction model..."):
                    prediction, confidence = get_prediction(cleaned_data)
                    st.session_state.prediction = (prediction, confidence)

                with st.spinner("Generating explanations..."):
                    shap_values, base_value = generate_shap_values(cleaned_data)
                    st.session_state.shap_values = (shap_values, base_value)

            except Exception as e:
                st.error(f"An error occurred during prediction: {e}")
                st.session_state.form_submitted = False

    # Display results + explanations if available
    if st.session_state.get("prediction"):
        # Get stored values
        prediction, confidence = st.session_state.prediction
        shap_values, base_value = st.session_state.shap_values
        patient_data = st.session_state.patient_data

        # Visible results tiles
        try:
            recommended_treatment = prediction if prediction is not None else "—"
            try:
                conf_pct = f"{float(confidence) * 100:.1f}%"
            except Exception:
                conf_pct = str(confidence) if confidence is not None else "—"
        except Exception:
            recommended_treatment = "—"
            conf_pct = "—"

        results_html = f"""
        <style>
        .sc-results-row{{ max-width:1100px; margin:18px auto; display:flex; gap:18px; align-items:stretch; flex-wrap:wrap; }}
        .sc-card{{ flex:1 1 48%; min-height:100px; border-radius:10px; padding:18px; box-shadow:0 6px 18px rgba(2,6,23,0.06); background:var(--card-bg,#f3f4f6); }}
        .sc-label{{ color: #334155; font-weight:700; font-size:0.95rem; margin-bottom:6px; }}
        .sc-value-large{{ font-size:34px; font-weight:800; color: #06224A; line-height:1.0; }}
        .sc-treatment-card{{ border-left:6px solid #2b9cff; background: linear-gradient(180deg, rgba(43,156,255,0.06), rgba(255,255,255,0.85)); }}
        .sc-treatment-text{{ color: #0b2f66; font-weight:900; font-size:30px; }}
        .sc-confidence-value{{ color:#073763; font-weight:900; font-size:30px; }}
        @media (prefers-color-scheme: dark) {{
          .sc-card{{ background: #0f1724; color: #e6eef8; }}
          .sc-label{{ color: #a9b7c6; }}
          .sc-value-large{{ color:#e6eef8; }}
          .sc-treatment-card{{ background: linear-gradient(180deg, rgba(43,156,255,0.08), rgba(11,22,35,0.08)); }}
          .sc-treatment-text{{ color:#dff1ff; }}
          .sc-confidence-value{{ color:#bfe3ff; }}
        }}
        </style>

        <div class="sc-results-row">
          <div class="sc-card sc-treatment-card">
            <div class="sc-label">Recommended Treatment</div>
            <div class="sc-treatment-text">{escape(str(recommended_treatment))}</div>
          </div>

          <div class="sc-card">
            <div class="sc-label">Confidence Score</div>
            <div class="sc-confidence-value">{escape(str(conf_pct))}</div>
          </div>
        </div>
        """
        st.markdown(results_html, unsafe_allow_html=True)

        # SHAP explanation section (robust/defensive)
        try:
            sv_tuple = st.session_state.get("shap_values", None)
            if sv_tuple is None:
                st.info("SHAP explanation not available.")
            else:
                shap_values, base_val = sv_tuple

                # Convert patient_data to DataFrame row
                import pandas as pd, numpy as np, matplotlib.pyplot as plt
                try:
                    if isinstance(patient_data, pd.DataFrame):
                        X_row = patient_data.reset_index(drop=True)
                    else:
                        X_row = pd.DataFrame([patient_data])
                except Exception:
                    X_row = pd.DataFrame([patient_data])

                # Normalize shap_values into a 1D row of shap values for this sample
                try:
                    if isinstance(shap_values, list):
                        shap_arr = np.asarray(shap_values[0])
                    else:
                        shap_arr = np.asarray(shap_values)
                except Exception:
                    shap_arr = np.asarray(shap_values)

                if shap_arr.ndim == 2:
                    sv_row = shap_arr[0]
                else:
                    sv_row = shap_arr

                # Feature names
                if isinstance(X_row, pd.DataFrame):
                    feat_names = X_row.columns.tolist()
                else:
                    feat_names = [f"f{i}" for i in range(len(sv_row))]

                # Align lengths defensively
                try:
                    if len(sv_row) != len(feat_names):
                        min_len = min(len(sv_row), len(feat_names))
                        sv_row = np.array(sv_row).flatten()[:min_len]
                        feat_names = feat_names[:min_len]
                except Exception:
                    sv_row = np.array(sv_row).flatten()
                    feat_names = feat_names[: len(sv_row) ]

                # Top contributors (by absolute SHAP)
                abs_vals = np.abs(sv_row)
                idx_sorted = np.argsort(abs_vals)[::-1]
                top_n = min(10, len(idx_sorted))
                top_idx = idx_sorted[:top_n]

                # Signed horizontal bar chart (blue positive, red negative)
                try:
                    fig, ax = plt.subplots(figsize=(9, 4))
                    vals = sv_row[top_idx][::-1]
                    names = [feat_names[i] for i in top_idx][::-1]
                    colors = ['#0b69ff' if v >= 0 else '#e03b3b' for v in vals]
                    y_pos = np.arange(len(vals))
                    ax.barh(y_pos, vals, align='center', color=colors)
                    ax.set_yticks(y_pos)
                    ax.set_yticklabels(names)
                    ax.invert_yaxis()
                    ax.set_xlabel("SHAP Value (Impact on Prediction)")
                    ax.set_title("Top Feature Contributions to Prediction")
                    ax.axvline(0, color='#222', linewidth=0.8)
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close(fig)
                except Exception as e:
                    st.warning(f"Could not render SHAP bar chart: {e}")

                # Build robust details DataFrame
                try:
                    sv_clean = np.array(sv_row).flatten()
                    if len(sv_clean) != len(feat_names):
                        min_len = min(len(sv_clean), len(feat_names))
                        feat_names = feat_names[:min_len]
                        sv_clean = sv_clean[:min_len]

                    details_df = pd.DataFrame({
                        'Feature': feat_names,
                        'SHAP Value': sv_clean,
                        'Absolute Impact': np.abs(sv_clean)
                    }).sort_values('Absolute Impact', ascending=False).reset_index(drop=True)
                except Exception as e:
                    st.warning(f"Could not build detailed SHAP table: {e}")
                    details_df = None

                # ----- Human-readable explanation for clinicians (with numeric SHAP) -----
                try:
                    # choose top k features (we'll show numeric shap)
                    top_k = min(5, len(idx_sorted))
                    top_idx_small = idx_sorted[:top_k]

                    st.markdown("### 🩺 Why the model suggested this treatment")
                    bullets = []
                    for i in top_idx_small:
                        fname = feat_names[i]
                        val = float(sv_row[i])
                        # magnitude banding
                        max_abs = np.max(np.abs(sv_row)) if len(sv_row) > 0 else 1.0
                        if abs(val) > (max_abs * 0.66):
                            strength = "strongly"
                        elif abs(val) > (max_abs * 0.33):
                            strength = "moderately"
                        else:
                            strength = "slightly"
                        direction = "increased" if val > 0 else "decreased"
                        # include numeric SHAP rounded
                        bullets.append(f"- **{fname}** ({val:.3f}) — {strength} {direction} the model's support for this treatment.")
                    st.markdown("\n".join(bullets))

                    # Confidence justification + caveat
                    st.info(f"🔍 Confidence score: **{conf_pct}** — reflects how strongly these features collectively influenced the model.")
                    st.caption("⚠️ This explanation indicates influence (association) on the model's prediction, not medical causation. Always apply clinical judgment.")
                except Exception as e:
                    st.warning(f"Could not build plain-language explanation: {e}")

                # ----- Expanders (open by default) -----
                with st.expander("View Detailed Feature Contributions", expanded=True):
                    if details_df is None or details_df.empty:
                        st.info("No detailed SHAP contributions available.")
                    else:
                        st.markdown("#### Full feature contributions (sorted by absolute impact)")
                        st.dataframe(details_df, use_container_width=True)
                        csv = details_df.to_csv(index=False).encode('utf-8')
                        st.download_button("Download feature contributions (CSV)", data=csv, file_name="feature_contributions.csv", mime="text/csv")

                        # small signed bar chart in expander
                        try:
                            top_plot = details_df.head(10).copy()
                            fig2, ax2 = plt.subplots(figsize=(7, 4))
                            vals2 = top_plot['SHAP Value'].values
                            names2 = top_plot['Feature'].values
                            colors2 = ['#0b69ff' if v >= 0 else '#e03b3b' for v in vals2]
                            ax2.barh(np.arange(len(vals2)), vals2, color=colors2)
                            ax2.set_yticks(np.arange(len(vals2)))
                            ax2.set_yticklabels(names2)
                            ax2.invert_yaxis()
                            ax2.set_title("Signed SHAP values (top features)")
                            ax2.axvline(0, color='#222', linewidth=0.8)
                            plt.tight_layout()
                            st.pyplot(fig2)
                            plt.close(fig2)
                        except Exception:
                            pass

                with st.expander("Show Submitted Patient Data", expanded=True):
                    try:
                        st.markdown("#### Input patient features submitted for this prediction")
                        st.dataframe(X_row, use_container_width=True)
                        csv2 = X_row.to_csv(index=False).encode('utf-8')
                        st.download_button("Download submitted patient data (CSV)", data=csv2, file_name="submitted_patient_data.csv", mime="text/csv")
                    except Exception:
                        st.info("Submitted patient data not available.")

                # ----- Generate Formal Clinical Note (templated + includes patient id/date) -----
                try:
                    if st.button("Generate Clinical Note (Formal)"):
                        # Build patient identifier if present
                        patient_id = None
                        try:
                            # common column names that might contain patient id or name
                            for key in ["PatientID", "patient_id", "ID", "Name", "FullName", "name"]:
                                if key in X_row.columns:
                                    patient_id = str(X_row.iloc[0][key])
                                    break
                        except Exception:
                            patient_id = None

                        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                        # top features for note
                        top_k_note = min(5, len(idx_sorted))
                        top_idx_note = idx_sorted[:top_k_note]
                        feature_sentences = []
                        max_abs = np.max(np.abs(sv_row)) if len(sv_row) > 0 else 1.0
                        for i in top_idx_note:
                            fname = feat_names[i]
                            val = float(sv_row[i])
                            if abs(val) > (max_abs * 0.66):
                                strength = "strongly"
                            elif abs(val) > (max_abs * 0.33):
                                strength = "moderately"
                            else:
                                strength = "slightly"
                            direction = "increased" if val > 0 else "decreased"
                            feature_sentences.append(f"{fname} ({val:.3f}) {strength} {direction} the model's recommendation.")

                        # Suggested next steps (editable)
                        suggested_next_steps = (
                            "Consider multidisciplinary team review; correlate with imaging and histopathology; "
                            "discuss patient comorbidities and preferences before finalising treatment."
                        )

                        clinical_note = []
                        clinical_note.append("SmartCancerCare AI — Clinical Decision Support Note")
                        clinical_note.append(f"Generated on: {now_str}")
                        if patient_id:
                            clinical_note.append(f"Patient identifier: {patient_id}")
                        clinical_note.append(f"Model prediction: {recommended_treatment} (confidence {conf_pct}).")
                        clinical_note.append("Influential features:")
                        for s in feature_sentences:
                            clinical_note.append(f"- {s}")
                        clinical_note.append("Suggested next steps:")
                        clinical_note.append(f"- {suggested_next_steps}")
                        clinical_note.append("Caveat: This tool provides decision support; clinical judgment and local protocols must guide final management.")

                        note_text = "\n".join(clinical_note)

                        st.markdown("#### Formal Clinical Note (copy or download)")
                        st.text_area("Clinical note", value=note_text, height=260)
                        st.download_button("Download clinical note (TXT)", data=note_text.encode('utf-8'), file_name="clinical_note.txt", mime="text/plain")
                except Exception:
                    pass

                # Try showing richer shap visuals if shap package available (non-fatal)
                try:
                    import shap
                    try:
                        expl = shap.Explanation(values=sv_row, base_values=base_val, data=X_row.iloc[0].values, feature_names=feat_names)
                        try:
                            shap.plots.bar(expl, show=False)
                            st.pyplot(plt.gcf())
                            plt.clf()
                        except Exception:
                            try:
                                shap.summary_plot(shap_arr, X_row, show=False)
                                st.pyplot(plt.gcf())
                                plt.clf()
                            except Exception:
                                pass
                    except Exception:
                        try:
                            shap.plots.bar(shap_values, max_display=10, show=False)
                            st.pyplot(plt.gcf())
                            plt.clf()
                        except Exception:
                            pass
                except Exception:
                    # shap not installed or failed — already displayed matplotlib charts & explanatory text
                    pass

        except Exception as e:
            st.error(f"Could not render SHAP explanation: {e}")

if __name__ == "__main__":
    st.set_page_config(page_title="Prediction Studio", layout="wide")
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from utils.helpers import set_page_config, initialize_session_state, display_app_header

    set_page_config()
    initialize_session_state()
    display_app_header()
    render_prediction_studio()
