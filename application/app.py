from flask import Flask, jsonify
import os
import socket
from datetime import datetime, timezone

app = Flask(__name__)

APP_NAME = "DevOps CI/CD Demo Application"
APP_VERSION = "1.0.0"

@app.route("/")
def home():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "status": "running",
        "hostname": socket.gethostname(),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": APP_NAME
    }), 200

@app.route("/info")
def info():
    return jsonify({
        "environment": os.getenv("APP_ENV", "development"),
        "version": APP_VERSION
    }), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
