'''Punto de partida del punto de venta.'''
# Esto ya ni siquiera se va a usar porque se corre desde el módulo src
# from src import app
# from livereload import Server

from flask import (render_template, redirect, g, url_for)


@app.route('/')
def home():
    '''Página pública.'''
    if g.user is None:
        return redirect(url_for('dashboard.main'))
    else:
        return render_template('home.html')

def get_object_server():
    '''Regresa la aplicacion como un objeto.'''
    return app


if __name__ == '__main__':
    app.run()
    # server = Server(app.wsgi_app)
    # server.serve(port=5000)
