@echo off
REM Script de démarrage du serveur AutoDrive
REM Vérifie Python, installe les dépendances et lance le serveur

echo ========================================
echo  AutoDrive - Serveur de Démarrage
echo ========================================
echo.

REM Vérifier Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python n'est pas installé ou pas dans PATH
    echo Téléchargez Python depuis https://www.python.org/
    pause
    exit /b 1
)

echo ✅ Python trouvé

REM Créer virtualenv si nécessaire
if not exist "venv" (
    echo 📦 Création de l'environnement virtuel...
    python -m venv venv
)

REM Activer virtualenv
echo 🔧 Activation de l'environnement virtuel...
call venv\Scripts\activate.bat

REM Installer les dépendances
echo 📥 Installation des dépendances...
pip install -r requirements.txt

REM Créer le dossier media/vehicules s'il n'existe pas
if not exist "media\vehicules" (
    echo 📁 Création du dossier media/vehicules...
    mkdir media\vehicules
)

REM Démarrer le serveur
echo.
echo ========================================
echo  🚀 Démarrage du serveur AutoDrive
echo ========================================
echo.
echo 📌 Serveur disponible sur: http://localhost:5000
echo 📁 Dossier uploads: %cd%\media\vehicules
echo 🛑 Appuyez sur Ctrl+C pour arrêter le serveur
echo.

python app.py

pause
