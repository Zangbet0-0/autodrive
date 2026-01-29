# 🚀 Guide Complet - AutoDrive avec SQLite

## 📌 Vue d'ensemble

AutoDrive est maintenant une **application web complète** avec:
- ✅ **Frontend**: Pages HTML/CSS/JavaScript
- ✅ **Backend**: Serveur Flask Python
- ✅ **Database**: SQLite (persistance des données)
- ✅ **Médias**: Stockage des photos et vidéos

---

## ⚡ Démarrage Rapide (< 5 minutes)

### Étape 1: Vérifier Python
```bash
python --version
# Doit afficher: Python 3.8+
```

Si Python n'est pas installé:
👉 [Télécharger Python](https://www.python.org/downloads/)
- ✅ Sélectionner Python 3.8 ou plus récent
- ✅ **IMPORTANT**: Cocher "Add Python to PATH"

### Étape 2: Démarrer le serveur

**Option A: Windows (Batch)**
```bash
.\start_server.bat
```

**Option B: Windows (PowerShell)**
```powershell
.\start_server.ps1
```

**Option C: Manuel**
```bash
# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement (Windows)
venv\Scripts\activate.bat

# Installer les dépendances
pip install -r requirements.txt

# Démarrer le serveur
python app.py
```

### Étape 3: Tester le serveur

Ouvrir dans le navigateur:
```
http://localhost:5000/health
```

Vous devriez voir:
```json
{
    "status": "healthy",
    "database": "connected",
    "upload_folder": true
}
```

### Étape 4: Ouvrir le frontend

Ouvrir dans le navigateur:
```
file:///D:/Desktop/MR/auto-drive/templates/index.html
```

ou utiliser **Live Server** VS Code.

---

## 🔐 Identifiants de Test

### 👤 Clients
```
Email:    marie.martin@email.com
Password: marie2024

Email:    john.doe@email.com
Password: johndoe2024
```

### 🛡️ Admin
```
Username: admin
Password: admin123
```

---

## 🎯 Flux d'Utilisation

### Pour les Clients

```
1. Ouvrir index.html
2. Cliquer "Se connecter"
3. Entrer marie.martin@email.com / marie2024
4. Voir les véhicules disponibles
5. Cliquer "Mes locations" pour voir les réservations
```

### Pour les Administrateurs

```
1. Ouvrir index.html
2. Cliquer le lien "Admin" (rouge)
3. Entrer admin / admin123
4. Accéder à gestion.html
5. Gérer les véhicules et réservations
```

---

## 📁 Structure du Projet

```
auto-drive/
│
├── 🐍 Backend (Python/Flask)
│   ├── app.py                          ← Serveur principal
│   ├── requirements.txt                ← Dépendances
│   ├── autodrive.db                    ← Base de données (créée auto)
│   ├── start_server.bat                ← Démarrage Windows
│   ├── start_server.ps1                ← Démarrage PowerShell
│   └── CONFIGURATION_SQLITE.md         ← Doc configuration
│
├── 🌐 Frontend (HTML/CSS/JS)
│   ├── templates/
│   │   ├── index.html                  ← Accueil
│   │   ├── login.html                  ← Connexion client
│   │   ├── adminlog.html               ← Connexion admin
│   │   ├── gestion.html                ← Tableau de bord admin
│   │   ├── mes-locations.html          ← Réservations client
│   │   └── insription.html             ← Inscription
│   │
│   └── static/
│       ├── css/
│       │   ├── style.css
│       │   └── ...
│       └── js/
│           ├── main.js                 ← JavaScript général
│           └── api.js                  ← Utilitaires API
│
├── 📦 Médias
│   └── vehicules/                      ← Photos et vidéos
│       ├── kia-picanto blache.png
│       ├── jetour T2 jaune.png
│       ├── toyota hilux blue.png
│       ├── Mercedes cls 63 AMG.mp4
│       └── bmw_m4.jpg
│
└── 📚 Documentation
    ├── README.md
    ├── QUICKSTART.md
    └── CONFIGURATION_SQLITE.md
```

---

## 🔄 Flux de Données

```
┌─────────────────────────────────────────────────┐
│             Frontend (HTML/CSS/JS)              │
│         (templates/*.html + static/*)           │
└────────────────┬────────────────────────────────┘
                 │
                 ↓ HTTP Requests
         ┌───────────────────┐
         │   Flask API       │
         │  (app.py)         │
         └────────┬──────────┘
                  │
         ┌────────┴──────────┐
         ↓                   ↓
    ┌──────────┐        ┌──────────────┐
    │ SQLite   │        │  media/      │
    │ Database │        │  vehicules/  │
    └──────────┘        └──────────────┘
```

---

## 🔌 Endpoints Disponibles

### Authentification
```
POST   /api/auth/login              ← Connexion client
POST   /api/auth/register           ← Inscription client
POST   /api/auth/admin-login        ← Connexion admin
```

### Véhicules
```
GET    /api/vehicles                ← Tous les véhicules
GET    /api/vehicles/{id}           ← Un véhicule
POST   /api/vehicles                ← Créer un véhicule
PUT    /api/vehicles/{id}           ← Mettre à jour
DELETE /api/vehicles/{id}           ← Supprimer
```

### Médias
```
POST   /api/vehicles/{id}/upload-image    ← Uploader une image
POST   /api/vehicles/{id}/upload-video    ← Uploader une vidéo
GET    /api/vehicles/{id}/image           ← Récupérer l'image
GET    /api/vehicles/{id}/video           ← Récupérer la vidéo
```

### Réservations
```
POST   /api/reservations                  ← Créer une réservation
GET    /api/reservations                  ← Toutes les réservations (admin)
GET    /api/reservations/user/{id}        ← Réservations d'un utilisateur
PUT    /api/reservations/{id}             ← Mettre à jour
DELETE /api/reservations/{id}             ← Supprimer
```

---

## 📊 Base de Données

### Entités Principales

**Users (Utilisateurs)**
- id, name, email, password, user_type, phone, created_at, is_active

**Vehicles (Véhicules)**
- id, brand, model, year, description, price_per_day, status, image_path, video_path

**Reservations (Réservations)**
- id, user_id, vehicle_id, start_date, end_date, total_cost, status

---

## 💾 Utilisation de l'API depuis le Frontend

### Exemple 1: Récupérer tous les véhicules

```javascript
// Dans un script HTML ou dans api.js
api.getVehicles()
    .then(data => {
        console.log('Véhicules:', data.vehicles);
    })
    .catch(error => {
        console.error('Erreur:', error);
    });
```

### Exemple 2: Login Client

```javascript
api.loginClient('marie.martin@email.com', 'marie2024')
    .then(response => {
        api.saveUser(response.user);
        window.location.href = 'index.html';
    })
    .catch(error => {
        showNotification('Identifiants invalides', 'error');
    });
```

### Exemple 3: Uploader une image

```javascript
const fileInput = document.querySelector('input[type="file"]');
const file = fileInput.files[0];
const vehicleId = 1;

api.uploadImage(vehicleId, file)
    .then(response => {
        showNotification('Image uploadée', 'success');
    })
    .catch(error => {
        showNotification('Erreur lors de l\'upload', 'error');
    });
```

### Exemple 4: Créer une réservation

```javascript
const reservationData = {
    user_id: 1,
    vehicle_id: 3,
    start_date: '2026-01-25T09:00:00',
    end_date: '2026-01-28T18:00:00'
};

api.createReservation(reservationData)
    .then(response => {
        showNotification('Réservation créée', 'success');
    })
    .catch(error => {
        showNotification('Erreur: ' + error.message, 'error');
    });
```

---

## ⚙️ Configuration

### Voir la documentation complète:
👉 [CONFIGURATION_SQLITE.md](CONFIGURATION_SQLITE.md)

### Points clés:
- Port: `5000` (modifiable dans `app.py`)
- Base de données: `autodrive.db` (dossier projet)
- Dossier uploads: `media/vehicules/`
- Max taille fichier: `100 MB`

---

## 🧪 Test du Système Complet

### Checklist de test

- [ ] Serveur démarre sans erreur
  ```bash
  .\start_server.bat
  ```

- [ ] Santé du serveur OK
  ```
  http://localhost:5000/health
  ```

- [ ] Récupérer les véhicules
  ```
  http://localhost:5000/api/vehicles
  ```

- [ ] Login client fonctionne
  ```
  Email: marie.martin@email.com
  Password: marie2024
  ```

- [ ] Login admin fonctionne
  ```
  Username: admin
  Password: admin123
  ```

- [ ] Voir les véhicules dans index.html
  ```
  Ouvrir templates/index.html
  ```

- [ ] Créer une réservation (dev console)
  ```javascript
  api.createReservation({
      user_id: 1,
      vehicle_id: 1,
      start_date: '2026-01-25T09:00:00',
      end_date: '2026-01-28T18:00:00'
  })
  ```

---

## 🐛 Troubleshooting

### ❌ Erreur: "Port 5000 déjà utilisé"
```bash
# Chercher le processus utilisant le port 5000
netstat -ano | findstr :5000

# Tuer le processus (remplacer PID)
taskkill /PID <PID> /F
```

### ❌ Erreur: "Module Flask non trouvé"
```bash
# Réinstaller les dépendances
pip install -r requirements.txt --force-reinstall
```

### ❌ Erreur: "Base de données corrompue"
```bash
# Supprimer la base de données
del autodrive.db

# Elle se créera automatiquement au démarrage
python app.py
```

### ❌ Erreur CORS (cross-origin)
```
→ C'est normal en développement
→ Le serveur autorise toutes les origines (CORS)
```

### ❌ Les fichiers ne s'uploadent pas
```bash
# Vérifier que le dossier existe
mkdir media\vehicules

# Vérifier les permissions du dossier
# Vérifier la taille du fichier (< 100MB)
```

---

## 📈 Prochaines Étapes

### Court terme
- [ ] Intégrer l'API dans tous les templates HTML
- [ ] Tester les uploads de fichiers
- [ ] Valider les formulaires côté client

### Moyen terme
- [ ] Ajouter la validation côté serveur
- [ ] Implémenter JWT tokens
- [ ] Ajouter les limites de débit (rate limiting)
- [ ] Implémenter la pagination

### Long terme
- [ ] Déployer sur un serveur (Heroku, AWS, etc.)
- [ ] Utiliser une vraie base de données (PostgreSQL)
- [ ] Mettre en place HTTPS/SSL
- [ ] Implémenter une API Gateway
- [ ] Ajouter des tests automatisés

---

## 📞 Support

### Pour déboguer:
1. Ouvrir la console du navigateur (F12)
2. Aller dans l'onglet "Console"
3. Regarder les logs et erreurs
4. Vérifier les logs du serveur Flask

### Commandes utiles:
```bash
# Voir les véhicules stockés
curl http://localhost:5000/api/vehicles

# Tester un login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"marie.martin@email.com","password":"marie2024"}'
```

---

## ✅ Résumé

| Aspect | Avant | Maintenant |
|--------|-------|-----------|
| **Données** | localStorage (volatile) | SQLite (persistant) |
| **Sécurité** | Texte clair | Hachage des mots de passe |
| **Médias** | Liens statiques | Upload dynamique |
| **API** | Aucune | REST API complète |
| **Scalabilité** | Locale | Prête pour production |

---

**🎉 AutoDrive avec SQLite est maintenant opérationnel!**

*Dernière mise à jour: 22 Janvier 2026*
