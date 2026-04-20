# chin-chin-tlacuachin
Aplicación web para el punto de venta de "Chin Chin Tlacuachín"

![](./src/static/img/login.png)

## Instalación de programas necesarios para ejecutar el punto de venta

### Sobre python3
Python3 no permite la instalación de paquetes sin un ambiente virtual, por lo que instalamos pip y venv para poder crear un ambiente virtual e instalar los paquetes que necesitemos.
```bash
$ sudo apt install python3-venv
$ sudo apt install python3-pip
```

Luego creamos el ambiente virtual con:
```bash
$ python3 -m venv <foo>
```

### Ambiente virtual
Activamos el ambiente virtual antes de instalar con pip
**activar**
```bash
$ source env_name/bin/activate
```

**desactivar**
```bash
$ deactivate
```

### Paquetes PIP
Se recomienda instalar manualmente los paquetes para tener la última version disponible
```bash
$ pip install Flask
$ pip install flask-sqlalchemy
$ pip install pymysql
$ pip install cryptography #??
$ pip install waitress # Servidor pro, no modo debug
$ pip install livereload #Recargar el frontend automaticamente
$ pip install Flask-Migration #Relacionado a migraciones
```

guardar con:

```bash
(foo)$ pip freeze > requirements.txt
```

### Verificar lista de paquetes
```bash
$ pip list
```

Los paquetes se pueden instalar automáticamente desde la lista de paquetes de `requirements.txt` como.
```bash
(foo)$ pip install -r requirements.txt
```


## Ejecutar proyecto

Ejecución en modo desarrollo:
```bash
$ flask --app src run --debug
```

Modo producción. Necesitamos exportar las siguientes variables. Los
parámetros **--host y --port** nos dicen la ip y el puerto.**--call**
para regresar el objeto *Flask(__name__)*

```bash
$ export FLASK_APP=main
$ waitress-serve --host localhost --port=8080 --call main:cafeteria_alina
```
# Base de datos
Usamos docker compose para poder descargar una base de datos mysql rápidamente.
```bash
docker compose up

```


# SQL
Para poder conectarse la base de datos correctamente, se deben
especificar correctamente las credenciales en el archivo `config.py`
usualmente son las siguientes:

```python
 PORT: 3306
 USERNAME: 'root'
 PASSWORD: password 
```
### Acceder desde la terminal
Para acceder a la base de datos desde la terminal (previamente configurada a la hora de instalar mysql)
```bash
$ mysql (-h 127.0.0.1 si está en docker) -u <user> -p
```

También, ya debe de existir la base de datos antes de ejecutar el programa
```sql
mysql> CREATE DATABASE <database_name> 
```

# Javascript
NPM dependecies (instalar cuando se pueda)

- mathjs



Instalar repositorio para imprimir en POS 

```bash
$ less src/static/php/ticket_template.php
```
