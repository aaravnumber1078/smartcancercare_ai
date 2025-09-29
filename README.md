# SmartCancerCare AI 🏥


## Quick Start

### Prerequisites
- Python 3.11+
- pip package manager
- Git (for cloning the repository)

### Installation

1. **Create a virtual environment**
   ```bash
   # Using venv
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Or using conda
   conda create -n smartcancer python=3.11
   conda activate smartcancer
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download required data files**
   Place the following files in the project root:
   - `cleaned_data.csv` - The training dataset
   - `xgb_model.pkl` - The trained XGBoost model

5. **Create data encoders**
   ```bash
   python create_encoders.py
   ```
   This script creates the necessary label encoders and preprocessing components used by the application.

## Running the Application

### Development Mode
```bash
streamlit run app.py
```