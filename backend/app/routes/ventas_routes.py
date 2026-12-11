
from flask import Blueprint, request, jsonify
#blueprint organiza las ventas del modulo de ventas, request para obtener datos de la solicitud, 
# jsonify para transformar respuesta python en JSON
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.controllers.ventas_controller import VentasController
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.controllers.ventas_controller import VentasController


ventas_bp = Blueprint('ventas', __name__, url_prefix='/ventas')


@ventas_bp.route('/', methods=['GET'])
@jwt_required()
def get_all():
    return VentasController.get_all()


@ventas_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
def show(id):
    return VentasController.show(id)


@ventas_bp.route('/', methods=['POST'])
@jwt_required()
def create():

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            'message': 'Los datos enviados deben ser un objeto JSON'
        }), 400

    user_id = get_jwt_identity()

    return VentasController.create(data, user_id)
