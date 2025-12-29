#!/usr/bin/python3
import cgi
import cgitb
import os
import sys

# Enable CGI error debugging
cgitb.enable()

try:
    # Get query parameters
    form = cgi.FieldStorage()
    name = form.getfirst("name", "Unknown").strip()
    age = form.getfirst("age", "Not specified").strip()
    # while(True):
    #     print("boucle infinie ")

    # Send HTTP header
    print("Content-Type: text/html\r\n\r\n")

    # Generate HTML response
    print(f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CGI GET Response</title>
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

        .parameter-display {{
            background: var(--secondary-color);
            padding: 1.5rem;
            border-radius: 12px;
            margin: 1rem 0;
            text-align: left;
        }}

        .param-item {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.5rem 0;
            border-bottom: 1px solid var(--border-color);
        }}

        .param-item:last-child {{
            border-bottom: none;
        }}

        .param-key {{
            font-weight: 600;
            color: var(--text-primary);
        }}

        .param-value {{
            color: var(--text-secondary);
            font-family: 'Courier New', monospace;
            background: white;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            border: 1px solid var(--border-color);
        }}

        .back-button {{
            background: var(--primary-color);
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
            background: #1d4ed8;
            transform: translateY(-2px);
            box-shadow: var(--shadow-lg);
            color: white;
        }}

        .cgi-icon {{
            font-size: 3rem;
            margin-bottom: 1rem;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1>CGI GET Response</h1>
            <p class="subtitle">Query parameters processed successfully</p>
        </header>

        <div class="content-card">
            <div class="cgi-icon">⚙️</div>
            <h2>Parameters Received</h2>
            
            <div class="success-message">
                ✅ CGI script executed successfully with GET parameters
            </div>

            <div class="parameter-display">
                <div class="param-item">
                    <span class="param-key">Name:</span>
                    <span class="param-value">{name}</span>
                </div>
                <div class="param-item">
                    <span class="param-key">Age:</span>
                    <span class="param-value">{age}</span>
                </div>
            </div>

            <p style="color: var(--text-secondary); font-size: 0.9rem; margin-top: 1rem;">
                This response was generated by a Python CGI script processing your GET request with query parameters.
            </p>

            <a href="/Get/get_index.html" class="back-button">
                ← Back to GET Tests
            </a>
        </div>
    </div>
</body>
</html>
""")

except Exception as e:
    print("Content-Type: text/plain\r\n\r\n")
    print("CGI Error:", file=sys.stderr)
    print(e)
