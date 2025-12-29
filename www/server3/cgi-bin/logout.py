#!/usr/bin/env python3
import os
import sys

def main():
    # Get session ID from cookie
    session_id = None
    cookie_header = os.environ.get('HTTP_COOKIE', '')
    
    if cookie_header:
        cookies = cookie_header.split(';')
        for cookie in cookies:
            if '=' in cookie:
                key, value = cookie.strip().split('=', 1)
                if key == 'session_id':
                    session_id = value
                    break
    
    # Remove session file if it exists
    if session_id:
        session_dir = os.path.join(os.path.dirname(__file__), "..", "..", "sessions")
        session_file = os.path.join(session_dir, session_id)
        if os.path.exists(session_file):
            try:
                os.remove(session_file)
            except:
                pass  # Ignore errors
    
    # Clear cookie and redirect - using working format
    print("Set-Cookie: session_id=; Path=/; Expires=Thu, 01 Jan 1970 00:00:00 GMT\r\nStatus: 302 Found\r\nLocation: /Cookies/cookies.html\r\nContent-Type: text/html\r\n\r\n")
    print("<html><body>Logged out! <a href='/Cookies/cookies.html'>Click here if not redirected</a></body></html>")

if __name__ == "__main__":
    main()