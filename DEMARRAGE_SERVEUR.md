# ⚡ DÉMARRAGE SUPER RAPIDE - AutoDrive SQLite

## 🎯 En 3 étapes

### ✅ Étape 1: Vérifier Python
```bash
python --version
```

**❌ Si erreur**: Installer Python depuis https://www.python.org

---

### ✅ Étape 2: Démarrer le serveur

#### Windows
Cliquer 2 fois sur:
```
start_server.bat
```

#### PowerShell
```powershell
.\start_server.ps1
```

#### Mac/Linux
```bash
./start_server.sh
```

---

### ✅ Étape 3: Utiliser AutoDrive

**Serveur Backend**: http://localhost:5000

**Frontend**: 
```
file:///D:/Desktop/MR/auto-drive/templates/index.html
```

---

## 🔐 Identifiants

### Client
```
Email: marie.martin@email.com
Pass:  marie2024
```

### Admin
```
User:  admin
Pass:  admin123
```

---

## 📊 Vérifier que tout fonctionne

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

---

## 🎓 Apprendre Plus

- 📖 [Guide Complet](GUIDE_COMPLET_SQLITE.md)
- 📖 [Configuration](CONFIGURATION_SQLITE.md)
- 📖 [Intégration Frontend](GUIDE_INTEGRATION_FRONTEND.md)
- 📮 [Tests Postman](AutoDrive_API.postman_collection.json)

---

## ✨ C'est Tout!

Votre serveur AutoDrive tourne maintenant! 🚀
