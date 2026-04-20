"""Configurar una aplicación Flask."""


class Config:
    """Configuración de la aplicación Flask."""

    # Database configuration
    DATABASE_NAME = "tlacuachin"
    DATABASE_USER = "root"
    DATABASE_PASSWORD = "password"
    IP_ADDRESS = "localhost"
    PORT = 3306
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DATABASE_USER}:{DATABASE_PASSWORD}@{IP_ADDRESS}:{PORT}/{DATABASE_NAME}"
    SESSION_COOKIE_SAMESITE = 'Lax'
    SECRET_KEY = '$up3r_$3cr31_43y'
    UPLOAD_FOLDER = './src/static/img/'

    # Track modifications
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class ProductionConfig(Config):
    """Configuración extendida para producción."""
    # Debug no está recomendado porque puede no funcionar bien!
    # Usar mejor flask run --debug
    DEBUG = False
    TESTING = False


class DeveloperConfig(Config):
    """Configuración extendida para desarrollar."""
    # Debug no está recomendado porque puede no funcionar bien!
    # SQLALCHEMY_DATABASE_URI = f"mysql+pymysql:///:memory:"
    DEBUG = True
    TESTING = True
    SECRET_KEY = 'dev'
