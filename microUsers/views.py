from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "microUsers"}), 200

# Endpoints de prueba (placeholder)
@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify([{"id": 1, "username": "demo"}]), 200
