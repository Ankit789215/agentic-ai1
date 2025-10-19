#!/usr/bin/env python3
"""
Test script for APK ML Detection Web UI
"""

import os
import sys
import time
import subprocess
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import flask
        print("Flask imported successfully")
    except ImportError as e:
        print(f"Flask import failed: {e}")
        return False
    
    try:
        import plotly
        print("Plotly imported successfully")
    except ImportError as e:
        print(f"Plotly import failed: {e}")
        return False
    
    try:
        import pandas
        print("Pandas imported successfully")
    except ImportError as e:
        print(f"Pandas import failed: {e}")
        return False
    
    try:
        import numpy
        print("NumPy imported successfully")
    except ImportError as e:
        print(f"NumPy import failed: {e}")
        return False
    
    try:
        import sklearn
        print("Scikit-learn imported successfully")
    except ImportError as e:
        print(f"Scikit-learn import failed: {e}")
        return False
    
    return True

def test_app_creation():
    """Test if the Flask app can be created"""
    print("\nTesting Flask app creation...")
    
    try:
        from app import app
        print("Flask app created successfully")
        
        # Test if routes are registered
        routes = [rule.rule for rule in app.url_map.iter_rules()]
        expected_routes = ['/', '/upload', '/history', '/stats', '/train', '/visualize']
        
        for route in expected_routes:
            if route in routes:
                print(f"Route {route} registered")
            else:
                print(f"Route {route} missing")
        
        return True
    except Exception as e:
        print(f"Flask app creation failed: {e}")
        return False

def test_file_structure():
    """Test if all required files exist"""
    print("\nTesting file structure...")
    
    required_files = [
        'app.py',
        'run_ui.py',
        'templates/index.html',
        'static/style.css',
        'static/script.js',
        'requirements.txt'
    ]
    
    all_exist = True
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"{file_path} exists")
        else:
            print(f"{file_path} missing")
            all_exist = False
    
    return all_exist

def test_ml_models():
    """Test if ML models exist"""
    print("\nTesting ML models...")
    
    models_dir = Path("training_data")
    if models_dir.exists():
        pkl_files = list(models_dir.glob("*.pkl"))
        if pkl_files:
            print(f"Found {len(pkl_files)} model files")
            return True
        else:
            print("No .pkl model files found")
            return False
    else:
        print("training_data directory not found")
        return False

def main():
    """Main test function"""
    print("APK ML Detection Web UI Test Suite")
    print("=" * 50)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Imports", test_imports),
        ("Flask App", test_app_creation),
        ("ML Models", test_ml_models)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\nRunning {test_name} test...")
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("Test Results Summary:")
    
    all_passed = True
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"  {test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("All tests passed! Web UI is ready to use.")
        print("\nTo start the web UI, run:")
        print("   python run_ui.py")
        print("\nThen open: http://localhost:5000")
    else:
        print("Some tests failed. Please check the issues above.")
        print("\nCommon fixes:")
        print("   - Install dependencies: pip install -r requirements.txt")
        print("   - Train models: python train_apk_models.py")
        print("   - Check file permissions")

if __name__ == "__main__":
    main()
