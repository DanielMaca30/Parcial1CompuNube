from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "microOrders"}), 200

# Endpoints de prueba (placeholder)
@app.route("/api/orders", methods=["GET"])
def get_orders():
    return jsonify([{"id": 1, "items": [], "total": 0}]), 200
