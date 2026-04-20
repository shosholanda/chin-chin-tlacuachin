'''Tabla de ventas.'''
import datetime
from src.db import db


class Venta(db.Model):
    '''Clase que modela una entidad con sus respectivos atributos.

    Entidad: Venta
    La venta refencia a un grupo de transacciones donde además guarda
    con qué usuario y a qué sucursal.
    '''

    __tablename__ = 'venta'
    # Número de venta
    referencia = db.Column('referencia', db.Integer, primary_key=True)
    
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    id_tipo_pago = db.Column(db.Integer, db.ForeignKey('tipo_pago.id'))
    # id_sucursal = db.Column(db.Integer, db.ForeignKey('sucursal.id'))
    cliente = db.Column('cliente', db.String(100))
    notas = db.Column('notas', db.String(200))
    # Total de la transacción sin propinas
    total = db.Column('total', db.Float(2), nullable=False)
    propina = db.Column('propina', db.Float(2), nullable=False)
    # Fecha y hora de la transacción
    fecha = db.Column('fecha', db.DateTime)

    transacciones = db.relationship('Transaccion', back_populates='venta')
    usuario = db.relationship('Usuario', back_populates='ventas')
    tipo_pago = db.relationship('TipoPago', back_populates='ventas')
    # sucursal = db.relationship('Sucursal', back_populates='ventas')

    # Constructor
    def __init__(self,
                 id_usuario,
                 id_tipo_pago,
                 total,
                 cliente="",
                 notas="",
                 propina=0):
        '''Construye un objeto.'''
        self.total = total
        self.id_usuario = id_usuario
        self.id_tipo_pago = id_tipo_pago
        # self.id_sucursal = id_sucursal
        self.cliente = cliente
        self.notas = notas
        self.propina = propina
        self.fecha = datetime.datetime.now()

    # Representación en cadena
    def __repr__(self) -> str:
        '''Representacion en cadena de este objeto.'''
        return f'{self.referencia} : ${self.total} - {self.fecha}'
