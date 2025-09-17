from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Instancia de SQLAlchemy
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # Configuración de la base de datos
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:Wilson10@localhost/pardos'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'Wilson10'
    
    # Inicializa la base de datos con la aplicación
    db.init_app(app)  # Llamada correcta para asociar db con la app

    return app
