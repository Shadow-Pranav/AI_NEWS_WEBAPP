@echo off
REM AI News Web App - Windows Run Script

echo Starting AI News Web App...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/update requirements
echo Installing requirements...
pip install -r requirements.txt

REM Run the app
echo.
echo Starting Streamlit app...
streamlit run app.py

pause
