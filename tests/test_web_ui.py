#!/usr/bin/env python3
"""
Test the web UI functionality (expects a running server at http://localhost:5000)
"""

import requests
import time


def test_web_ui():
    """Test the web UI endpoints (external server at localhost:5000)"""
    base_url = "http://localhost:5000"

    print("Testing APK ML Detection Web UI...")
    print("=" * 50)

    # Wait a moment for server to start
    time.sleep(2)

    try:
        # Test main page
        print("1. Testing main page...")
        response = requests.get(f"{base_url}/", timeout=5)
        assert response.status_code == 200, f"Main page failed: {response.status_code}"

        # Test models endpoint
        print("2. Testing models endpoint...")
        response = requests.get(f"{base_url}/models", timeout=5)
        assert response.status_code == 200, f"Models endpoint failed: {response.status_code}"
        data = response.json()
        print(f"   Available models: {data.get('available_models', [])}")

        # Test stats endpoint
        print("3. Testing stats endpoint...")
        response = requests.get(f"{base_url}/stats", timeout=5)
        assert response.status_code == 200, f"Stats endpoint failed: {response.status_code}"
        data = response.json()
        print(f"   Stats loaded: {data}")

        # Test history endpoint
        print("4. Testing history endpoint...")
        response = requests.get(f"{base_url}/history", timeout=5)
        assert response.status_code == 200, f"History endpoint failed: {response.status_code}"
        data = response.json()
        print(f"   History loaded: {len(data)} entries")
        print("\n" + "=" * 50)
        print("Web UI is working correctly!")
        print(f"Open your browser and go to: {base_url}")
        print("You can now upload APK files and see the visual analysis!")

        return None

    except requests.exceptions.ConnectionError:
        raise AssertionError("Could not connect to web server. Make sure the server is running: python run_ui.py")
    except Exception as e:
        raise AssertionError(f"Error testing web UI: {e}")


if __name__ == "__main__":
    test_web_ui()
