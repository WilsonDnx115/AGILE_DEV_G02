from app import create_app
from app.models import db

# Crear la aplicación Flask
app = create_app()

# Usar el contexto de la aplicación para crear las tablas
with app.app_context():
    db.create_all()  # Esto creará las tablas según los modelos definidos
    print("Tablas creadas correctamente en la base de datos.")
