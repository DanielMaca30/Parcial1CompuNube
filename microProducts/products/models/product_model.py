from sqlalchemy import Column, Integer, String, Numeric
from ...db.db import db

class Producto(db.Model):
    __tablename__ = 'productos'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(255), nullable=False)
    precio = Column(Numeric(10,2), nullable=False)
    stock = Column(Integer, nullable=False, default=0)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": float(self.precio) if self.precio is not None else None,
            "stock": self.stock,
        }

