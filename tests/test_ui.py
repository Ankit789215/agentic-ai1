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
        raise AssertionError(f"Flask import failed: {e}")
    
    try:
        import plotly
        print("Plotly imported successfully")
    except ImportError as e:
        raise AssertionError(f"Plotly import failed: {e}")
    
    try:
        import pandas
        print("Pandas imported successfully")
    except ImportError as e:
        raise AssertionError(f"Pandas import failed: {e}")
    
    try:
        import numpy
        print("NumPy imported successfully")
    except ImportError as e:
        raise AssertionError(f"NumPy import failed: {e}")
    
    try:
        import sklearn
        print("Scikit-learn imported successfully")
    except ImportError as e:
        raise AssertionError(f"Scikit-learn import failed: {e}")

    # If we reached this point, imports succeeded
    return None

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
            assert route in routes, f"Route {route} missing from Flask app"

        return None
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
    
    for file_path in required_files:
        assert Path(file_path).exists(), f"Required file missing: {file_path}"

    return None

def test_ml_models():
    """Test if ML models exist"""
    print("\nTesting ML models...")
    
    models_dir = Path("training_data")
    assert models_dir.exists(), "training_data directory not found"
    pkl_files = list(models_dir.glob("*.pkl"))
    assert pkl_files, "No .pkl model files found in training_data"

    return None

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
