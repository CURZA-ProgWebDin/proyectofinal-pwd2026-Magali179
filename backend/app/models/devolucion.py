from app.models import db
from app.models.base_model import BaseModel


class Devolucion(BaseModel):
    __tablename__ = 'devoluciones'

    venta_id = db.Column(db.Integer, db.ForeignKey('ventas.id'), nullable=False )
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False )
    detalle_venta_id = db.Column(db.Integer, db.ForeignKey('detalles_venta.id'), nullable=False )
    cantidad = db.Column(db.Integer, nullable=False)
    motivo = db.Column(db.String(255), nullable=False)

    venta = db.relationship('Venta', back_populates='devoluciones' )
    usuario = db.relationship('User')
    detalle_venta = db.relationship('DetalleVenta')

    def __init__(self, venta_id, user_id, detalle_venta_id, cantidad, motivo ):
        self.venta_id = venta_id
        self.user_id = user_id
        self.detalle_venta_id = detalle_venta_id
        self.cantidad = cantidad
        self.motivo = motivo

    def to_dict(self):
        data = super().to_dict()

        data.update({
            'venta_id': self.venta_id,
            'user_id': self.user_id,
            'detalle_venta_id': self.detalle_venta_id,
            'cantidad': self.cantidad,
            'motivo': self.motivo
        })

        return data