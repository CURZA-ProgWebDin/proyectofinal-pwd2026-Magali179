from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.controllers.devoluciones_controller import DevolucionesController


devoluciones_bp = Blueprint(
    'devoluciones',
    __name__,
    url_prefix='/devoluciones'
)


@devoluciones_bp.route('/', methods=['GET'])
@jwt_required()
def get_all():
    return DevolucionesController.get_all()


@devoluciones_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
def show(id):
    return DevolucionesController.show(id)


@devoluciones_bp.route('/', methods=['POST'])
@jwt_required()
def create():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            'message': 'Los datos enviados deben ser un objeto JSON'
        }), 400

    user_id = get_jwt_identity()

    return DevolucionesController.create(data, user_id)






