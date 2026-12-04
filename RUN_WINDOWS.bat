@echo off
cd /d "%~dp0"
set "PY=%~dp0venv\Scripts\python.exe"
if exist "%USERPROFILE%\Downloads\CareerPilotAI_Submission\venv\Scripts\python.exe" set "PY=%USERPROFILE%\Downloads\CareerPilotAI_Submission\venv\Scripts\python.exe"
if not exist "%PY%" (
  py -3.11 -m venv venv
  if errorlevel 1 goto fail
)
"%PY%" -c "import streamlit, ollama, pypdf" >nul 2>&1
if errorlevel 1 (
  "%PY%" -m pip install -r requirements.txt
  if errorlevel 1 goto fail
)
"%PY%" -m streamlit run app.py
pause
exit /b
:fail
echo Setup failed. Check Python 3.11 and internet connection.
pause
exit /b 1
