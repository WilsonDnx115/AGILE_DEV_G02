from flask import Blueprint, request, jsonify
from .models import db, Reserva, Comanda

# Definir Blueprint para las rutas
main_routes = Blueprint('main', __name__)

# Ruta para crear una nueva reserva (HU 1.4)
@main_routes.route('/reserva', methods=['POST'])
def crear_reserva():
    data = request.get_json()  # Obtener los datos enviados como JSON
    
    nueva_reserva = Reserva(cliente=data['cliente'], mesa=data['mesa'], num_personas=data['num_personas'])
    
    db.session.add(nueva_reserva)
    db.session.commit()
    
    return jsonify({"mensaje": "Reserva creada", "id_reserva": nueva_reserva.id}), 201

# Ruta para consultar disponibilidad de mesas (HU 1.1)
@main_routes.route('/disponibilidad', methods=['GET'])
def disponibilidad():
    mesas_disponibles = Reserva.query.filter_by(estado='Pendiente').all()  # Buscar mesas con estado "Pendiente"
    mesas = [{"id": r.id, "mesa": r.mesa, "num_personas": r.num_personas} for r in mesas_disponibles]
    
    return jsonify(mesas), 200

# Ruta para listar todas las reservas (HU 1.2)
@main_routes.route('/reservas', methods=['GET'])
def obtener_reservas():
    reservas = Reserva.query.all()
    reservas_list = [{"id": r.id, "cliente": r.cliente, "mesa": r.mesa, "num_personas": r.num_personas, "estado": r.estado} for r in reservas]
    
    return jsonify(reservas_list), 200

# Ruta para enviar una solicitud de reserva (HU 1.3)
@main_routes.route('/reserva/<int:id_reserva>', methods=['PATCH'])
def enviar_reserva(id_reserva):
    reserva = Reserva.query.get_or_404(id_reserva)
    reserva.estado = 'Confirmada'  # Cambiar estado de la reserva a "Confirmada"
    db.session.commit()
    
    return jsonify({"mensaje": "Reserva confirmada", "id_reserva": reserva.id}), 200

# Ruta para generar una nueva comanda (HU 2.1)
@main_routes.route('/comanda', methods=['POST'])
def crear_comanda():
    data = request.get_json()
    nueva_comanda = Comanda(mesa=data['mesa'], pedido=data['pedido'])
    
    db.session.add(nueva_comanda)
    db.session.commit()
    
    return jsonify({"mensaje": "Comanda creada", "id_comanda": nueva_comanda.id}), 201

# Ruta para recibir una comanda (HU 2.2)
@main_routes.route('/comanda/<int:id_comanda>', methods=['PATCH'])
def recibir_comanda(id_comanda):
    comanda = Comanda.query.get_or_404(id_comanda)
    comanda.estado = 'En cocina'  # Cambiar el estado de la comanda a "En cocina"
    db.session.commit()
    
    return jsonify({"mensaje": "Comanda en cocina", "id_comanda": comanda.id}), 200
