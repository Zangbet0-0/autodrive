"""
AutoDrive Backend - Flask Application with SQLite Database
Gestion des véhicules, utilisateurs et réservations
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import json

# Configuration
app = Flask(__name__)
CORS(app)

# Configuration SQLite
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{basedir}/autodrive.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_AS_ASCII'] = False

# Configuration Upload Fichiers
UPLOAD_FOLDER = os.path.join(basedir, 'media', 'vehicules')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp4', 'avi', 'mov'}
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Initialiser SQLAlchemy
db = SQLAlchemy(app)

# ===== MODÈLES DE DONNÉES =====

class User(db.Model):
    """Modèle pour les utilisateurs (Admin et Clients)"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)
    user_type = db.Column(db.String(20), default='client')  # 'admin' ou 'client'
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    reservations = db.relationship('Reservation', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hasher le mot de passe"""
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        """Vérifier le mot de passe"""
        return check_password_hash(self.password, password)
    
    def to_dict(self):
        """Convertir l'utilisateur en dictionnaire"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'user_type': self.user_type,
            'phone': self.phone,
            'created_at': self.created_at.isoformat()
        }


class Vehicle(db.Model):
    """Modèle pour les véhicules"""
    __tablename__ = 'vehicles'
    
    id = db.Column(db.Integer, primary_key=True)
    brand = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer)
    description = db.Column(db.Text)
    price_per_day = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='available')  # 'available' ou 'rented'
    image_path = db.Column(db.String(255))
    video_path = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    reservations = db.relationship('Reservation', backref='vehicle', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convertir le véhicule en dictionnaire"""
        return {
            'id': self.id,
            'brand': self.brand,
            'model': self.model,
            'year': self.year,
            'description': self.description,
            'price_per_day': self.price_per_day,
            'status': self.status,
            'image_url': f'/api/vehicles/{self.id}/image' if self.image_path else None,
            'video_url': f'/api/vehicles/{self.id}/video' if self.video_path else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class Reservation(db.Model):
    """Modèle pour les réservations"""
    __tablename__ = 'reservations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    vehicle_id = db.Column(db.Integer, db.ForeignKey('vehicles.id'), nullable=False)
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime, nullable=False)
    total_cost = db.Column(db.Float)
    status = db.Column(db.String(20), default='pending')  # 'pending', 'confirmed', 'cancelled'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convertir la réservation en dictionnaire"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'vehicle_id': self.vehicle_id,
            'user_name': self.user.name if self.user else None,
            'vehicle_info': f"{self.vehicle.brand} {self.vehicle.model}" if self.vehicle else None,
            'start_date': self.start_date.isoformat(),
            'end_date': self.end_date.isoformat(),
            'total_cost': self.total_cost,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


# ===== FONCTIONS UTILITAIRES =====

def allowed_file(filename):
    """Vérifier si le fichier est autorisé"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def generate_file_path(original_filename, vehicle_id):
    """Générer un chemin de fichier sécurisé"""
    ext = secure_filename(original_filename).rsplit('.', 1)[1].lower()
    timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
    filename = f"vehicle_{vehicle_id}_{timestamp}.{ext}"
    return filename


# ===== ROUTES API - AUTHENTIFICATION =====

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Authentifier un utilisateur"""
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email et mot de passe requis'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Identifiants invalides'}), 401
    
    if not user.is_active:
        return jsonify({'error': 'Utilisateur désactivé'}), 403
    
    return jsonify({
        'message': 'Connexion réussie',
        'user': user.to_dict()
    }), 200


@app.route('/api/auth/register', methods=['POST'])
def register():
    """Créer un nouvel utilisateur"""
    data = request.get_json()
    
    # Validation
    required_fields = ['name', 'email', 'password']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'error': 'Champs manquants'}), 400
    
    # Vérifier si l'utilisateur existe déjà
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email déjà utilisé'}), 409
    
    # Créer nouvel utilisateur
    user = User(
        name=data['name'],
        email=data['email'],
        user_type=data.get('user_type', 'client'),
        phone=data.get('phone')
    )
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({
        'message': 'Utilisateur créé avec succès',
        'user': user.to_dict()
    }), 201


@app.route('/api/auth/admin-login', methods=['POST'])
def admin_login():
    """Authentifier un administrateur"""
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'error': 'Username et mot de passe requis'}), 400
    
    # Authentification admin (hardcodée pour la démo, à améliorer en prod)
    if data['username'] == 'admin' and data['password'] == 'admin123':
        return jsonify({
            'message': 'Connexion admin réussie',
            'admin': {
                'username': 'admin',
                'user_type': 'admin',
                'created_at': datetime.utcnow().isoformat()
            }
        }), 200
    
    return jsonify({'error': 'Identifiants admin invalides'}), 401


# ===== ROUTES API - VÉHICULES =====

@app.route('/api/vehicles', methods=['GET'])
def get_vehicles():
    """Récupérer tous les véhicules"""
    vehicles = Vehicle.query.all()
    return jsonify({
        'count': len(vehicles),
        'vehicles': [vehicle.to_dict() for vehicle in vehicles]
    }), 200


@app.route('/api/vehicles/<int:vehicle_id>', methods=['GET'])
def get_vehicle(vehicle_id):
    """Récupérer les détails d'un véhicule"""
    vehicle = Vehicle.query.get(vehicle_id)
    
    if not vehicle:
        return jsonify({'error': 'Véhicule non trouvé'}), 404
    
    return jsonify(vehicle.to_dict()), 200


@app.route('/api/vehicles', methods=['POST'])
def create_vehicle():
    """Créer un nouveau véhicule (Admin)"""
    data = request.get_json()
    
    # Validation
    required_fields = ['brand', 'model', 'price_per_day']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'error': 'Champs obligatoires manquants'}), 400
    
    # Créer véhicule
    vehicle = Vehicle(
        brand=data['brand'],
        model=data['model'],
        year=data.get('year'),
        description=data.get('description'),
        price_per_day=data['price_per_day'],
        status=data.get('status', 'available')
    )
    
    db.session.add(vehicle)
    db.session.commit()
    
    return jsonify({
        'message': 'Véhicule créé avec succès',
        'vehicle': vehicle.to_dict()
    }), 201


@app.route('/api/vehicles/<int:vehicle_id>', methods=['PUT'])
def update_vehicle(vehicle_id):
    """Mettre à jour un véhicule"""
    vehicle = Vehicle.query.get(vehicle_id)
    
    if not vehicle:
        return jsonify({'error': 'Véhicule non trouvé'}), 404
    
    data = request.get_json()
    
    # Mettre à jour les champs
    vehicle.brand = data.get('brand', vehicle.brand)
    vehicle.model = data.get('model', vehicle.model)
    vehicle.year = data.get('year', vehicle.year)
    vehicle.description = data.get('description', vehicle.description)
    vehicle.price_per_day = data.get('price_per_day', vehicle.price_per_day)
    vehicle.status = data.get('status', vehicle.status)
    vehicle.updated_at = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify({
        'message': 'Véhicule mis à jour',
        'vehicle': vehicle.to_dict()
    }), 200


@app.route('/api/vehicles/<int:vehicle_id>', methods=['DELETE'])
def delete_vehicle(vehicle_id):
    """Supprimer un véhicule"""
    vehicle = Vehicle.query.get(vehicle_id)
    
    if not vehicle:
        return jsonify({'error': 'Véhicule non trouvé'}), 404
    
    db.session.delete(vehicle)
    db.session.commit()
    
    return jsonify({'message': 'Véhicule supprimé'}), 200


# ===== ROUTES API - UPLOAD MÉDIAS =====

@app.route('/api/vehicles/<int:vehicle_id>/upload-image', methods=['POST'])
def upload_image(vehicle_id):
    """Uploader une image pour un véhicule"""
    vehicle = Vehicle.query.get(vehicle_id)
    
    if not vehicle:
        return jsonify({'error': 'Véhicule non trouvé'}), 404
    
    if 'file' not in request.files:
        return jsonify({'error': 'Aucun fichier fourni'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'Nom de fichier vide'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Type de fichier non autorisé'}), 400
    
    # Supprimer l'image précédente si elle existe
    if vehicle.image_path:
        try:
            os.remove(os.path.join(app.config['UPLOAD_FOLDER'], vehicle.image_path))
        except:
            pass
    
    # Sauvegarder le fichier
    filename = generate_file_path(file.filename, vehicle_id)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)
    
    # Mettre à jour la base de données
    vehicle.image_path = filename
    vehicle.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'message': 'Image uploadée avec succès',
        'filename': filename,
        'vehicle': vehicle.to_dict()
    }), 200


@app.route('/api/vehicles/<int:vehicle_id>/upload-video', methods=['POST'])
def upload_video(vehicle_id):
    """Uploader une vidéo pour un véhicule"""
    vehicle = Vehicle.query.get(vehicle_id)
    
    if not vehicle:
        return jsonify({'error': 'Véhicule non trouvé'}), 404
    
    if 'file' not in request.files:
        return jsonify({'error': 'Aucun fichier fourni'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'Nom de fichier vide'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Type de fichier non autorisé'}), 400
    
    # Supprimer la vidéo précédente si elle existe
    if vehicle.video_path:
        try:
            os.remove(os.path.join(app.config['UPLOAD_FOLDER'], vehicle.video_path))
        except:
            pass
    
    # Sauvegarder le fichier
    filename = generate_file_path(file.filename, vehicle_id)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)
    
    # Mettre à jour la base de données
    vehicle.video_path = filename
    vehicle.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'message': 'Vidéo uploadée avec succès',
        'filename': filename,
        'vehicle': vehicle.to_dict()
    }), 200


@app.route('/api/vehicles/<int:vehicle_id>/image', methods=['GET'])
def get_image(vehicle_id):
    """Récupérer l'image d'un véhicule"""
    vehicle = Vehicle.query.get(vehicle_id)
    
    if not vehicle or not vehicle.image_path:
        return jsonify({'error': 'Image non trouvée'}), 404
    
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], vehicle.image_path)
    
    if not os.path.exists(file_path):
        return jsonify({'error': 'Fichier non trouvé'}), 404
    
    return app.send_file(file_path)


@app.route('/api/vehicles/<int:vehicle_id>/video', methods=['GET'])
def get_video(vehicle_id):
    """Récupérer la vidéo d'un véhicule"""
    vehicle = Vehicle.query.get(vehicle_id)
    
    if not vehicle or not vehicle.video_path:
        return jsonify({'error': 'Vidéo non trouvée'}), 404
    
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], vehicle.video_path)
    
    if not os.path.exists(file_path):
        return jsonify({'error': 'Fichier non trouvé'}), 404
    
    return app.send_file(file_path)


# ===== ROUTES API - RÉSERVATIONS =====

@app.route('/api/reservations', methods=['POST'])
def create_reservation():
    """Créer une nouvelle réservation"""
    data = request.get_json()
    
    # Validation
    required_fields = ['user_id', 'vehicle_id', 'start_date', 'end_date']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'error': 'Champs manquants'}), 400
    
    # Vérifier que l'utilisateur et le véhicule existent
    user = User.query.get(data['user_id'])
    vehicle = Vehicle.query.get(data['vehicle_id'])
    
    if not user or not vehicle:
        return jsonify({'error': 'Utilisateur ou véhicule non trouvé'}), 404
    
    # Parser les dates
    try:
        start_date = datetime.fromisoformat(data['start_date'])
        end_date = datetime.fromisoformat(data['end_date'])
    except:
        return jsonify({'error': 'Format de date invalide'}), 400
    
    # Vérifier la disponibilité
    if start_date >= end_date:
        return jsonify({'error': 'La date de fin doit être après la date de début'}), 400
    
    # Calculer le coût
    days = (end_date - start_date).days
    total_cost = days * vehicle.price_per_day
    
    # Créer la réservation
    reservation = Reservation(
        user_id=data['user_id'],
        vehicle_id=data['vehicle_id'],
        start_date=start_date,
        end_date=end_date,
        total_cost=total_cost,
        status='pending'
    )
    
    db.session.add(reservation)
    db.session.commit()
    
    return jsonify({
        'message': 'Réservation créée avec succès',
        'reservation': reservation.to_dict()
    }), 201


@app.route('/api/reservations/user/<int:user_id>', methods=['GET'])
def get_user_reservations(user_id):
    """Récupérer les réservations d'un utilisateur"""
    reservations = Reservation.query.filter_by(user_id=user_id).all()
    
    return jsonify({
        'count': len(reservations),
        'reservations': [res.to_dict() for res in reservations]
    }), 200


@app.route('/api/reservations', methods=['GET'])
def get_all_reservations():
    """Récupérer toutes les réservations (Admin)"""
    reservations = Reservation.query.all()
    
    return jsonify({
        'count': len(reservations),
        'reservations': [res.to_dict() for res in reservations]
    }), 200


@app.route('/api/reservations/<int:reservation_id>', methods=['PUT'])
def update_reservation(reservation_id):
    """Mettre à jour le statut d'une réservation"""
    reservation = Reservation.query.get(reservation_id)
    
    if not reservation:
        return jsonify({'error': 'Réservation non trouvée'}), 404
    
    data = request.get_json()
    
    if 'status' in data:
        reservation.status = data['status']
    
    db.session.commit()
    
    return jsonify({
        'message': 'Réservation mise à jour',
        'reservation': reservation.to_dict()
    }), 200


@app.route('/api/reservations/<int:reservation_id>', methods=['DELETE'])
def delete_reservation(reservation_id):
    """Supprimer une réservation"""
    reservation = Reservation.query.get(reservation_id)
    
    if not reservation:
        return jsonify({'error': 'Réservation non trouvée'}), 404
    
    db.session.delete(reservation)
    db.session.commit()
    
    return jsonify({'message': 'Réservation supprimée'}), 200


# ===== ROUTES STATIQUES =====

@app.route('/')
def index():
    """Page d'accueil"""
    return render_template('index.html')

@app.route('/login')
def login_page():
    """Page de connexion"""
    return render_template('login.html')

@app.route('/inscription')
def inscription_page():
    """Page d'inscription"""
    return render_template('insription.html')

@app.route('/admin')
def admin_login_page():
    """Page de connexion admin"""
    return render_template('adminlog.html')

@app.route('/gestion')
def admin_dashboard():
    """Tableau de bord admin"""
    return render_template('gestion.html')

@app.route('/mes-locations')
def user_dashboard():
    """Tableau de bord utilisateur"""
    return render_template('mes-locations.html')


@app.route('/health', methods=['GET'])
def health():
    """Vérification de la santé du serveur"""
    return jsonify({
        'status': 'healthy',
        'database': 'connected',
        'upload_folder': os.path.exists(UPLOAD_FOLDER)
    }), 200


# ===== GESTION DES ERREURS =====

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Ressource non trouvée'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Erreur serveur interne'}), 500


# ===== INITIALISATION DE LA BASE DE DONNÉES =====

def init_db():
    """Initialiser la base de données avec des données de test"""
    with app.app_context():
        # Créer les tables
        db.create_all()
        
        # Vérifier si les données existent déjà
        if Vehicle.query.first():
            print("Base de données déjà initialisée")
            return
        
        # Ajouter des véhicules de test
        vehicles_data = [
            {
                'brand': 'Kia',
                'model': 'Picanto',
                'year': 2023,
                'price_per_day': 25000,
                'description': 'Petite citadine économique et confortable',
                'image_path': 'kia-picanto blache.png'
            },
            {
                'brand': 'Jetour',
                'model': 'T2',
                'year': 2022,
                'price_per_day': 55000,
                'description': 'SUV compact avec bon espace intérieur',
                'image_path': 'jetour T2 jaune.png'
            },
            {
                'brand': 'Toyota',
                'model': 'Hilux',
                'year': 2021,
                'price_per_day': 45000,
                'description': 'Pick-up robuste et fiable',
                'image_path': 'toyota hilux blue.png'
            },
            {
                'brand': 'Mercedes',
                'model': 'CLS 63 AMG',
                'year': 2020,
                'price_per_day': 95000,
                'description': 'Berline sportive de luxe avec moteur V8 biturbo',
                'video_path': 'Mercedes cls 63 AMG V8 5.5l bi turbo.mp4'
            },
            {
                'brand': 'BMW',
                'model': 'M4',
                'year': 2022,
                'price_per_day': 60000,
                'description': 'Coupé sportif haute performance',
                'image_path': 'bmw_m4.jpg'
            }
        ]
        
        for vehicle_data in vehicles_data:
            vehicle = Vehicle(**vehicle_data)
            db.session.add(vehicle)
        
        # Ajouter des utilisateurs de test
        users_data = [
            {
                'name': 'Marie Martin',
                'email': 'marie.martin@email.com',
                'user_type': 'client',
                'phone': '+237 6xx xxx xxx'
            },
            {
                'name': 'John Doe',
                'email': 'john.doe@email.com',
                'user_type': 'client',
                'phone': '+237 6yy yyy yyy'
            }
        ]
        
        for user_data in users_data:
            user = User(**user_data)
            if user_data['email'] == 'marie.martin@email.com':
                user.set_password('marie2024')
            else:
                user.set_password('johndoe2024')
            db.session.add(user)
        
        db.session.commit()
        print("✅ Base de données initialisée avec succès")


if __name__ == '__main__':
    # Initialiser la base de données
    init_db()
    
    # Démarrer le serveur
    print("🚀 AutoDrive API Server démarrage...")
    print("📌 Adresse: http://localhost:5000")
    print("📁 Dossier uploads: " + UPLOAD_FOLDER)
    app.run(debug=True, host='localhost', port=5000)
