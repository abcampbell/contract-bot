@echo off
REM Launch Contract Bot Frontend (Streamlit Web Interface) - Without Poetry
REM This runs the unclass dereg Streamlit app directly using Python

echo ========================================
echo Contract Bot - Web Interface
echo ========================================
echo.
echo Installing dependencies (first run only)...
echo.

cd "%~dp0unclass"

REM Install dependencies if not already installed
python -m pip install --quiet pandas python-dotenv requests beautifulsoup4 selenium anthropic pypdf2 pdfplumber tiktoken streamlit

echo.
echo Starting Streamlit web application...
echo.
echo Once started, open your browser to:
echo http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python run_app.py

pause
