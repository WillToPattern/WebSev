#!/usr/bin/env python3
import os
import sys
import secrets
import json
import urllib.parse
from datetime import datetime

def create_session(username, email):
    # Generate secure session ID
    session_id = secrets.token_hex(32)
    
    # Create session directory if it doesn't exist
    session_dir = os.path.join(os.path.dirname(__file__), "..", "..", "sessions")
    os.makedirs(session_dir, exist_ok=True)
    
    # Create session data
    session_data = {
        "username": username,
        "email": email,
        "login_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ip_address": os.environ.get('REMOTE_ADDR', 'Unknown')
    }
    
    # Save session data to file
    session_file = os.path.join(session_dir, session_id)
    with open(session_file, 'w') as f:
        json.dump(session_data, f)
    
    return session_id

def main():
    try:
        # Read POST data
        content_length = int(os.environ.get('CONTENT_LENGTH', 0))
        if content_length > 0:
            post_data = sys.stdin.read(content_length)
            # Parse form data
            form_data = urllib.parse.parse_qs(post_data)
            username = form_data.get('username', [''])[0].strip()
            email = form_data.get('email', [''])[0].strip()
        else:
            username = ""
            email = ""
        
        # Validate input
        if not username or not email:
            print("Status: 400 Bad Request\r\nContent-Type: application/json\r\n\r\n")
            print(json.dumps({"error": "Username and email are required"}))
            return
        
        # Create session
        session_id = create_session(username, email)
        
        # Send response with cookie - using working format
        print(f"Set-Cookie: session_id={session_id}; Path=/; HttpOnly\r\nContent-Type: application/json\r\n\r\n")
        print(json.dumps({
            "success": True,
            "message": "Signed in successfully",
            "username": username,
            "session_id": session_id
        }))
        
    except Exception as e:
        print("Status: 500 Internal Server Error\r\nContent-Type: application/json\r\n\r\n")
        print(json.dumps({"error": f"Internal server error: {str(e)}"}))

if __name__ == "__main__":
    main()