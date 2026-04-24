'''Controlador para la página de perfil.

'''
import math
from flask import (
    render_template, Blueprint, flash, redirect, request, url_for, session
)

from src.model.repository.repo import *
from src.model.entity.usuario import Usuario

from src.controller.auth import requiere_inicio_sesion, admin
# Bibliotecas de seguridad
from werkzeug.security import generate_password_hash, check_password_hash

bp = Blueprint('perfil', __name__, url_prefix='/perfil')


@bp.route('/')
@requiere_inicio_sesion
def main():
    '''Página principal de productos.'''
    id_usuario = session['usuario']
    usuario = get_by_id(Usuario, id_usuario)
    return render_template('cafeteria/perfil/perfil.html', usuario=usuario)

@bp.route('change-profile-photo')
@requiere_inicio_sesion
def change_photo():
    pass

@bp.route('update', methods=['GET', 'POST'])
@requiere_inicio_sesion
def update():
    if request.method == 'POST':
        correo = request.form.get('correo')
        nombre = request.form.get('nombre')
        apellido_paterno = request.form.get('apellido_paterno')
        apellido_materno = request.form.get('apellido_materno')
        fecha_nacimiento = request.form.get('fecha_nacimiento')

        fields = [nombre, apellido_materno, apellido_paterno, fecha_nacimiento, correo]
        if None in fields:
            flash("Llena todos los campos por favor no seas tonoto", category='warning')
            return redirect(url_for('perfil.main'))
        
        id_usuario = session['usuario']
        usuario = get_by_id(Usuario, id_usuario)

        usuario.correo = correo
        usuario.nombre = nombre.title()
        usuario.apellido_paterno = apellido_paterno.title()
        usuario.apellido_materno = apellido_materno.title()
        usuario.fecha_nacimiento = fecha_nacimiento
        agrega(usuario)
        
        flash("Se actualizó el usuario correctamente", category='success')
    return redirect(url_for('perfil.main'))

@bp.route('delete/<int:id_usuario>', methods=['POST'])
@admin
def deactivate(id_usuario):
    '''Soft delete porque todo está relacionado al usuario. Solo el
    admin puede desactivar.

    '''
    usuario = get_by_id(Usuario, id_usuario)
    soft_delete(usuario)
    

@bp.route('change-pwd/', methods=['POST'])
@requiere_inicio_sesion
def change_pass():
    usuario = get_by_id(Usuario, session['usuario'])

    old_pwd = request.form.get('current_password')
    new_pwd= request.form.get('new_password')
    conf_pwd = request.form.get('confirm_password')

    if new_pwd != conf_pwd:
        flash("Las contraseñas no coinciden")
    elif not check_password_hash(usuario.contraseña, old_pwd):
        flash("Contraseña no coincide con la contraseña previamente guardada.")
    else:
        usuario.contraseña = generate_password_hash(new_pwd)
        agrega(usuario)
        flash("Contraseña cambiada con éxito")
    return redirect(url_for('perfil.main'))



