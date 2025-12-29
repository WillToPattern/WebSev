#!/usr/bin/env python3
import os
import sys
import json
from datetime import datetime

# Function to get session data from cookie
def get_session_data():
    session_id = None
    # Read HTTP_COOKIE environment variable
    cookie_header = os.environ.get('HTTP_COOKIE', '')
    
    if cookie_header:
        cookies = cookie_header.split(';')
        for cookie in cookies:
            if '=' in cookie:
                key, value = cookie.strip().split('=', 1)
                if key == 'session_id':
                    session_id = value
                    break
    
    # If no session cookie found
    if not session_id:
        return {
            "authenticated": False,
            "username": None,
            "session_id": None,
            "login_time": None
        }
    
    # Check if session file exists
    session_dir = os.path.join(os.path.dirname(__file__), "..", "..", "sessions")
    session_file = os.path.join(session_dir, session_id)
    
    if not os.path.exists(session_file):
        return {
            "authenticated": False,
            "username": None,
            "session_id": None,
            "login_time": None
        }
    
    # Read session data
    try:
        with open(session_file, 'r') as f:
            session_data = json.loads(f.read())
        
        return {
            "authenticated": True,
            "username": session_data.get('username', 'Unknown'),
            "session_id": session_id,
            "login_time": session_data.get('login_time', 'Unknown')
        }
    except (json.JSONDecodeError, FileNotFoundError):
        return {
            "authenticated": False,
            "username": None,
            "session_id": None,
            "login_time": None
        }

# Send JSON response
def send_json_response(data):
    print("Content-Type: application/json\r\n\r\n")
    print(json.dumps(data))

# Main execution
if __name__ == "__main__":
    try:
        session_data = get_session_data()
        send_json_response(session_data)
    except Exception as e:
        # Send error response
        error_response = {
            "authenticated": False,
            "username": None,
            "session_id": None,
            "login_time": None,
            "error": str(e)
        }
        send_json_response(error_response)