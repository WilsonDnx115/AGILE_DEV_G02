from app import db

# Modelo para las Reservas
class Reserva(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cliente = db.Column(db.String(100), nullable=False)
    mesa = db.Column(db.String(10), nullable=False)
    num_personas = db.Column(db.Integer, nullable=False)
    estado = db.Column(db.String(20), default='Pendiente')  # Estado de la reserva (pendiente, confirmada)

# Modelo para las Comandas
class Comanda(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mesa = db.Column(db.String(10), nullable=False)
    pedido = db.Column(db.String(200), nullable=False)
    estado = db.Column(db.String(20), default='Pendiente')  # Estado de la comanda (pendiente, en cocina, listo)
