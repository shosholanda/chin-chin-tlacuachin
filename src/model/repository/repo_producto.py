'''Consultas con la tabla de producto.'''
from src.model.entity.producto import Producto
from src.model.entity.tipo_producto import TipoProducto
from src.model.entity.categoria import Categoria
from src.model.entity.receta import Receta

def get_producto(producto, status=True):
    '''nos dice si este producto ya se encuentra en la base de datos,
    pero con otro id'''
    return Producto.query.\
        filter(Producto.nombre == producto.nombre and
               TipoProducto.id == producto.id_tipo_producto and
               Categoria.id == producto.id_categoria and
               Producto.precio == producto.precio and
               Producto.status == producto.status).first()
    
def get_query(string, status=True):
    '''Regresa los productos que contengan la query.'''
    return Producto.query.filter(Producto.nombre.contains(string) and Producto.status == 1)

def get_receta_by_product(id_producto):
    return Receta.query.filter(Receta.id_producto == id_producto)

def get_receta_by_insumo(id_insumo):
    return Receta.query.filter(Receta.id_insumo == id_insumo)

def get_insumo_in_receta(id_producto, id_insumo):
    return Receta.query.filter(Receta.id_insumo == id_insumo and Receta.id_producto == id_producto).first()
