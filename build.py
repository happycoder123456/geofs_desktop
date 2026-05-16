"""
GeoFS Desktop Build Script
===========================
Build the GeoFS desktop application into an executable.
"""

import PyInstaller.__main__
import os
import sys

APP_NAME = "GeoFS_Desktop"
MAIN_SCRIPT = "main.py"

def build():
    print("Building GeoFS Desktop App...")
    print("=" * 50)
    
    PyInstaller.__main__.run([
        MAIN_SCRIPT,
        '--name=%s' % APP_NAME,
        '--onefile',
        '--noconsole',
        '--clean',
        '--add-data=assets;assets',
        '--icon=assets/icon.ico',
        '--distpath=dist',
        '--workpath=build',
    ])
    
    print("=" * 50)
    print(f"Build complete! Check the 'dist' folder for {APP_NAME}.exe")

if __name__ == '__main__':
    build()