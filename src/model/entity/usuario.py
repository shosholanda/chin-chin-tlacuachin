'''Tabla de usuarios.'''
from src.db import db

class Usuario(db.Model):
    '''Clase que mapea un usuario a un registro en la bdd.

    Entidad: Usuario Un usuario es capaz de realizar ventas, registrar
    compras y ver estadísticas. Existen diferentes roles de trabajador.

    '''

    __tablename__ = 'usuario'
    # ID del usuario
    id = db.Column('id', db.Integer, primary_key=True)
    # Email del usuario (segunda PK)
    correo = db.Column('correo', db.String(100), nullable=False, unique=True)
    # Rol del usuario: TODO: no hard_codear
    id_rol = db.Column(db.Integer, db.ForeignKey('rol.id'), default=3, nullable=False)
    # Información personal del usuario
    nombre = db.Column('nombre', db.String(20), nullable=False)
    apellido_paterno = db.Column('apellido_paterno', db.String(20), nullable=False)
    apellido_materno = db.Column('apellido_materno', db.String(20), nullable=False)
    # werkzeug.security genera un hash de este tamaño
    contraseña = db.Column('contraseña', db.String(162), nullable=False)
    fecha_nacimiento = db.Column('fecha_nacimiento', db.Date, nullable=False)
    url_img = db.Column('url_img', db.String(100), default=None)

    # Soft Delete: Todo esta relacionado a un usuario
    status = db.Column('status', db.Boolean, default=1, nullable=False)
    # Todas las ventas relacionadas a este usuario.
    ventas = db.relationship('Venta', back_populates='usuario')
    rol = db.relationship('Rol', back_populates='usuarios')

    def __init__(self,
                 correo,
                 contraseña,
                 nombre,
                 apellido_paterno,
                 apellido_materno,
                 fecha_nacimiento):
        '''Create a new row.'''
        self.correo = correo
        self.contraseña = contraseña
        self.nombre = nombre
        self.apellido_paterno = apellido_paterno
        self.apellido_materno = apellido_materno
        self.fecha_nacimiento = fecha_nacimiento

    def __repr__(self):
        '''Representación en cadena de este objeto.'''
        return f'{self.correo}\t{self.nombre}\t{self.fecha_nacimiento}\t{self.rol.nombre}'
    
    def full_name(self):
        '''Nombre completo.'''
        return f'{self.nombre} {self.apellido_paterno} {self.apellido_materno}'

    # TODO: desactivar harcode ???
    def is_admin(self):
        return self.rol.nombre == 'ADMIN'

    def is_worker(self):
        return self.rol.nombre == 'WORKER'

    def is_client(self):
        return self.rol.nombre == 'CLIENT'
