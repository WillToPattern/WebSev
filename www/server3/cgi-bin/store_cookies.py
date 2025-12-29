#!/usr/bin/env python3
import os
import sys
import secrets
from datetime import datetime

# Generate session ID
session_id = secrets.token_hex(16)

# Send headers with cookie
sys.stdout.write(f"Set-Cookie: session_id={session_id}; Path=/\r\n")
sys.stdout.write("Content-Type: text/html\r\n")
sys.stdout.write("\r\n")

# Create session directory if it doesn't exist
session_dir = os.path.join(os.path.dirname(__file__), "..", "..", "sessions")
os.makedirs(session_dir, exist_ok=True)

# Store session data
session_file = os.path.join(session_dir, session_id)
with open(session_file, 'w') as f:
    f.write(f"test_user_{datetime.now().strftime('%Y%m%d_%H%M%S')}")

# Generate HTML response
sys.stdout.write(f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cookie Created</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
    <style>
        /* CSS Variables */
        :root {{
            --primary-color: #2563eb;
            --secondary-color: #f8fafc;
            --text-primary: #1e293b;
            --text-secondary: #64748b;
            --border-color: #e2e8f0;
            --success-color: #059669;
            --warning-color: #d97706;
            --shadow: 0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1);
            --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
        }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: var(--text-primary);
            line-height: 1.6;
            margin: 0;
            padding: 2rem;
        }}

        .container {{
            max-width: 800px;
            margin: 0 auto;
            text-align: center;
        }}

        .header {{
            margin-bottom: 2rem;
        }}

        .header h1 {{
            font-size: 3rem;
            font-weight: 600;
            color: white;
            margin-bottom: 0.5rem;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }}

        .subtitle {{
            font-size: 1.25rem;
            color: rgba(255, 255, 255, 0.8);
            font-weight: 300;
        }}

        .content-card {{
            background: white;
            border-radius: 16px;
            padding: 2rem;
            box-shadow: var(--shadow-lg);
            margin: 2rem 0;
        }}

        .success-message {{
            background: rgba(5, 150, 105, 0.1);
            border: 1px solid var(--success-color);
            color: var(--success-color);
            padding: 1.5rem;
            border-radius: 12px;
            margin: 1rem 0;
            font-weight: 500;
        }}

        .cookie-details {{
            background: var(--secondary-color);
            padding: 1.5rem;
            border-radius: 12px;
            margin: 1rem 0;
            text-align: left;
        }}

        .detail-item {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.5rem 0;
            border-bottom: 1px solid var(--border-color);
        }}

        .detail-item:last-child {{
            border-bottom: none;
        }}

        .detail-key {{
            font-weight: 600;
            color: var(--text-primary);
        }}

        .detail-value {{
            color: var(--text-secondary);
            font-family: 'Courier New', monospace;
            background: white;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            border: 1px solid var(--border-color);
            word-break: break-all;
        }}

        .back-button {{
            background: var(--warning-color);
            color: white;
            text-decoration: none;
            padding: 0.75rem 2rem;
            border-radius: 8px;
            font-weight: 500;
            transition: all 0.3s ease;
            display: inline-block;
            margin-top: 1rem;
        }}

        .back-button:hover {{
            background: #c2410c;
            transform: translateY(-2px);
            box-shadow: var(--shadow-lg);
            color: white;
        }}

        .cookie-icon {{
            font-size: 3rem;
            margin-bottom: 1rem;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1>Cookie Created</h1>
            <p class="subtitle">Session cookie has been set successfully</p>
        </header>

        <div class="content-card">
            <div class="cookie-icon">🍪</div>
            <h2>Session Cookie Set</h2>
            
            <div class="success-message">
                ✅ Session cookie created and stored successfully
            </div>

            <div class="cookie-details">
                <div class="detail-item">
                    <span class="detail-key">Session ID:</span>
                    <span class="detail-value">{session_id}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-key">Cookie Path:</span>
                    <span class="detail-value">/</span>
                </div>
                <div class="detail-item">
                    <span class="detail-key">Created:</span>
                    <span class="detail-value">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span>
                </div>
            </div>

            <p style="color: var(--text-secondary); font-size: 0.9rem; margin-top: 1rem;">
                This cookie will be sent with future requests to demonstrate session management functionality.
            </p>

            <a href="/Cookies/cookies.html" class="back-button">
                ← Back to Cookie Tests
            </a>
        </div>
    </div>
</body>
</html>""")