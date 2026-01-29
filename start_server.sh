#!/bin/bash

# Script de démarrage du serveur AutoDrive pour Mac/Linux
# Utilisation: ./start_server.sh

echo "========================================"
echo "  AutoDrive - Serveur de Démarrage"
echo "========================================"
echo ""

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 n'est pas installé"
    echo "Installez Python3 avec: brew install python3"
    exit 1
fi

echo "✅ Python trouvé: $(python3 --version)"
echo ""

# Créer virtualenv si nécessaire
if [ ! -d "venv" ]; then
    echo "📦 Création de l'environnement virtuel..."
    python3 -m venv venv
fi

# Activer virtualenv
echo "🔧 Activation de l'environnement virtuel..."
source venv/bin/activate

# Installer les dépendances
echo "📥 Installation des dépendances..."
pip install -r requirements.txt > /dev/null 2>&1

# Créer le dossier media/vehicules s'il n'existe pas
if [ ! -d "media/vehicules" ]; then
    echo "📁 Création du dossier media/vehicules..."
    mkdir -p media/vehicules
fi

# Démarrer le serveur
echo ""
echo "========================================"
echo "  🚀 Démarrage du serveur AutoDrive"
echo "========================================"
echo ""
echo "📌 Serveur disponible sur: http://localhost:5000"
echo "📁 Dossier uploads: $(pwd)/media/vehicules"
echo "🛑 Appuyez sur Ctrl+C pour arrêter le serveur"
echo ""

python3 app.py
