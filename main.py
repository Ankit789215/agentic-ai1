#!/usr/bin/env python3
"""
APK ML Detection System - Main Entry Point
"""

import sys
import os
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

# The Flask app is defined in the top-level `app.py` in this repository.
# Importing from `app` makes the main entrypoint work regardless of package layout.
from app import app

if __name__ == "__main__":
    print("🚀 Starting APK ML Detection System...")
    print("📊 Dashboard: http://localhost:5000")
    print("🔍 Upload APK files for analysis")
    print("Press Ctrl+C to stop the server")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )



