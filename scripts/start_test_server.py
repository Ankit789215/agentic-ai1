#!/usr/bin/env python3
"""
Start the Flask app for tests on 127.0.0.1:5000
Usage:
    python scripts/start_test_server.py
"""
import os
import sys
import signal
import threading
from app import app

def is_port_in_use(port):
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

if __name__ == '__main__':
    def handle_sigterm(signum, frame):
        print('Shutting down test server...')
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_sigterm)
    signal.signal(signal.SIGTERM, handle_sigterm)

    # Check if server is already running
    if is_port_in_use(5000):
        print('Server already running on http://127.0.0.1:5000')
        sys.exit(0)

    print('Starting test server on http://127.0.0.1:5000')
    app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)
