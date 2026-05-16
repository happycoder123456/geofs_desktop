import sys
import os

APP_NAME = "GeoFS Desktop"
APP_VERSION = "1.0.0"
GEOFS_URL = "https://www.geo-fs.com/geofs.php?v=3.9"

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
        }
        .status { margin-top: 20px; padding: 10px 20px; background: #0f3460; border-radius: 5px; }
    </style>
</head>
<body>
    <h1>GeoFS Desktop</h1>
    <p>You are currently offline. GeoFS requires an internet connection.</p>
    <div class="status">Status: Offline Mode</div>
    <button class="btn" onclick="location.reload()">Retry Connection</button>
    <p style="margin-top: 50px; font-size: 14px; color: #666;">v1.0.0 - Desktop App</p>
</body>
</html>
"""

def check_connection():
    try:
        import urllib.request
        urllib.request.urlopen(GEOFS_URL, timeout=5)
        return True
    except:
        return False

def run():
    print(APP_NAME + " v" + APP_VERSION)
    print("=" * 40)
    print("Checking connection...")
    
    online = check_connection()
    if online:
        print("[OK] Online mode - Loading GeoFS")
        url = GEOFS_URL
    else:
        print("[X] Offline mode - Limited functionality")
        url = None
    
    print("Starting GeoFS Desktop...")
    
    try:
        import webview
        if online:
            webview.create_window(APP_NAME, GEOFS_URL, width=1280, height=800, resizable=True)
        else:
            webview.create_window(APP_NAME, "data:text/html," + OFFLINE_HTML, width=1280, height=800, resizable=True)
        webview.start()
    except Exception as e:
        print("Error: " + str(e))
        input("Press Enter to exit...")

if __name__ == '__main__':
    run()