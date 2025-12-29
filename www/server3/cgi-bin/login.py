#!/usr/bin/env python3
import os
import sys
import secrets
import json
import urllib.parse
from datetime import datetime

def create_session(username):
    # Generate simple session ID
    session_id = secrets.token_hex(16)
    
    # Create session directory if it doesn't exist
    session_dir = os.path.join(os.path.dirname(__file__), "..", "..", "sessions")
    os.makedirs(session_dir, exist_ok=True)
    
    # Create simple session data
    session_data = {
        "username": username,
        "login_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Save session data to file
    session_file = os.path.join(session_dir, session_id)
    with open(session_file, 'w') as f:
        json.dump(session_data, f)
    
    return session_id

def main():
    # Read POST data
    content_length = int(os.environ.get('CONTENT_LENGTH', 0))
    post_data = sys.stdin.read(content_length)
    
    # Parse form data
    form_data = urllib.parse.parse_qs(post_data)
    username = form_data.get('username', [''])[0].strip()
    password = form_data.get('password', [''])[0].strip()
    
    # Simple validation (for demo - any username/password works)
    if username and password:
        # Create session
        session_id = create_session(username)
        
        # Send response with cookie and redirect - using working format
        print(f"Set-Cookie: session_id={session_id}; Path=/\r\nStatus: 302 Found\r\nLocation: /Cookies/cookies.html\r\nContent-Type: text/html\r\n\r\n")
        print(f"<html><body>Login successful! <a href='/Cookies/cookies.html'>Click here if not redirected</a></body></html>")
    else:
        # Send error response - using working format
        print("Status: 400 Bad Request\r\nContent-Type: text/html\r\n\r\n")
        print("""<!DOCTYPE html>
<html>
<head><title>Login Failed</title></head>
<body>
<h1>Login Failed</h1>
<p>Username and password are required.</p>
<a href="/Cookies/cookies.html">Try again</a>
</body>
</html>""")

if __name__ == "__main__":
    main()