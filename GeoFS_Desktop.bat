@echo off
cd /d "%~dp0"
title GeoFS Desktop
pythonw.exe -c "import webview; webview.create_window('GeoFS Desktop', 'https://www.geo-fs.com/geofs.php?v=3.9', width=1280, height=800, resizable=True); webview.start()"
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.9+ from python.org
    pause
)