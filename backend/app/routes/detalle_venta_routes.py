
from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.controllers.ventas_controller import VentasController


detalle_venta_bp = Blueprint(
    'detalle_venta',
    __name__,
    url_prefix='/ventas'
)


@detalle_venta_bp.route('/<int:id>/detalles', methods=['GET'])
@jwt_required()
def get_detalles(id):
    return VentasController.show_detalles(id)
