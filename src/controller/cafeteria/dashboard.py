'''Controlador para la página de inicio principal de la cuenta.'''
from flask import (
    render_template, Blueprint, session, g
)

from src.model.entity.usuario import Usuario
from src.model.repository.repo import *

from src.controller.auth import requiere_inicio_sesion


bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')


@bp.route('/')
@requiere_inicio_sesion
def main():
    '''Método principal a ejecutar.'''
    user = get_by_id(Usuario, session.get('usuario'))
    return render_template('cafeteria/dashboard.html', user=user)
