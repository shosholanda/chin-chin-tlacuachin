from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

import click
from flask import current_app, g

# TODO: No debería ser global la variable ni guardarse aqui
# Es q en db se guarda TODO para la base de datos
db = None

def get_db():
    '''Obtiene la base de datos de esta session'''
    if 'db' not in g:
        g.db = db
    return g.db

def close_db(e=None):
    '''Cierra la base de datos de esta session'''
    db = g.pop('db', None)

    if db is not None:
        db.session.remove()

def read_from_schema(schema_file):
    '''Inicializa la base de datos de acuerdo al schema'''
    db = get_db()

    with current_app.app_context():
        # Crear las tablas por omisión en schema.sql
        with current_app.open_resource(schema_file) as f:
            connection = db.engine.raw_connection()
            cursor = connection.cursor()
            statements = f.read().decode('utf8').split('\n\n')
            for s in statements:
                s = s.strip()
                if len(s) > 1 and not s.startswith('--'):
                    cursor.execute(s)
                    
            connection.commit()
            cursor.close()
        # Mirar a lo que esta creado, y registrarlo
        db.reflect()
        # # Crear las demás tablas
        db.create_all()        


def init_db():
    '''Inicializa la base de datos de acuerdo al schema'''
    db = get_db()

    with current_app.app_context():
        # Mirar a lo que esta creado, y registrarlo
        db.reflect()
        # # Crear las demás tablas
        db.create_all()

@click.command('init-db')
def init_db_command():
    '''Define un comando en terminal (init-db) para poder inicializar
    las bases de datos desde 0'''
    read_from_schema('schema.sql')
    click.echo('Inicializada la base de datos con valores por omisión')


def init_app(app):
    '''Para poder registrar en nuestra aplicación (expandir)'''
    global db
    db = SQLAlchemy(app)
    # Cuando se cierre flask, llamar a esta funcion.
    app.teardown_appcontext(close_db)
    # Agrega el comando a los comandos de flask
    app.cli.add_command(init_db_command)
