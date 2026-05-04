'''Controlador para la página de productos.

Los productos se registran completamente con
CATEGORIA | PRODUCTO | TIPO_PRODUCTO | PRECIO
'''
import math
from flask import (
    render_template, Blueprint, flash, redirect, render_template_string, request, url_for, get_flashed_messages
)
from markupsafe import Markup

# from werkzeug.exceptions import abort

from src.model.entity.producto import Producto
from src.model.entity.categoria import Categoria
from src.model.entity.tipo_producto import TipoProducto
from src.model.entity.articulo import Articulo
from src.model.entity.receta import Receta
from src.model.utils import json_response
from src.model.repository.repo import *
from src.model.repository.repo_producto import *
from src.model.repository.repo_articulo import get_insumo_by_nombre

from src.controller.auth import requiere_inicio_sesion, admin

bp = Blueprint('productos', __name__, url_prefix='/productos')


@bp.route('/')
@admin
def main():
    '''Página principal de productos.'''
    categorias = get_all(Categoria, status=True, order_by='nombre')
    tipos = get_all(TipoProducto, status=True, order_by='nombre')
    productos = get_all(Producto, order_by='nombre')

    return render_template('cafeteria/productos/productos.html',
                           categorias=categorias,
                           tipo_productos=tipos,
                           productos=productos)


@bp.route('<id_producto>/', methods=['GET', 'POST'])
# @admin_o_trabajador
@requiere_inicio_sesion
def producto(id_producto):
    '''Página para visualizar solo un producto.'''
    producto = get_by_id(Producto, id_producto)
    categorias = get_all(Categoria, order_by='nombre')
    tipo_productos = get_all(TipoProducto, order_by='nombre')
    if not producto: 
        return redirect(url_for('productos.main'))
    return render_template('cafeteria/productos/producto.html',
                           producto=producto,
                           categorias=categorias,
                           tipo_productos=tipo_productos)


@bp.route('get-insumo/<insumo>', methods=['GET'])
@requiere_inicio_sesion
def get_insumo(insumo):
    '''Obtiene el insumo de la base de datos.'''
    # Solo que la columna sea insumo
    pseudo_insumo = get_insumo_by_nombre(insumo)
    return {x.id: x.nombre for x in pseudo_insumo}


@bp.route('create-producto/', methods=['POST'])
@admin
def create_producto():
    '''Registra un producto con todos los datos en la base de datos.'''

    body = request.form
    nombre = body['nombre'].title()
    categoria = body['id_categoria']
    tipo_producto = body['id_tipo_producto']
    precio = body['precio']

    fields = [nombre, categoria, tipo_producto, precio]
    
    if None in fields or len(fields) != 4:
        flash("Rellena todos los campos", category="danger")
        return redirect(url_for('productos.main'))

    try:
        id_categoria = int(categoria)
        id_tipo_producto = int(tipo_producto)
        precio = float(precio)
    except ValueError:
        flash("Solo ingresa dígitos en precio tonoto.", category="danger")
        return redirect(url_for('productos.main'))

    producto = Producto(nombre, id_categoria, id_tipo_producto, precio)
    prod_in_db = get_producto(producto)
    if prod_in_db:
        flash(f"Ya existe un producto exactamente igual: ID: {prod_in_db.id}", category="danger")
        return redirect(url_for('productos.main'))
    
    agrega(producto)
    flash("Producto creado correctamente", category="success")
    return redirect(url_for('productos.main'))


@bp.route('update-producto/', methods=['POST'])
@admin
def update_producto():
    '''Actualiza el producto, a lo más el precio o status.'''
    body = request.form
    print(body)
    id_producto = body.get('id_producto')
    nombre = body.get('nombre')
    precio = body.get('precio')
    id_categoria = body.get('id_categoria')
    id_tipo_producto = body.get('id_tipo_producto')

    try:
        id_producto = int(id_producto)
        id_categoria = int(id_categoria)
        id_tipo_producto = int(id_tipo_producto)
        precio = float(precio)
    except NumberFormatException:
        flash("Los valores deben ser numéricos excepto por nombre")
        return redirect(url_for('productos.producto', id_producto = id_producto))
    
    old_prod = get_by_id(Producto, id_producto)
    
    if round(old_prod.precio, 2) == round(precio, 2):
        # Actualiza los demás campos
        old_prod.nombre = nombre
        old_prod.id_categoria = id_categoria
        old_prod.id_tipo_producto = id_tipo_producto
        agrega(old_prod)
        flash(f"Datos de {nombre} actualizados correctamente!", category="success")

    else:

        copia_producto = Producto(nombre,
                                  id_categoria,
                                  id_tipo_producto,
                                  precio)
        
        agrega(copia_producto)
        # 1 receta por producto
        for a in old_prod.receta:
            # o crear una nueva
            # agrega(Receta(copia_producto.id, a.id_insumo, a.cantidad))
            a.id_producto = copia_producto.id
            agrega(a)
        old_prod.status = False
        agrega(old_prod)
        flash("Precio de producto cambiado correctamente", category="success")
    return redirect(url_for('productos.producto', id_producto = id_producto))


@bp.route('delete-producto/<id_producto>')
@admin
def delete_producto(id_producto):
    '''Elimina el producto para siempre.

    No se puede eliminar si ya hay compras asociadas a este producto.
    '''
    producto = get_by_id(Producto, id_producto)
    if producto and producto.transacciones == []:
        # elimina(producto)
        flash("El producto se eliminó exitosamente", category="success")
    else:
        flash('''No se puede borrar el producto porque YA EXISTE UNA venta hecha con este producto.
              Puedes "ocultarlo" desactivando el status.''', category="danger")
    return redirect(url_for('productos.main'))


@bp.route('change-status/<id_producto>', methods=["POST"])
@admin
def change_status(id_producto):
    '''Desactiva el producto.'''
    body = request.form
    try:
        id_producto = int(body.get('id_producto'))
        change_value = True if body.get('status') == '1' else False
    except:
        return json_response(success='False',
                             message='Los valores deben ser numéricos',
                             status=400)
    producto = get_by_id(Producto, id_producto)
    producto.status = change_value
    agrega(producto)
    return json_response(message="Se cambió el status del producto",
                         data = {'status': producto.status})


@bp.route('create-tipo-producto/', methods=['POST'])
@admin
def create_tipo_producto():
    '''Crea un nuevo tipo de producto si no existe.'''
    nombre_tipo_producto = request.form.get('nombre').upper()

    if not get_by_name(TipoProducto, nombre_tipo_producto):
        nuevo_tipo = TipoProducto(nombre_tipo_producto)
        agrega(nuevo_tipo)
        flash(f"Tipo {nuevo_tipo} creado correctamente", category="success")
    else:
        flash("Ya existe un tipo llamado {nombre_tipo_producto}", category="danger")
    return redirect(url_for('productos.main'))


@bp.route('create-categoria/', methods=['POST'])
@admin
def create_categoria():
    '''Crea una nueva categoria si no existe.'''
    nombre_categoria = request.form.get('nombre').title()
    if not get_by_name(Categoria, nombre_categoria):
        nueva_categoria = Categoria(nombre_categoria)
        agrega(nueva_categoria)
        flash(f"Categoria {nueva_categoria} creada", category="success")
    else:
        flash("Ya existe una categoria con este nombre", category="danger")
    return redirect(url_for('productos.main'))


@bp.route('delete-insumo/', methods=['GET', 'POST'])
@requiere_inicio_sesion
def delete_insumo():
    if request.method == 'POST':
        body = request.json
        producto = get_by_id(Producto, body['id_producto'])
        
        if not producto:
            flash("No se encontró el producto para eliminar el insumo")
            return redirect(url_for('productos.main' ))
        insumo = get_by_id(Articulo, body['id_insumo'])
        if not insumo:
            flash("No se encontró el insumo para eliminar")
            return redirect(url_for('productos.main' ))
        
        receta = get_insumo_in_receta(producto.id, insumo.id)
        if not receta: 
            flash("No se puede eliminar este insumo de este producto porque no están asociados")
            return redirect(url_for('productos.main' ))
        
        elimina(receta)
        
    flash("Insumo eliminado con éxito")
    return redirect(url_for('productos.producto', id_producto=producto.gtin))

@bp.route('add-insumo/<id_producto>', methods=['GET', 'POST'])
@requiere_inicio_sesion
def add_insumo(id_producto):
    producto = get_producto_by_gtin(id_producto)
    if not producto:
        flash("No se encontró el producto para agregar el insumo")
        return redirect(url_for('productos.main' ))
    if request.method == 'POST':
        id_articulo = request.form.get('id_articulo', type=int)
        cant = request.form.get('quantity', type=float)
        insumo = get_by_id(Articulo, id_articulo)
        if not insumo:
            flash("No se encontró el insumo " + str(id_articulo))
            return redirect(url_for('productos.producto', id_producto=id_producto))
        receta = Receta(producto.id, id_articulo, cant)
        agrega(receta)
    flash("Insumo agregado con éxito")
    return redirect(url_for('productos.producto', id_producto=id_producto))
