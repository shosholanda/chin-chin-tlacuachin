"""Inicialización del proyecto.

Desde aquí creamos la aplicacion de flask, configuramos algunas cosas
de la base de datos como login, debug, controladores, base de datos etc
"""
import os
from flask import Flask
from config import DeveloperConfig
from . import db

def create_app(test_config=None):
    '''Application factory'''
    
    app = Flask(__name__)

    app.config.from_object(DeveloperConfig)
    
    if test_config is not None:
        app.config.from_mapping(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    @app.route('/hello')
    def hello():
        return "Hello world"

    # Registrar la base de datos
    db.init_app(app)
    
    # Cargar vistas como blueprints
    from src.controller import auth
    app.register_blueprint(auth.bp)
    from src.controller import index
    app.register_blueprint(index.bp)
    
    return app


# from src.controller.cafeteria.dashboard import dashboard
# app.register_blueprint(dashboard)
# from src.controller.cafeteria.ventas import ventas
# app.register_blueprint(ventas)
# from src.controller.cafeteria.productos import productos
# app.register_blueprint(productos)
# from src.controller.cafeteria.gastos import gastos
# app.register_blueprint(gastos)
# from src.controller.cafeteria.inventario import inventario
# app.register_blueprint(inventario)
# from src.controller.cafeteria.perfil import perfil
# app.register_blueprint(perfil)
# from src.controller.cafeteria.reportes import reportes
# app.register_blueprint(reportes)

# # Crear las tablas de la aplicacion que siguen los modelos de esta
# # aplicacion flask
# with app.app_context():
#     db.create_all()
