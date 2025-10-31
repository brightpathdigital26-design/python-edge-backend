import os
import json, time
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("API_KEY", "default_key")

@app.before_request
def check_auth():
    key = request.headers.get("X-API-Key")
    if key != API_KEY:
        return jsonify({"error": "Unauthorized"}), 401

@app.after_request
def log_request(response):
    log_entry = {
        "path": request.path,
        "method": request.method,
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "ip": request.remote_addr
    }
    with open("usage_log.json", "a") as f:
        f.write(json.dumps(log_entry) + "\n")
    return response

@app.route("/process", methods=["POST"])
def process():
    data = request.get_json()
    text = data.get("text", "")
    return jsonify({"reply": f"Echo: {text.upper()}"}), 200

@app.route("/summarize", methods=["POST"])
def summarize():
    text = request.get_json().get("text", "")
    summary = text[:80] + "..." if len(text) > 80 else text
    return jsonify({"summary": summary}), 200

@app.route("/translate", methods=["POST"])
def translate():
    text = request.get_json().get("text", "")
    translated = text.replace("hello", "hola").replace("world", "mundo")
    return jsonify({"translated": translated}), 200

@app.route("/log", methods=["POST"])
def log_action():
    data = request.get_json()
    user = data.get("user", "unknown")
    action = data.get("action", "none")
    print(f"User {user} performed: {action}")
    return jsonify({"status": "logged"}), 200

@app.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "running", "message": "Backend operational"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
