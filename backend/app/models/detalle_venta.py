
from app.models import db
from app.models.base_model import BaseModel


class DetalleVenta(BaseModel):
    __tablename__ = 'detalles_venta'

    venta_id = db.Column(db.Integer, db.ForeignKey('ventas.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    subtotal = db.Column(db.Numeric(10, 2), nullable=False)
    
    venta = db.relationship('Venta', back_populates='detalles' )

    producto = db.relationship('Producto')

    def __init__(self, venta_id, producto_id, cantidad, precio_unitario, subtotal ):
        self.venta_id = venta_id
        self.producto_id = producto_id
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.subtotal = subtotal

    def to_dict(self):
        data = super().to_dict()

        data.update({
            'venta_id': self.venta_id,
            'producto_id': self.producto_id,
            'producto': self.producto.nombre if self.producto else None,
            'cantidad': self.cantidad,
            'precio_unitario': self.precio_unitario,
            'subtotal': self.subtotal
        })

        return data
