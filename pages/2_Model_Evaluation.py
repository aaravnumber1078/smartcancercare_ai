# pages/2_Model_Evaluation.py

"""
@description
This page displays the performance metrics of the trained XGBoost model.
It includes a confusion matrix, classification report, and ROC curve to provide
a comprehensive view of the model's accuracy and reliability.

@dependencies
- streamlit
- pandas
- scikit-learn
- plotly
- core.data_loader
- components.ui_components
"""

import streamlit as st
import pandas as pd
import plotly.figure_factory as ff
import plotly.graph_objects as go
from sklearn.metrics import confusion_matrix, classification_report, roc_curve, auc
from sklearn.model_selection import train_test_split

from core.data_loader import load_dataset, load_model_and_encoders
from components.ui_components import styled_header, render_divider
from config.medical_constants import (
    MODEL_FEATURE_ORDER, CANCER_STAGE_OPTIONS,
    SMOKING_STATUS_MAP, ALCOHOL_INTAKE_MAP, LYMPH_NODE_STATUS_MAP,
    HORMONE_RECEPTOR_STATUS_MAP, MENOPAUSAL_STATUS_MAP, 
    BREAST_LUMP_MAP, BREAST_PAIN_MAP
)

def preprocess_dataset_for_model(df):
    """
    Preprocesses the entire dataset to match the model's expected input format.
    """
    processed_df = df.copy()
    
    # Map the raw dataset columns to the features the model expects
    column_mapping = {
        'Age': 'Age',
        'Tumor_Size_mm': 'Tumor_Size_mm',
        'Cancer_Stage': 'Cancer_Stage',
        'Lymph_Node_Status': 'Lymph_Node_Status',
        'Hormone_Receptor_Status': 'Hormone_Receptor_Status',
        'Smoking_Status': 'Smoking_Status',
        'Alcohol_Intake': 'Alcohol_Intake',
        'Menopausal_Status': 'Menopausal_Status',
        'Breast_Lump': 'Breast_Lump',
        'Breast_Pain': 'Breast_Pain',
        'Number_of_Children': 'Number_of_Children',
        'Age_at_Menarche': 'Age_at_Menarche'
    }
    
    # Select and rename columns that exist in the dataset
    model_df = pd.DataFrame()
    for orig_col, model_col in column_mapping.items():
        if orig_col in processed_df.columns:
            model_df[model_col] = processed_df[orig_col]
        else:
            # If column doesn't exist, create it with default values
            model_df[model_col] = 0
    
    # Apply categorical mappings (convert to binary 0/1 format)
    if 'Smoking_Status' in model_df.columns:
        model_df['Smoking_Status'] = model_df['Smoking_Status'].astype(int)
    
    if 'Alcohol_Intake' in model_df.columns:
        model_df['Alcohol_Intake'] = model_df['Alcohol_Intake'].astype(int)
    
    if 'Lymph_Node_Status' in model_df.columns:
        model_df['Lymph_Node_Status'] = model_df['Lymph_Node_Status'].astype(int)
    
    if 'Hormone_Receptor_Status' in model_df.columns:
        model_df['Hormone_Receptor_Status'] = model_df['Hormone_Receptor_Status'].astype(int)
    
    if 'Menopausal_Status' in model_df.columns:
        model_df['Menopausal_Status'] = model_df['Menopausal_Status'].astype(int)
    
    if 'Breast_Lump' in model_df.columns:
        model_df['Breast_Lump'] = model_df['Breast_Lump'].astype(int)
    
    if 'Breast_Pain' in model_df.columns:
        model_df['Breast_Pain'] = model_df['Breast_Pain'].astype(int)
    
    # Handle Cancer Stage one-hot encoding
    if 'Cancer_Stage' in model_df.columns:
        # Create one-hot encoded columns for each stage
        model_df['Cancer_Stage_Stage II'] = (model_df['Cancer_Stage'] == 'Stage II').astype(int)
        model_df['Cancer_Stage_Stage III'] = (model_df['Cancer_Stage'] == 'Stage III').astype(int)
        model_df['Cancer_Stage_Stage IV'] = (model_df['Cancer_Stage'] == 'Stage IV').astype(int)
        model_df['Cancer_Stage_Unknown'] = (model_df['Cancer_Stage'] == 'Unknown').astype(int)
        # Remove original Cancer_Stage column
        model_df = model_df.drop('Cancer_Stage', axis=1)
    
    # Ensure all required columns are present
    for col in MODEL_FEATURE_ORDER:
        if col not in model_df.columns:
            model_df[col] = 0
    
    # Reorder columns to match model expectations
    model_df = model_df[MODEL_FEATURE_ORDER]
    
    # Ensure all data types are numeric
    for col in model_df.columns:
        model_df[col] = pd.to_numeric(model_df[col], errors='coerce').fillna(0)
    
    return model_df

def render_model_evaluation():
    """
    Main function to render the model evaluation page.
    """
    styled_header(
        title="Model Performance Evaluation",
        subtitle="Assessing the accuracy and reliability of the prediction model.",
        icon="📈"
    )

    try:
        df = load_dataset()
        model, _ = load_model_and_encoders()  # We don't need encoders with our preprocessing
    except FileNotFoundError:
        st.error("Required data or model files not found. Please check your setup.")
        return

    # --- Data Preparation ---
    st.write("To evaluate the model, we first split the dataset into training and testing sets.")

    # Preprocess the dataset to match model expectations
    X = preprocess_dataset_for_model(df)
    
    # Use the actual Treatment column as target variable
    if 'Treatment' in df.columns:
        # Create label encoder for treatments to match model training
        from sklearn.preprocessing import LabelEncoder
        le = LabelEncoder()
        y = le.fit_transform(df['Treatment'])
        
        # Store the treatment names for later display
        treatment_names = le.classes_
        st.write(f"**Predicting {len(treatment_names)} treatment types:**")
        for i, treatment in enumerate(treatment_names):
            st.write(f"- **{i}**: {treatment}")
    else:
        st.error("Treatment column not found in dataset")
        return

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    y_pred = model.predict(X_test)

    render_divider()

    # --- Metrics Display ---
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Confusion Matrix")
        cm = confusion_matrix(y_test, y_pred)
        
        # Use treatment names for labeling
        treatment_labels = [f"Treatment {i}" for i in range(len(treatment_names))]
        
        # Ensure the labels match the confusion matrix dimensions
        if len(treatment_labels) != cm.shape[0]:
            # Fallback to generic labels if mismatch
            treatment_labels = [f'Class {i}' for i in range(cm.shape[0])]
        
        fig = ff.create_annotated_heatmap(
            z=cm,
            x=[f'Predicted {label}' for label in treatment_labels],
            y=[f'Actual {label}' for label in treatment_labels],
            colorscale='Blues'
        )
        fig.update_layout(title="Confusion Matrix")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Model Performance Metrics")
        
        # For multi-class classification, show accuracy and other metrics
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
        
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted')
        recall = recall_score(y_test, y_pred, average='weighted')
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        metrics_df = pd.DataFrame({
            'Metric': ['Accuracy', 'Precision (Weighted)', 'Recall (Weighted)', 'F1-Score (Weighted)'],
            'Score': [accuracy, precision, recall, f1]
        })
        
        fig_metrics = go.Figure(data=[
            go.Bar(x=metrics_df['Metric'], y=metrics_df['Score'], 
                   text=[f'{score:.3f}' for score in metrics_df['Score']],
                   textposition='auto')
        ])
        fig_metrics.update_layout(
            title="Model Performance Metrics",
            yaxis_title="Score",
            yaxis=dict(range=[0, 1])
        )
        st.plotly_chart(fig_metrics, use_container_width=True)

    render_divider()

    st.subheader("Classification Report")
    report = classification_report(y_test, y_pred, output_dict=True)
    report_df = pd.DataFrame(report).transpose()
    st.dataframe(report_df)

    with st.expander("Interpretation Guide"):
        st.info("""
            - **Confusion Matrix**: Shows the number of correct and incorrect predictions for each class.
            - **ROC Curve**: Illustrates the diagnostic ability of the model. A curve closer to the top-left corner indicates better performance.
            - **Classification Report**: Provides key metrics like precision, recall, and F1-score for each class.
        """)

if __name__ == "__main__":
    st.set_page_config(page_title="Model Evaluation", layout="wide")
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    render_model_evaluation()
