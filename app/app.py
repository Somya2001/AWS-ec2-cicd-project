from flask import Flask, jsonify
import os
import socket
import psutil
import datetime

app = Flask(__name__)

# Simple in-memory counter
request_count = 0
start_time = datetime.datetime.now()

@app.route('/')
def home():
    global request_count
    request_count += 1
    return jsonify({
        "service": "DevOps Demo API",
        "version": "2.0.0",
        "message": "Hello from AWS EC2!",
        "hostname": socket.gethostname(),
        "environment": os.environ.get("APP_ENV", "development"),
        "total_requests": request_count
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "uptime": str(datetime.datetime.now() - start_time),
        "hostname": socket.gethostname()
    }), 200

@app.route('/metrics')
def metrics():
    return jsonify({
        "cpu_percent": psutil.cpu_percent(),
        "memory_percent": psutil.virtual_memory().percent,
        "memory_available_mb": round(psutil.virtual_memory().available / 1024 / 1024, 2),
        "disk_usage_percent": psutil.disk_usage('/').percent,
        "total_requests": request_count,
        "uptime": str(datetime.datetime.now() - start_time)
    })

@app.route('/info')
def info():
    return jsonify({
        "service": "DevOps Demo API",
        "version": "2.0.0",
        "environment": os.environ.get("APP_ENV", "development"),
        "hostname": socket.gethostname(),
        "python_version": os.popen("python3 --version").read().strip(),
        "container_id": socket.gethostname(),
        "region": os.environ.get("AWS_REGION", "ap-south-1"),
        "deployed_at": os.environ.get("DEPLOY_TIME", "unknown")
    })

@app.route('/error-test')
def error_test():
    # Intentional error endpoint for testing error handling
    try:
        result = 1 / 0
    except ZeroDivisionError as e:
        return jsonify({
            "error": "ZeroDivisionError",
            "message": "This is an intentional error for testing",
            "handled": True
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)