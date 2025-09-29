# create_encoders.py

"""
This script loads the cleaned dataset, identifies categorical columns,
fits a LabelEncoder for each one, and saves the encoders to a file
named 'label_encoder.pkl' in the 'models' directory.

This is a one-time setup script to generate the necessary encoder file
that the main application uses for preprocessing data before prediction.
"""

import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder
from pathlib import Path

def create_and_save_encoders():
    """
    Loads data, creates label encoders for categorical features,
    and saves them to a .pkl file.
    """
    # --- Configuration ---
    # Define the path to the data and the output path for the encoders
    data_path = Path("data/cleaned_data.csv")
    models_dir = Path("models")
    encoders_output_path = models_dir / "label_encoder.pkl"

    # List of columns that need to be label encoded
    # This should match the categorical columns used in the prediction form
    # and expected by the model.
    categorical_cols = [
        'Race',
        'T Stage',
        'N Stage',
        '6th Stage',
        'differentiate',
        'Estrogen Status',
        'Progesterone Status',
        # Add other categorical columns from your dataset if they are used by the model
        'Residence_Location',
        'Family_History_of_Breast_Cancer',
        'Menopausal_Status',
        'Hormone_Receptor_Status',
        'Diagnosis_Status',
        'Metastasis_Status',
        'Cancer_Stage',
        'Treatment',
        'Survival_Status'
    ]

    print("Starting encoder creation process...")

    # --- Load Data ---
    try:
        print(f"Loading data from {data_path}...")
        df = pd.read_csv(data_path)
        print("Data loaded successfully.")
    except FileNotFoundError:
        print(f"Error: Data file not found at {data_path}")
        print("Please ensure 'cleaned_data.csv' is inside the 'data' directory.")
        return

    # --- Create Encoders ---
    encoders = {}
    print("Encoding categorical features...")
    for col in categorical_cols:
        if col in df.columns:
            print(f"- Encoding column: {col}")
            le = LabelEncoder()
            # Fit the encoder on the unique values in the column
            df[col] = df[col].astype(str) # Ensure column is string type
            le.fit(df[col])
            encoders[col] = le
        else:
            print(f"- Warning: Column '{col}' not found in the dataset. Skipping.")

    # --- Save Encoders ---
    if not encoders:
        print("No encoders were created. Please check the `categorical_cols` list.")
        return

    # Ensure the models directory exists
    models_dir.mkdir(exist_ok=True)

    try:
        print(f"Saving encoders to {encoders_output_path}...")
        joblib.dump(encoders, encoders_output_path)
        print("✅ Encoders saved successfully!")
        print("\nYou can now run the main Streamlit application.")
    except Exception as e:
        print(f"An error occurred while saving the encoders: {e}")

if __name__ == "__main__":
    create_and_save_encoders()
