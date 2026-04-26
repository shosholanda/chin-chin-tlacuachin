"""Configurar una aplicación Flask."""


class Config:
    """Configuración de la aplicación Flask."""

    # Database configuration
    DATABASE_USER = "root"
    DATABASE_PASSWORD = "password"
    IP_ADDRESS = "localhost"
    PORT = 3306
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DATABASE_USER}:{DATABASE_PASSWORD}@{IP_ADDRESS}:{PORT}/tlacuachin"
    SESSION_COOKIE_SAMESITE = 'Lax'
    SECRET_KEY = '$up3r_$3cr31_43y'
    UPLOAD_FOLDER = './src/static/uploads/'

    # Track modifications
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class ProductionConfig(Config):
    """Configuración extendida para producción."""

    DEBUG = False
    TESTING = False


class DeveloperConfig(Config):
    """Configuración extendida para desarrollar."""

    DEBUG = True
    TESTING = True
    SECRET_KEY = 'dev'
