@echo off
REM Launch Contract Bot Frontend (Streamlit Web Interface)
REM This runs the unclass dereg Streamlit app which includes contract analysis

echo ========================================
echo Contract Bot - Web Interface
echo ========================================
echo.
echo Starting Streamlit web application...
echo.
echo Once started, open your browser to:
echo http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

cd "%~dp0unclass"
poetry run python run_app.py

pause
