# run_app.ps1
# Navigate to project folder
cd "C:\Users\samra\OneDrive\Desktop\smartcancercare_ai (2)\smartcancercare_ai"

# Activate venv
& .\venv\Scripts\Activate.ps1

# Print where we are
Write-Host "Current directory: $(Get-Location)"
Write-Host "Attempting to run Streamlit..."

# Run Streamlit with full path and wait
python -m streamlit run .\app.py

# Keep window open after
Write-Host "Streamlit process ended (or failed). Press any key to close."
pause
