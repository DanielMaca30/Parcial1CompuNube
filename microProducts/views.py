from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "microProducts"}), 200

# Endpoint de prueba (placeholder)
@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify([{"id": 1, "nombre": "Martillo", "precio": 25000, "stock": 10}]), 200

