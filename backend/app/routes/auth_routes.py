'''blueprints para agrupar rutas de autenticacion/request para obtener datos enviados del frontend'''
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
'''clase encargada de procear la autenticacion y registro de usuarios'''
from app.controllers.auth_controller import AuthController 

'''crea el blueprint de autenticacion'''
auth_bp = Blueprint('auth', __name__) 


@auth_bp.route('/register', methods=['POST'])
@jwt_required()
def register():
    claims = get_jwt()

    if claims.get('rol') != 'Admin-Soto':
        return jsonify({
            'message': 'No tenés permisos para registrar usuarios'
        }), 403

    data = request.get_json()
    return AuthController.Register(data)
  

@auth_bp.route('/login', methods=['POST'])
def login():
    '''recibe datos del frontend y los envia al controlador de autenticacion para procesarlos'''
    data = request.get_json()
    return AuthController.login(data)

