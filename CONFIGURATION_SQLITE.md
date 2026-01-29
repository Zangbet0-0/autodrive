# 🗄️ Configuration SQLite - AutoDrive

## 📋 Vue d'ensemble

Le projet AutoDrive utilise maintenant **SQLite** comme base de données. Cela offre:
- ✅ Base de données sans serveur (tout dans un fichier)
- ✅ Stockage persistant des données
- ✅ Sécurité améliorée avec hachage des mots de passe
- ✅ Gestion des médias (photos et vidéos)

---

## 🚀 Démarrage Rapide

### Windows (Batch)
```bash
.\start_server.bat
```

### Windows (PowerShell)
```powershell
.\start_server.ps1
```

### Macros/Linux
```bash
./start_server.sh
```

---

## 📁 Structure de Fichiers

```
auto-drive/
├── app.py                    ← Application Flask principale
├── requirements.txt          ← Dépendances Python
├── start_server.bat          ← Script démarrage Windows (batch)
├── start_server.ps1          ← Script démarrage Windows (PowerShell)
├── autodrive.db              ← Base de données SQLite (créée auto)
├── media/
│   └── vehicules/            ← Stockage des photos et vidéos
├── templates/                ← Pages HTML front-end
├── static/                   ← CSS et JavaScript
└── venv/                      ← Environnement virtuel Python
```

---

## 🗄️ Schéma de Base de Données

### Table: users
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    user_type VARCHAR(20),           -- 'admin' ou 'client'
    phone VARCHAR(20),
    created_at DATETIME,
    is_active BOOLEAN
);
```

### Table: vehicles
```sql
CREATE TABLE vehicles (
    id INTEGER PRIMARY KEY,
    brand VARCHAR(100) NOT NULL,
    model VARCHAR(100) NOT NULL,
    year INTEGER,
    description TEXT,
    price_per_day FLOAT NOT NULL,
    status VARCHAR(20),              -- 'available' ou 'rented'
    image_path VARCHAR(255),
    video_path VARCHAR(255),
    created_at DATETIME,
    updated_at DATETIME
);
```

### Table: reservations
```sql
CREATE TABLE reservations (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    vehicle_id INTEGER NOT NULL,
    start_date DATETIME NOT NULL,
    end_date DATETIME NOT NULL,
    total_cost FLOAT,
    status VARCHAR(20),              -- 'pending', 'confirmed', 'cancelled'
    created_at DATETIME,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(vehicle_id) REFERENCES vehicles(id)
);
```

---

## 🔐 Données de Test

### Compte Admin
```
Username: admin
Password: admin123
Type: admin
```

### Comptes Clients
```
Email: marie.martin@email.com
Password: marie2024

Email: john.doe@email.com
Password: johndoe2024
```

### Véhicules de Test (5)
1. **Kia Picanto** - 25.000 FCFA/jour
2. **Jetour T2** - 55.000 FCFA/jour
3. **Toyota Hilux** - 45.000 FCFA/jour
4. **Mercedes CLS 63 AMG** - 95.000 FCFA/jour
5. **BMW M4** - 60.000 FCFA/jour

---

## 🔌 Endpoints API

### Authentification

#### Login Client
```
POST /api/auth/login
Content-Type: application/json

{
    "email": "marie.martin@email.com",
    "password": "marie2024"
}
```

#### Register Client
```
POST /api/auth/register
Content-Type: application/json

{
    "name": "Nouveau Client",
    "email": "client@email.com",
    "password": "password123",
    "phone": "+237 6xx xxx xxx"
}
```

#### Login Admin
```
POST /api/auth/admin-login
Content-Type: application/json

{
    "username": "admin",
    "password": "admin123"
}
```

---

### Véhicules

#### Récupérer tous les véhicules
```
GET /api/vehicles
```

#### Récupérer un véhicule
```
GET /api/vehicles/{vehicle_id}
```

#### Créer un véhicule (Admin)
```
POST /api/vehicles
Content-Type: application/json

{
    "brand": "Toyota",
    "model": "Camry",
    "year": 2023,
    "price_per_day": 35000,
    "description": "Berline élégante",
    "status": "available"
}
```

#### Mettre à jour un véhicule (Admin)
```
PUT /api/vehicles/{vehicle_id}
Content-Type: application/json

{
    "brand": "Toyota",
    "model": "Camry",
    "price_per_day": 40000,
    "status": "available"
}
```

#### Supprimer un véhicule (Admin)
```
DELETE /api/vehicles/{vehicle_id}
```

---

### Upload de Médias

#### Uploader une image
```
POST /api/vehicles/{vehicle_id}/upload-image
Content-Type: multipart/form-data

file: [binary image file]
```

#### Uploader une vidéo
```
POST /api/vehicles/{vehicle_id}/upload-video
Content-Type: multipart/form-data

file: [binary video file]
```

#### Récupérer l'image d'un véhicule
```
GET /api/vehicles/{vehicle_id}/image
```

#### Récupérer la vidéo d'un véhicule
```
GET /api/vehicles/{vehicle_id}/video
```

---

### Réservations

#### Créer une réservation
```
POST /api/reservations
Content-Type: application/json

{
    "user_id": 1,
    "vehicle_id": 1,
    "start_date": "2026-01-25T09:00:00",
    "end_date": "2026-01-28T18:00:00"
}
```

#### Récupérer les réservations d'un utilisateur
```
GET /api/reservations/user/{user_id}
```

#### Récupérer toutes les réservations (Admin)
```
GET /api/reservations
```

#### Mettre à jour une réservation
```
PUT /api/reservations/{reservation_id}
Content-Type: application/json

{
    "status": "confirmed"
}
```

#### Supprimer une réservation
```
DELETE /api/reservations/{reservation_id}
```

---

## 📦 Installation des Dépendances

### Option 1: Via Script (Recommandé)
```bash
# Windows
.\start_server.bat

# PowerShell
.\start_server.ps1
```

### Option 2: Manuel

```bash
# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement (Windows)
venv\Scripts\activate.bat

# Activer l'environnement (PowerShell)
.\venv\Scripts\Activate.ps1

# Activer l'environnement (Macros/Linux)
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Créer le dossier uploads
mkdir media\vehicules
```

---

## 🔄 Cycle de Vie des Fichiers

### Lors du démarrage du serveur:
1. ✅ Vérifie si `autodrive.db` existe
2. ✅ Si non, la crée avec les tables
3. ✅ Si oui, utilise les données existantes
4. ✅ Initialise les données de test la première fois
5. ✅ Crée le dossier `media/vehicules` s'il manque

### Lors du stockage de média:
1. ✅ Valide le type de fichier
2. ✅ Génère un nom de fichier sécurisé
3. ✅ Sauvegarde dans `media/vehicules/`
4. ✅ Enregistre le chemin en base de données
5. ✅ Supprime l'ancien fichier s'il existe

---

## ⚙️ Configuration Avancée

### Changer le port du serveur

Ouvrir `app.py` et modifier:
```python
if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5001)  # Changer 5000 → 5001
```

### Changer le dossier de stockage

Modifier dans `app.py`:
```python
UPLOAD_FOLDER = os.path.join(basedir, 'media', 'vehicules')
# Remplacer par:
UPLOAD_FOLDER = 'D:/chemin/personnalise'
```

### Augmenter la taille max des fichiers

Modifier dans `app.py`:
```python
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB
# Remplacer par:
MAX_FILE_SIZE = 500 * 1024 * 1024  # 500MB
```

---

## 🐛 Troubleshooting

### Erreur: "Python n'est pas trouvé"
```
Solution: Installer Python depuis https://www.python.org/
         Cocher "Add Python to PATH" lors de l'installation
```

### Erreur: "Port 5000 déjà utilisé"
```
Solution: Changer le port dans app.py (voir Configuration Avancée)
```

### Erreur: "Module non trouvé"
```
Solution: Réinstaller les dépendances:
         pip install -r requirements.txt --force-reinstall
```

### La base de données ne se crée pas
```
Solution: 
1. Vérifier les permissions du dossier
2. Vérifier que SQLite est disponible (installé avec Python)
3. Vérifier le chemin du dossier
```

### Les fichiers ne se sauvegardent pas
```
Solution: 
1. Vérifier que media/vehicules/ existe
2. Vérifier les permissions d'accès au dossier
3. Vérifier la taille du fichier (max 100MB)
```

---

## 📊 Monitoring

### Vérifier la santé du serveur
```
GET http://localhost:5000/health
```

### Exemple de réponse:
```json
{
    "status": "healthy",
    "database": "connected",
    "upload_folder": true
}
```

---

## 🔒 Sécurité

### ⚠️ En Développement (LOCAL SEULEMENT)
- ✅ Debug mode: ON
- ✅ CORS: ALLOWED (toutes origines)
- ✅ Admin hardcodé: admin/admin123
- ✅ Pas de HTTPS

### 🚀 Pour la Production
- ❌ Désactiver le debug mode
- ❌ Implémenter JWT pour les tokens
- ❌ Utiliser HTTPS/SSL
- ❌ Valider tous les inputs
- ❌ Utiliser une base de données externe
- ❌ Implémenter les limites de débit (rate limiting)
- ❌ Sécuriser les uploads (antivirus, scan)

---

## 📞 Support

Pour toute question:
1. Vérifier les logs du serveur
2. Activer le mode debug: `debug=True` dans app.py
3. Consulter la documentation Flask: https://flask.palletsprojects.com/

---

**✅ Configuration SQLite Complète!**

Vous pouvez maintenant utiliser la base de données SQLite avec les uploads de fichiers.

*AutoDrive - 22 Janvier 2026*
