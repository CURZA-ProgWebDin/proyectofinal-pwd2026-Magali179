
from flask import jsonify, Response

from app.controllers import Controller
from app.models import db
from app.models.detalle_venta import DetalleVenta


class DetalleVentaController(Controller):

    @staticmethod
    def get_all() -> tuple[Response, int]:

        detalles_list = db.session.execute(
            db.select(DetalleVenta).order_by(db.desc(DetalleVenta.id))
        ).scalars().all()

        detalles_to_dict = [
            detalle.to_dict() for detalle in detalles_list
        ]

        return jsonify(detalles_to_dict), 200

    @staticmethod
    def show(id: int) -> tuple[Response, int]:

        detalle = db.session.get(DetalleVenta, id)

        if detalle is None:
            return jsonify({
                'message': 'Detalle de venta no encontrado'
            }), 404

        return jsonify(detalle.to_dict()), 200
