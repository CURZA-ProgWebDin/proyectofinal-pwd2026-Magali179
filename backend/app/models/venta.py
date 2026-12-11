
from app.models import db
from app.models.base_model import BaseModel


class Venta(BaseModel):
    __tablename__ = 'ventas'

    total = db.Column(db.Numeric(10, 2), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False )

    usuario = db.relationship('User')

    detalles = db.relationship('DetalleVenta', back_populates='venta' )
    
    devoluciones = db.relationship('Devolucion', back_populates='venta')

    def __init__(self, total, user_id):
        self.total = total
        self.user_id = user_id

    def to_dict(self):
        data = super().to_dict()

        data.update({
            'total': self.total,
            'user_id': self.user_id,
            'nombre_usuario': self.usuario.nombre if self.usuario else None,
            'detalles': [detalle.to_dict() for detalle in self.detalles]
        })

        return data
