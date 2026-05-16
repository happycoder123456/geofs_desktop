"""
GeoFS Desktop Application
==========================
A standalone desktop app for GeoFS flight simulator.
Supports offline mode with cached assets when available.

Requirements:
    pip install pywebview pyinstaller
To build: python build.py
"""

import webview
import sys
import os
import threading
import time

# App configuration
APP_NAME = "GeoFS Desktop"
APP_VERSION = "1.0.0"
GEOFS_URL = "https://www.geo-fs.com/geofs.php?v=3.9"

# Offline HTML fallback
OFFLINE_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>GeoFS Desktop - Offline Mode</title>
    <style>
        body {
            background: linear-gradient(135deg, #1a1a2e, #16213e);
            color: white;
            font-family: 'Segoe UI', sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            margin: 0;
        }
        h1 { font-size: 48px; margin-bottom: 10px; }
        .icon { font-size: 80px; margin: 20px; }
        p { font-size: 18px; color: #aaa; max-width: 600px; text-align: center; }
        .btn {
            background: #0f3460;
            border: 2px solid #e94560;
            color: white;
            padding: 15px 40px;
            font-size: 18px;
            cursor: pointer;
            border-radius: 5px;
            margin-top: 30px;
            transition: all 0.3s;
        }
        .btn:hover { background: #e94560; }
        .status { margin-top: 20px; padding: 10px 20px; background: #0f3460; border-radius: 5px; }
    </style>
</head>
<body>
    <div class="icon">✈️</div>
    <h1>GeoFS Desktop</h1>
    <p>You are currently offline. GeoFS requires an internet connection to load terrain and flight data.</p>
    <div class="status">Status: Offline Mode</div>
    <button class="btn" onclick="location.reload()">Retry Connection</button>
    <p style="margin-top: 50px; font-size: 14px; color: #666;">v1.0.0 - Desktop App Version</p>
</body>
</html>
"""

class GeoFSApp:
    def __init__(self):
        self.window = None
        self.is_online = True
        
    def check_connection(self):
        """Check if we can reach GeoFS"""
        import urllib.request
        try:
            urllib.request.urlopen(GEOFS_URL, timeout=5)
            return True
        except:
            return False
    
    def create_window(self):
        """Create the main application window"""
        
        # Determine URL based on connectivity
        if self.check_connection():
            url = GEOFS_URL
            title = f"{APP_NAME} - Online"
        else:
            url = None  # Will use html
            title = f"{APP_NAME} - Offline"
        
        # Create window with custom settings
        self.window = webview.create_window(
            title=title,
            url=url if url else f"data:text/html,{OFFLINE_HTML}",
            width=1280,
            height=800,
            min_width=800,
            min_height=600,
            resizable=True,
            fullscreen=False,
            text_select=False,
            zoom=True
        )
        
        # Start the application
        webview.start(debug=False)
    
    def run(self):
        """Run the application"""
        print(f"{APP_NAME} v{APP_VERSION}")
        print("=" * 40)
        
        # Try to connect
        print("Checking connection...")
        if self.check_connection():
            print("✓ Online mode - Loading GeoFS")
        else:
            print("✗ Offline mode - Limited functionality")
        
        print("Starting GeoFS Desktop...")
        self.create_window()

def main():
    app = GeoFSApp()
    app.run()

if __name__ == '__main__':
    main()