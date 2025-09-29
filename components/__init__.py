# smartcancercare_ai/components/__init__.py

"""
The components package contains modules that are responsible for rendering
specific parts of the Streamlit user interface. Each module encapsulates
the logic for a particular UI section, such as a form, a chart, or a
results display.

Modules included:
- ui_components: Generic, reusable UI elements like styled headers or cards.
- prediction_form: The main form for user input.
- dashboard_display: Components for displaying data visualizations.
- shap_viz: Components specifically for rendering SHAP explanation plots.
"""

from . import ui_components
from . import prediction_form
from . import dashboard_display
from . import shap_viz

__all__ = [
    "ui_components",
    "prediction_form",
    "dashboard_display",
    "shap_viz",
]
