""" importacion """
from dotenv import load_dotenv
'''permite crear la aplicacion web'''
from flask import Flask 
from flask_cors import CORS
from app.models import db
'''Modelos para que Flask-Migrate los registre'''
from app.models.venta import Venta
from app.models.detalle_venta import DetalleVenta
from app.models.devolucion import Devolucion
"""configuracion"""
'''importa configuraciones disponibles para los diferentes entornos'''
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
'''gestiona migraciones de la db utilizando alembic'''
from flask_migrate import Migrate 
'''permite integrar la gestion del jwt con flask'''
from flask_jwt_extended import JWTManager 
'''carga variables de entorno desde .env para que puedan ser utilizadas en la aplicacion'''
'''override = True, las variables del archivo pueden sobrescribir variables existentes en el entorno'''
load_dotenv(override = True) 

'''acceder a las variables de entorno'''
import os 
'''instancia de flsk migrate'''
migrate = Migrate() 
'''instancia de jwtManager'''
jwt = JWTManager()
'''funcion q crea instancia de flask,la crea, configura y entrega lista para ser utilizada'''
def create_app(): 
    app = Flask(__name__)
    CORS(app)
    ''''obtiene Flask, si no exsiste usamos development'''
    env = os.getenv('FLASK_ENV', 'development') 
    '''usa la configuracion correspondiente al entorno'''
    app.config.from_object(config[env])
    '''flask configura sus rutas a la aplicacion y reconoce solicitudes http que llegan a los endpoints'''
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

    """ #inicializacion swlalchemy """
    db.init_app(app) 
    '''vincula flsk-migrate con flask y sqlalchemy para gestionar migraciones de la db'''
    migrate.init_app(app=app, db=db)
    '''inicializa flask-jwt-extended dentro de la aplicaicon, permite q rutas protegidas con @jwt_required
    puedan usar el mecanismo de autenticacion jwt configurado en la aplicacion'''
    jwt.init_app(app)
    '''devielve aplicacion flsk configurada con rutas, db, migraciones y JWT'''
    return app
    