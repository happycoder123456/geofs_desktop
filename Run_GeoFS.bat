@echo off
title GeoFS Desktop
echo Starting GeoFS Desktop...

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found
    echo Please install Python 3.9+ from https://python.org
    echo Then run: pip install pywebview
    pause
    exit /b 1
)

REM Check for pywebview
python -c "import webview" 2>nul
if errorlevel 1 (
    echo Installing pywebview...
    pip install pywebview
)

REM Run GeoFS
python "%~dp0main.py"