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
    if not producto: 
        return redirect(url_for('productos.main'))
    return render_template('cafeteria/productos/producto.html',
                           producto=producto)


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
    body = request.json
    # id_producto = body['id_producto']
    # nombre = body['nombre']
    gtin = body['gtin']
    precio = body['precio']

    used_gtin = get_producto_by_gtin(gtin)
    
    if round(used_gtin.precio, 2) != round(precio, 2):
        nuevo_gtin = used_gtin.gtin[:-len(str(math.trunc(precio)))] + str(math.trunc(precio))
        if used_gtin.transacciones == []:
            used_gtin.gtin = nuevo_gtin
            used_gtin.precio = precio
            flash("Producto actualizado a " + nuevo_gtin+ " sin duplicar")
            agrega(used_gtin)
        else:
            nuevo_producto = Producto(nuevo_gtin, 
                                      used_gtin.nombre,
                                      used_gtin.id_categoria,
                                      used_gtin.id_tipo_producto,
                                      precio)
            agrega(nuevo_producto)
            # Duplicar receta
            for a in used_gtin.receta:
                agrega(Receta(nuevo_producto.id, a.id_insumo, a.cantidad))
            used_gtin.status = False
            agrega(used_gtin)
            flash("Precio de producto cambiado a " + nuevo_gtin)
    else:
        flash("Ningun cambio realizado", category='info')
        return redirect(url_for('productos.producto', gtin=gtin))
    return redirect(url_for('productos.main'))


@bp.route('delete-producto/<gtin>')
@requiere_inicio_sesion
def delete_producto(gtin):
    '''Elimina el producto para siempre.

    No se puede eliminar si ya hay compras asociadas a este producto.
    '''
    producto = get_producto_by_gtin(gtin)
    if producto and producto.transacciones == []:
        elimina(producto)
        flash("El producto se eliminó exitosamente", category="success")
    else:
        flash('''No se puede borrar el producto porque YA EXISTE UNA venta hecha con este producto.
              Puedes "ocultarlo" desactivando el status.''', category="danger")
    return redirect(url_for('productos.main'))


@bp.route('change-status/<gtin>')
@requiere_inicio_sesion
def change_status(gtin):
    '''Elimina al producto. Soft Delete.'''
    producto = get_producto_by_gtin(gtin)
    producto.status = not producto.status
    agrega(producto)
    flash("Producto cambiado con éxito")
    return redirect(url_for('productos.main'))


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
    return redirect(url_for('productos.producto', gtin=producto.gtin))

@bp.route('add-insumo/<gtin>', methods=['GET', 'POST'])
@requiere_inicio_sesion
def add_insumo(gtin):
    producto = get_producto_by_gtin(gtin)
    if not producto:
        flash("No se encontró el producto para agregar el insumo")
        return redirect(url_for('productos.main' ))
    if request.method == 'POST':
        id_articulo = request.form.get('id_articulo', type=int)
        cant = request.form.get('quantity', type=float)
        insumo = get_by_id(Articulo, id_articulo)
        if not insumo:
            flash("No se encontró el insumo " + str(id_articulo))
            return redirect(url_for('productos.producto', gtin=gtin))
        receta = Receta(producto.id, id_articulo, cant)
        agrega(receta)
    flash("Insumo agregado con éxito")
    return redirect(url_for('productos.producto', gtin=gtin))


@bp.route('administracion/')
@requiere_inicio_sesion
def administracion():
    page = request.args.get('page', default=1, type=int)
    paginacion= 100
    start = (page-1) * paginacion
    end = start + paginacion
    total = count_rows(Producto)//paginacion 
    columnas = ['GTIN', 'Nombre producto', 'Precio', 'Categoria', 'Tipo de producto', 'Status']

    productos = get_all(Producto, limit=paginacion, offset=start, column='gtin')
    filas = [ {'data': [
                   x.gtin,
                   Markup(f'<a href="{ url_for('productos.producto', gtin=x.gtin) }"> {x.nombre} </a>'),
                   render_template_string('{% from "macro.html" import format_number %}' +
                                          '{{ format_number(' + str(x.precio) + ') }}'),
                   x.categoria.nombre,
                   x.tipo_producto.nombre,
                   '✅' if x.status else '-'
               ]}  for x in productos]

    return render_template('cafeteria/table.html',
                           columnas=columnas,
                           filas=filas,
                           page=page, total=total, 
                           siguiente= url_for('productos.administracion', page=page+1),
                           anterior = url_for('productos.administracion', page=page-1))
