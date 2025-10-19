#!/usr/bin/env python3
"""
Test script for APK ML Detection System
Tests upload functionality and analytics
"""

import requests
import os
import time

def test_endpoints():
    """Test all endpoints"""
    base_url = "http://localhost:5000"
    
    print("🧪 TESTING APK ML DETECTION SYSTEM")
    print("=" * 50)
    
    # Wait for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    # Test main page
    try:
        response = requests.get(f"{base_url}/")
        print(f"✅ Main page: {response.status_code}")
    except Exception as e:
        print(f"❌ Main page error: {e}")
    
    # Test visualize endpoint
    try:
        response = requests.get(f"{base_url}/visualize")
        print(f"✅ Visualize endpoint: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Data keys: {list(data.keys())}")
    except Exception as e:
        print(f"❌ Visualize error: {e}")
    
    # Test stats endpoint
    try:
        response = requests.get(f"{base_url}/stats")
        print(f"✅ Stats endpoint: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Stats available: {data is not None}")
    except Exception as e:
        print(f"❌ Stats error: {e}")
    
    # Test models endpoint
    try:
        response = requests.get(f"{base_url}/models")
        print(f"✅ Models endpoint: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Available models: {data.get('available_models', [])}")
    except Exception as e:
        print(f"❌ Models error: {e}")
    
    # Test security endpoint
    try:
        response = requests.get(f"{base_url}/security")
        print(f"✅ Security endpoint: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Security report available: {data.get('success', False)}")
    except Exception as e:
        print(f"❌ Security error: {e}")
    
    # Test upload with a small test file
    test_file = "YouTube.apk"
    if os.path.exists(test_file):
        try:
            with open(test_file, 'rb') as f:
                files = {'file': (test_file, f, 'application/vnd.android.package-archive')}
                response = requests.post(f"{base_url}/upload", files=files)
                print(f"✅ Upload test: {response.status_code}")
                if response.status_code == 200:
                    data = response.json()
                    print(f"   Upload successful: {data.get('success', False)}")
                    print(f"   Prediction: {data.get('analysis', {}).get('prediction', 'N/A')}")
                else:
                    print(f"   Upload error: {response.text}")
        except Exception as e:
            print(f"❌ Upload error: {e}")
    else:
        print("⚠️  Test APK file not found, skipping upload test")
    
    print("\n🎯 TESTING COMPLETE!")
    print("=" * 50)

if __name__ == "__main__":
    test_endpoints()





