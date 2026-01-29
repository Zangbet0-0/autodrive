#!/usr/bin/env python3
"""
Script de diagnostic AutoDrive
Vérifie que tout est correctement configuré
"""

import os
import sys
import subprocess
from pathlib import Path

class AutoDriveDiagnostic:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.results = []
        
    def check(self, name, condition, details=""):
        """Enregistrer un résultat de vérification"""
        status = "✅" if condition else "❌"
        self.results.append((status, name, details))
        print(f"{status} {name}" + (f": {details}" if details else ""))
        
    def run_all_checks(self):
        """Exécuter tous les diagnostics"""
        print("=" * 60)
        print("  AutoDrive - Diagnostic Système")
        print("=" * 60)
        print()
        
        self.check_python()
        self.check_pip()
        self.check_directories()
        self.check_files()
        self.check_dependencies()
        self.check_database()
        self.check_media_folder()
        
        print()
        print("=" * 60)
        self.print_summary()
        print("=" * 60)
        
    def check_python(self):
        """Vérifier Python"""
        try:
            version = sys.version_info
            version_str = f"{version.major}.{version.minor}.{version.micro}"
            ok = version.major >= 3 and version.minor >= 8
            self.check("Python", ok, f"Version {version_str}" + (" (OK)" if ok else " (Minimum 3.8 requis)"))
        except Exception as e:
            self.check("Python", False, str(e))
    
    def check_pip(self):
        """Vérifier pip"""
        try:
            result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                                  capture_output=True, text=True)
            self.check("pip", result.returncode == 0, result.stdout.split()[1])
        except Exception as e:
            self.check("pip", False, str(e))
    
    def check_directories(self):
        """Vérifier les répertoires"""
        dirs = {
            "templates": self.project_root / "templates",
            "static": self.project_root / "static",
            "static/js": self.project_root / "static" / "js",
            "static/css": self.project_root / "static" / "css",
            "media": self.project_root / "media",
            "media/vehicules": self.project_root / "media" / "vehicules",
        }
        
        for name, path in dirs.items():
            self.check(f"Dossier: {name}", path.exists())
    
    def check_files(self):
        """Vérifier les fichiers importants"""
        files = {
            "app.py": self.project_root / "app.py",
            "requirements.txt": self.project_root / "requirements.txt",
            "api.js": self.project_root / "static" / "js" / "api.js",
            "index.html": self.project_root / "templates" / "index.html",
            "start_server.bat": self.project_root / "start_server.bat",
        }
        
        for name, path in files.items():
            self.check(f"Fichier: {name}", path.exists())
    
    def check_dependencies(self):
        """Vérifier les dépendances Python"""
        print("\n📦 Vérification des modules Python...")
        
        required = ["flask", "flask_sqlalchemy", "flask_cors", "werkzeug"]
        
        for module in required:
            try:
                __import__(module)
                self.check(f"  {module}", True, "Installé")
            except ImportError:
                self.check(f"  {module}", False, "Non installé")
    
    def check_database(self):
        """Vérifier la base de données"""
        db_path = self.project_root / "autodrive.db"
        exists = db_path.exists()
        
        if exists:
            size = db_path.stat().st_size
            self.check("Base de données", True, f"Existe ({size} bytes)")
        else:
            self.check("Base de données", False, "Pas encore créée (sera créée au démarrage)")
    
    def check_media_folder(self):
        """Vérifier le dossier des médias"""
        media_path = self.project_root / "media" / "vehicules"
        self.check("Dossier médias", media_path.exists(), str(media_path))
    
    def print_summary(self):
        """Afficher le résumé"""
        passed = sum(1 for r in self.results if r[0] == "✅")
        total = len(self.results)
        
        print(f"\n📊 Résumé: {passed}/{total} vérifications réussies")
        
        if passed == total:
            print("\n✅ Tout est prêt! Vous pouvez démarrer le serveur:")
            print("   .\start_server.bat  (Windows)")
            print("   .\start_server.ps1  (PowerShell)")
            print("   ./start_server.sh   (Mac/Linux)")
        else:
            print("\n⚠️  Veuillez corriger les problèmes détectés avant de démarrer")

if __name__ == "__main__":
    diagnostic = AutoDriveDiagnostic()
    diagnostic.run_all_checks()
