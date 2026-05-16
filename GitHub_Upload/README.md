# GeoFS Desktop

A standalone desktop application for GeoFS flight simulator.

## Features

- **Desktop Experience** - Native window with custom title bar
- **Online/Offline Mode** - Detects connection and shows offline page when disconnected
- **Standalone** - Runs as a single .exe file

## Requirements

- Windows 10/11
- Internet connection (for full functionality)

## Usage

1. Run `GeoFS_Desktop.exe`
2. Wait for GeoFS to load
3. Enjoy flying!

## Offline Mode

When offline, the app shows a custom offline page. Full GeoFS functionality requires an internet connection as it loads terrain data from GeoFS servers.

## Building from Source

```bash
# Install dependencies
pip install pywebview pyinstaller

# Run directly
python main.py

# Build executable
python build.py
```

## Version

- App Version: 1.0.0
- GeoFS Integration: v3.9

## License

This is a third-party desktop wrapper for GeoFS (geo-fs.com). GeoFS is property of its respective owners.