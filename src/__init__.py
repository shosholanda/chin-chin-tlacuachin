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
    from src.controller.cafeteria import dashboard
    app.register_blueprint(dashboard.bp)
    from src.controller.cafeteria import ventas
    app.register_blueprint(ventas.bp)
    from src.controller.cafeteria import productos
    app.register_blueprint(productos.bp)
    from src.controller.cafeteria import gastos
    app.register_blueprint(gastos.bp)
    from src.controller.cafeteria import inventario
    app.register_blueprint(inventario.bp)
    from src.controller.cafeteria import perfil
    app.register_blueprint(perfil.bp)
    from src.controller.cafeteria import reportes
    app.register_blueprint(reportes.bp)
    
    return app



