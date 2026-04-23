'''Controlador para la página principal pública.'''
import functools

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for
)

from src.controller.auth import no_requiere_inicio_sesion

# Endpoint de todo el exterior de la aplicación
bp = Blueprint('index', __name__)


@bp.route('/')
@no_requiere_inicio_sesion
def main():
    '''Página de inicio.'''
    return render_template('index.html')
