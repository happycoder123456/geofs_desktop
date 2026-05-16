@echo off
title GeoFS Desktop
echo Starting GeoFS Desktop...

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found
    echo Please install Python 3.9+ from https://python.org
    pause
    exit /b 1
)

REM Check for pywebview
python -c "import webview" 2>nul
if errorlevel 1 (
    echo Installing pywebview...
    pip install pywebview
)

REM Run GeoFS from the app folder
python "C:\Users\happy\Documents\GeoFS_Desktop_App\main.py"