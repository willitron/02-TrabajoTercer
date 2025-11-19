from database import db
from datetime import datetime

class Venta(db.Model):
    __tablename__ = 'ventas'
    
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    
    def __init__(self, cliente_id, producto_id, cantidad):
        self.cliente_id = cliente_id
        self.producto_id = producto_id
        self.cantidad = cantidad
    
    def calcular_total(self):
        return self.producto.precio * self.cantidad
    
    def __repr__(self):
        return f'<Venta {self.id}>'