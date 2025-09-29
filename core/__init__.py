# smartcancercare_ai/core/__init__.py

"""
The core package contains the primary business logic of the application.
It is responsible for handling data, running the machine learning model,
and generating insights.

Modules included:
- data_loader: Functions for loading the pre-trained model, encoders, and datasets.
- inference: The main prediction logic that processes inputs and returns a treatment recommendation.
- explainer: Logic for generating SHAP-based explanations for model predictions.
"""

from . import data_loader
from . import inference
from . import explainer

__all__ = [
    "data_loader",
    "inference",
    "explainer",
]
