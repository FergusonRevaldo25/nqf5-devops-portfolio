from flask import Flask
import os
import socket
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    # Get container hostname
    hostname = socket.gethostname()
    
    # Return HTML (not plain text)
    html = f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Docker Container - DevOps Portfolio</title>
        <style>
            body {{
                font-family: 'Courier New', monospace;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-align: center;
                padding: 50px;
                margin: 0;
            }}
            .container {{
                background: rgba(0,0,0,0.8);
                border-radius: 15px;
                padding: 40px;
                max-width: 700px;
                margin: 0 auto;
                box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            }}
            .docker {{
                font-size: 64px;
                margin-bottom: 20px;
            }}
            h1 {{
                color: #00ff9d;
                margin-bottom: 20px;
            }}
            .info-box {{
                background: #1a1f3a;
                padding: 20px;
                border-radius: 10px;
                margin: 20px 0;
                text-align: left;
                border-left: 4px solid #00ff9d;
            }}
            .success {{
                color: #00ff9d;
                font-weight: bold;
            }}
            .project {{
                background: #2d2d5e;
                padding: 10px;
                margin: 10px 0;
                border-radius: 5px;
            }}
            button {{
                background: #00ff9d;
                color: #1a1f3a;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                cursor: pointer;
                font-weight: bold;
                margin: 5px;
            }}
            button:hover {{
                background: #ff6b6b;
                color: white;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="docker">🐳</div>
            <h1>Project 3: Containerized Python App</h1>
            <p class="success">✓ Multi-stage Docker Build | ✓ Non-root User | ✓ Health Check</p>
            
            <div class="info-box">
                <strong>📦 Container Information:</strong><br>
                • Hostname: {hostname}<br>
                • Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br>
                • Python: {os.sys.version.split()[0]}<br>
                • Flask: Running on port 5000
            </div>
            
            <h2>📋 Portfolio Progress</h2>
            <div class="project">
                ✅ <strong>Project 1:</strong> Log Archiver (Bash + Cron)
            </div>
            <div class="project">
                ✅ <strong>Project 2:</strong> Nginx Static Website
            </div>
            <div class="project">
                🐳 <strong>Project 3:</strong> Docker Containerization (YOU ARE HERE)
            </div>
            
            <div>
                <button onclick="location.href='/health'">Health Check</button>
                <button onclick="location.href='/metrics'">Metrics</button>
                <button onclick="location.href='/docker'">Docker Info</button>
            </div>
            
            <footer style="margin-top: 30px; font-size: 12px;">
                NQF 5 Systems Development | Running in Docker Container
            </footer>
        </div>
    </body>
    </html>
    '''
    return html

@app.route('/health')
def health():
    return {'status': 'healthy', 'container': socket.gethostname(), 'timestamp': datetime.now().isoformat()}

@app.route('/metrics')
def metrics():
    return {
        'app': 'python-flask',
        'version': '1.0',
        'containerized': True,
        'docker': True,
        'python_version': os.sys.version.split()[0]
    }

@app.route('/docker')
def docker_info():
    html = f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Docker Container Details</title>
        <style>
            body {{
                font-family: 'Courier New', monospace;
                background: #0a0e27;
                color: #00ff9d;
                padding: 50px;
            }}
            .info {{
                background: #1a1f3a;
                padding: 20px;
                border-radius: 10px;
                margin: 20px 0;
            }}
        </style>
    </head>
    <body>
        <h1>🐳 Docker Container Details</h1>
        <div class="info">
            <strong>Container ID:</strong> {socket.gethostname()}<br>
            <strong>Platform:</strong> Linux<br>
            <strong>Python Version:</strong> {os.sys.version.split()[0]}<br>
            <strong>Working Directory:</strong> /app<br>
            <strong>User:</strong> appuser (non-root)
        </div>
        <a href="/">← Back to Home</a>
    </body>
    </html>
    '''
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
