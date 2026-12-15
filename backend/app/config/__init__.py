import os #permite acceder a variables de entorno
from dotenv import load_dotenv #varga variables del archivo .env

load_dotenv(override=True)

class Config():
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'SECRET_KEY')
    JWT_ACCESS_TOKEN_EXPIRES = int(os.getenv('JWT_ACCESS_TOKEN_EXPIRES', 3600))
# configuracion de desarrollo
class DevelopmentConfig(Config):
    DEBUG = True
# configuracion de produccion
class ProductionConfig(Config):
    DEBUG = False
    
# diccionario config    
config = {
    "development" : DevelopmentConfig,
    "production" : ProductionConfig
}