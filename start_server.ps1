# Script PowerShell de démarrage du serveur AutoDrive

Write-Host "========================================"
Write-Host "  AutoDrive - Serveur de Démarrage" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Vérifier Python
try {
    python --version | Out-Null
    Write-Host "✅ Python trouvé" -ForegroundColor Green
} catch {
    Write-Host "❌ Python n'est pas installé ou pas dans PATH" -ForegroundColor Red
    Write-Host "Téléchargez Python depuis https://www.python.org/"
    Read-Host "Appuyez sur Entrée pour fermer"
    exit 1
}

# Créer virtualenv si nécessaire
if (!(Test-Path "venv")) {
    Write-Host "📦 Création de l'environnement virtuel..." -ForegroundColor Yellow
    python -m venv venv
}

# Activer virtualenv
Write-Host "🔧 Activation de l'environnement virtuel..." -ForegroundColor Yellow
. .\venv\Scripts\Activate.ps1

# Installer les dépendances
Write-Host "📥 Installation des dépendances..." -ForegroundColor Yellow
pip install -r requirements.txt | Out-Null

# Créer le dossier media/vehicules s'il n'existe pas
if (!(Test-Path "media\vehicules")) {
    Write-Host "📁 Création du dossier media/vehicules..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path "media\vehicules" -Force | Out-Null
}

# Démarrer le serveur
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  🚀 Démarrage du serveur AutoDrive" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "📌 Serveur disponible sur: http://localhost:5000" -ForegroundColor Cyan
Write-Host "📁 Dossier uploads: $(Get-Location)\media\vehicules" -ForegroundColor Cyan
Write-Host "🛑 Appuyez sur Ctrl+C pour arrêter le serveur" -ForegroundColor Yellow
Write-Host ""

python app.py

Read-Host "Appuyez sur Entrée pour fermer"
