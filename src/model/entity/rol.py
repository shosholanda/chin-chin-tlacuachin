'''Tabla de categoría.'''
from src.db import db


class Rol(db.Model):
    '''Clase que modela una entidad con sus respectivos atributos.

    Entidad: Rol
    Los roles sirven para diferenciar las acciones que tiene un usuario
    en manipular los datos.
    '''

    # Nombre de la tabla
    __tablename__ = 'rol'
    id = db.Column('id', db.Integer, primary_key=True)
    # Nombre del rol.
    nombre = db.Column('nombre', db.String(10), nullable=False, unique=True)
    # Descripción del producto (opcional)
    descripcion = db.Column('descripcion', db.String(50), default="Sin descripcion")
 
    # Todos los usuarios relacionados a este rol
    usuarios = db.relationship('Usuario', back_populates='rol')

    # Constructor
    def __init__(self,
                 nombre):
        '''Crea una nueva fila.'''
        self.nombre = nombre

    # Representación en cadena
    def __repr__(self) -> str:
        '''Representación en cadena de este objeto.'''
        return f'{self.nombre}'
