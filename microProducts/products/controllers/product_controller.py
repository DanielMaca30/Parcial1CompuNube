from flask import Blueprint, request, jsonify
from ...db.db import db
from ..models.product_model import Producto

product_controller = Blueprint("product_controller", __name__)

@product_controller.route('/api/products', methods=['GET'])
def get_products():
    productos = Producto.query.order_by(Producto.id.asc()).all()
    return jsonify([p.to_dict() for p in productos]), 200

@product_controller.route('/api/products/<int:pid>', methods=['GET'])
def get_product(pid):
    p = Producto.query.get(pid)
    if not p:
        return jsonify({"message": "Producto no encontrado"}), 404
    return jsonify(p.to_dict()), 200

@product_controller.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json(silent=True) or {}
    nombre = data.get('nombre')
    precio = data.get('precio')
    stock = data.get('stock', 0)

    if not nombre or precio is None:
        return jsonify({"message": "nombre y precio son obligatorios"}), 400

    p = Producto(nombre=nombre, precio=precio, stock=stock)
    db.session.add(p)
    db.session.commit()
    return jsonify(p.to_dict()), 201

@product_controller.route('/api/products/<int:pid>', methods=['PUT'])
def update_product(pid):
    p = Producto.query.get(pid)
    if not p:
        return jsonify({'message': 'Producto no encontrado'}), 404

    data = request.get_json(silent=True) or {}

    if 'decrement' in data:
        dec = int(data['decrement'])
        if p.stock < dec:
            return jsonify({'message': 'Stock insuficiente'}), 409
        p.stock -= dec

    if 'increment' in data:
        inc = int(data['increment'])
        p.stock += inc

    if 'nombre' in data:
        p.nombre = data['nombre']
    if 'precio' in data:
        p.precio = data['precio']

    db.session.commit()
    return jsonify(p.to_dict()), 200
