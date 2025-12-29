#!/usr/bin/env python3
import os
import sys
import json

def destroy_session():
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
    
    # If session ID found, delete the session file
    if session_id:
        session_dir = os.path.join(os.path.dirname(__file__), "..", "..", "sessions")
        session_file = os.path.join(session_dir, session_id)
        
        # Remove session file if it exists
        if os.path.exists(session_file):
            try:
                os.remove(session_file)
                return True, "Session destroyed successfully"
            except Exception as e:
                return False, f"Error destroying session: {str(e)}"
        else:
            return False, "Session not found"
    else:
        return False, "No active session"

def main():
    try:
        success, message = destroy_session()
        
        # Send response with cookie deletion - using working format
        print("Set-Cookie: session_id=; Path=/; Expires=Thu, 01 Jan 1970 00:00:00 GMT\r\nContent-Type: application/json\r\n\r\n")
        
        if success:
            print(json.dumps({
                "success": True,
                "message": message
            }))
        else:
            print(json.dumps({
                "success": False,
                "message": message
            }))
            
    except Exception as e:
        print("Status: 500 Internal Server Error\r\nContent-Type: application/json\r\n\r\n")
        print(json.dumps({
            "success": False,
            "error": f"Internal server error: {str(e)}"
        }))

if __name__ == "__main__":
    main()