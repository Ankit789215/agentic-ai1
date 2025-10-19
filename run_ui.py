#!/usr/bin/env python3
"""
APK ML Detection Web UI Launcher
Simple script to start the web interface
"""

import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import flask
        import plotly
        import pandas
        import numpy
        import sklearn
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Installing missing dependencies...")
        return False

def install_dependencies():
    """Install missing dependencies"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_models():
    """Check if ML models exist"""
    models_dir = Path("training_data")
    if models_dir.exists() and any(models_dir.glob("*.pkl")):
        print("✅ ML models found")
        return True
    else:
        print("⚠️  No ML models found. You may need to train models first.")
        print("   Run: python train_apk_models.py")
        return False

def main():
    """Main launcher function"""
    print("🚀 APK ML Detection Web UI Launcher")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ app.py not found. Please run this script from the project directory.")
        return
    
    # Check dependencies
    if not check_dependencies():
        if not install_dependencies():
            print("❌ Failed to install dependencies. Please install manually:")
            print("   pip install -r requirements.txt")
            return
    
    # Check models
    check_models()
    
    # Create uploads directory
    os.makedirs("uploads", exist_ok=True)
    
    print("\n🌐 Starting web server...")
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("🔍 Upload APK files for real-time analysis")
    print("📈 View visualizations and statistics")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 50)
    
    # Start the Flask app
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main()








