'''Controlador para la página principal pública.'''
import functools

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for
)


# Crear el endpoint y lo registra
bp = Blueprint('index', __name__)


@bp.route('/')
def main():
    '''Página de inicio.'''
    return render_template('index.html')
