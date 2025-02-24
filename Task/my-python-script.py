import os
import time
from flask import Flask
from datetime import datetime

app = Flask(__name__)
start_time = datetime.now()

@app.route('/')
def home():
    current_time = datetime.now() - start_time
    return f"Container Uptime: {str(current_time).split('.')[0]}"

@app.route('/health')
def health_check():
    return "Healthy", 200

@app.route('/env')
def show_env():
    return dict(os.environ)

if __name__ == "__main__":
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', 8000))
    print(f"Starting test server at http://{host}:{port}")
    app.run(host=host, port=port)