""" importacion """
from dotenv import load_dotenv
from flask import Flask
from flask_cors import CORS
from app.models import db
# Modelos para que Flask-Migrate los registre
from app.models.venta import Venta
from app.models.detalle_venta import DetalleVenta
from app.models.devolucion import Devolucion
"""configuracion"""
from app.config import config
"""rutas"""
from app.routes.detalle_venta_routes import detalle_venta_bp
from app.routes.ventas_routes import ventas_bp
from app.routes.devoluciones_routes import devoluciones_bp
from app.routes.categoria_routes import categoria_bp
from app.routes.movimientos_routes import movimiento_bp
from app.routes.producto_routes import producto_bp
from app.routes.proveedor_routes import proveedor_bp
from app.routes.user_routes import user_bp
from app.routes.rol_routes import rol_bp
from app.routes.auth_routes import auth_bp
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
'''carga variables de entorno desde .env para que puedan ser utilizadas en la aplicacion'''
load_dotenv(override = True)
import os
migrate = Migrate()
jwt = JWTManager()
'''creamos aplicacion Flask, configuramos CORS, registramos blueprints de rutas, 
inicializamos db, migraciones y JWT'''
def create_app():
    app = Flask(__name__)
    CORS(app)
    ''''obtene Flask, si no exsiste usamos development'''
    env = os.getenv('FLASK_ENV', 'development')
    '''usa la configuracion correspondiente al entorno'''
    app.config.from_object(config[env])
    app.register_blueprint(ventas_bp)
    app.register_blueprint(detalle_venta_bp)
    app.register_blueprint(devoluciones_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(rol_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(categoria_bp)
    app.register_blueprint(proveedor_bp)
    app.register_blueprint(producto_bp)
    app.register_blueprint(movimiento_bp)

   
    db.init_app(app)
    migrate.init_app(app=app, db=db)
    jwt.init_app(app)
    return app
    