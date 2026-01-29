# 👨‍💼 GUIDE ADMINISTRATEUR - SYNCHRONISATION MÉDIAS VÉHICULES

## 🎯 Pour le Responsable AutoDrive

Ce guide vous montre comment utiliser les photos et vidéos des véhicules dans **gestion.html**

---

## 🚀 Démarrage Rapide

### Étape 1 : Se Connecter
1. Ouvrir **adminlog.html**
2. Entrer : `admin` / `admin123`
3. Cliquer "Se connecter"
4. → Redirection vers **gestion.html**

### Étape 2 : Accéder à la Gestion des Véhicules
1. Menu gauche → **"🚗 Gestion des Véhicules"**
2. Voir la liste des **5 véhicules de référence**
3. Chaque véhicule affiche sa **photo ou vidéo** ✅

### Étape 3 : Voir les Véhicules
La page affiche :
- ✅ Photo/vidéo du véhicule
- ✅ Marque et modèle
- ✅ Type (Citadine, SUV, etc.)
- ✅ Prix par jour en FCFA
- ✅ Plaque d'immatriculation
- ✅ Boutons : Modifier, Réservations, Supprimer

---

## 📋 Les 5 Véhicules de Référence

### 1️⃣ Kia Picanto - PHOTO
```
Marque : Kia
Modèle : Picanto
Type : Citadine
Année : 2023
Prix : 25.000 FCFA/jour
Photo : kia-picanto blache.png (image blanche)
```

### 2️⃣ Jetour T2 - PHOTO
```
Marque : Jetour
Modèle : T2
Type : SUV
Année : 2022
Prix : 55.000 FCFA/jour
Photo : jetour T2 jaune.png (image jaune)
```

### 3️⃣ Toyota Hilux - PHOTO
```
Marque : Toyota
Modèle : Hilux
Type : Utilitaire
Année : 2023
Prix : 45.000 FCFA/jour
Photo : toyota hilux blue.png (image bleue)
```

### 4️⃣ Mercedes CLS 63 AMG - VIDÉO
```
Marque : Mercedes
Modèle : CLS 63 AMG
Type : Luxe
Année : 2023
Prix : 95.000 FCFA/jour
Vidéo : Mercedes cls 63 AMG V8 5.5l bi turbo.mp4 (AUTO-PLAY)
```

### 5️⃣ BMW M4 - PHOTO
```
Marque : BMW
Modèle : M4
Type : Coupé
Année : 2023
Prix : 60.000 FCFA/jour
Photo : bmw_m4.jpg (image grise)
```

---

## ➕ Ajouter un Nouveau Véhicule

### Aller à la Section "Ajouter un Véhicule"
1. Menu gauche → **"➕ Ajouter un Véhicule"**
2. Remplir le formulaire complet

### Remplir les Champs

#### **Informations Générales**
- **Marque** : Ex: Audi
- **Modèle** : Ex: A4
- **Année** : 2023
- **Type de véhicule** : Sélectionner (Citadine, SUV, **Coupé**, etc.)
- **Plaque d'immatriculation** : Ex: CD-789-GH
- **Couleur** : Ex: Gris

#### **Caractéristiques Techniques**
- **Type de carburant** : Essence, Diesel, Électrique, etc.
- **Transmission** : Manuelle ou Automatique
- **Puissance (CV)** : Ex: 200
- **Nombre de places** : 5
- **Nombre de portes** : 4
- **Kilométrage** : 15000

#### **Informations Commerciales** 💰
- **Prix par jour** : Ex: 40000 (en FCFA)
- **Prix par mois** : Ex: 740000 (en FCFA)
- **Caution** : Ex: 600
- **Kilométrage inclus** : 100

#### **Photos et Vidéos** 📸 ← NOUVEAU
```
URL du média : ../media/vehicules/ma-photo.jpg
                ou
                ../media/vehicules/ma-video.mp4

Type de média : Auto-détection  (recommandé)
                ou Sélectionner : Image / Vidéo
```

**Comment ça marche ?**
- Les fichiers doivent être dans le dossier `/media/vehicules/`
- Entrer le chemin relatif : `../media/vehicules/mon-fichier.jpg`
- Le type est auto-détecté selon l'extension :
  - `.jpg`, `.png`, `.gif` → Image
  - `.mp4`, `.mov`, `.avi` → Vidéo

#### **Description et Détails**
- **Description** : Décrire le véhicule
- **Équipements** : GPS, Climatisation, Caméra, etc. (séparés par virgules)

### Valider
1. Cliquer **"✅ Enregistrer le véhicule"**
2. Message de confirmation ✅
3. Nouveau véhicule apparaît avec sa **photo/vidéo** !

---

## 🎬 Gestion des Photos et Vidéos

### Où Stocker les Fichiers ?
```
d:/Desktop/autre essaie/
└── media/
    └── vehicules/
        ├── kia-picanto blache.png       ✅ Existant
        ├── jetour T2 jaune.png          ✅ Existant
        ├── toyota hilux blue.png        ✅ Existant
        ├── Mercedes cls 63 AMG V8.mp4   ✅ Existant
        ├── bmw_m4.jpg                   ✅ Existant
        └── ma-nouvelle-photo.jpg        ← Ajouter ici
```

### Comment Ajouter une Photo/Vidéo ?

**Option 1 : Via le Formulaire (Recommandé)**
1. Placer le fichier dans `/media/vehicules/`
2. Utiliser le formulaire "Ajouter un Véhicule"
3. Entrer l'URL : `../media/vehicules/mon-fichier.jpg`
4. Sauvegarder

**Option 2 : Modification Manuelle (Pour développeurs)**
- Éditer directement le fichier `gestion.html`
- Section : `let vehicles = [ ... ]`
- Ajouter champ : `media_url: "../media/vehicules/mon-fichier.jpg"`
- Ajouter champ : `mediaType: "image"` ou `"video"`

### Types de Fichiers Acceptés

**Images** 🖼️
- `.jpg` / `.jpeg` → Qualité moyenne, fichiers petits
- `.png` → Transparence possible, qualité bonne
- `.gif` → Animations simples
- `.webp` → Dernière génération, très compressé

**Vidéos** 🎬
- `.mp4` → Format standard, compatible partout
- `.mov` → Format Apple (compatible)
- `.avi` → Format ancien (moins recommandé)
- `.mkv` → Haute qualité (peut être lent)

### Recommandations

**Pour les Photos** 📸
- Dimension : 800x600 pixels minimum
- Format : JPG (pour petits fichiers) ou PNG (pour qualité)
- Taille : < 500 KB si possible
- Contenu : Photo réelle du véhicule

**Pour les Vidéos** 🎥
- Durée : 10-30 secondes (boucle en autoplay)
- Format : MP4 (compatibilité maximale)
- Taille : < 50 MB
- Audio : Pas d'audio (lecture muted automatique)
- Contenu : Touring du véhicule ou présentation

---

## 📊 Affichage des Véhicules

### Section "🚗 Gestion des Véhicules"

Affiche une **GRILLE de véhicules** avec :

```
┌─────────────────────────┐
│   [PHOTO OU VIDÉO]      │  ← Affichée automatiquement
│   ● Disponible          │
├─────────────────────────┤
│ BMW M4 (Coupé • 2023)   │
│ 👥 5 places             │
│ ⚙️ Automatique          │
│ ⛽ Essence              │
│ 💪 510 CV               │
│ 60.000 FCFA/jour        │
│ 📋 Immat: BM-005-AU     │
│ [Modifier] [Réservations] [Supprimer] │
└─────────────────────────┘
```

### Interaction

Chaque carte véhicule propose :

- **✏️ Modifier** → Éditer le véhicule
- **📅 Réservations** → Voir les réservations
- **🗑️ Supprimer** → Supprimer le véhicule

---

## 🔍 Filtrer et Rechercher

### Filtres Disponibles

Dans la section "🚗 Gestion des Véhicules" :

1. **Filtrer par Type** :
   - Citadine, SUV, Utilitaire, Luxe, **Coupé**, etc.

2. **Filtrer par Statut** :
   - Disponible, Loué, En Maintenance

3. **Filtrer par Marque** :
   - Entrer le nom : Kia, Jetour, Toyota, etc.

4. **Rechercher** :
   - Modèle : M4, Hilux, Picanto
   - Plaque : BM-005-AU, KP-001-AU, etc.

---

## ⚠️ Problèmes Courants

### **Problème : La photo ne s'affiche pas**

**Causes possibles :**
1. Fichier inexistant dans `/media/vehicules/`
2. Chemin incorrect dans l'URL
3. Extension non reconnue

**Solutions :**
1. Vérifier que le fichier existe
2. Vérifier le chemin : `../media/vehicules/mon-fichier.jpg`
3. Utiliser une extension standard : `.jpg`, `.png`, `.mp4`

---

### **Problème : La vidéo ne joue pas**

**Causes possibles :**
1. Format non supporté
2. Fichier trop volumineux
3. Chemin incorrect

**Solutions :**
1. Convertir en MP4 (meilleure compatibilité)
2. Réduire la taille : < 50 MB
3. Vérifier le chemin

---

### **Problème : Type "Coupé" ne s'affiche pas**

**Cause :**
- Code ancien sans support "coupe"

**Solution :**
- Assurez-vous d'avoir la version mise à jour de gestion.html ✅

---

## 💡 Conseils Pratiques

### Organisation des Fichiers
- Nommer les fichiers de manière claire : `audi_a4.jpg`, `mercedes_cls.mp4`
- Grouper les fichiers par véhicule
- Utiliser des noms sans espaces (ou remplacer par tirets)

### Optimisation des Images
```
Avant: photo.jpg (5 MB) → Après: photo_optimisee.jpg (300 KB)
```
- Utiliser un outil en ligne : TinyPNG, Compressor.io
- Réduire la résolution si nécessaire

### Gestion des Stocks
- Les 5 véhicules de référence sont des exemples
- Vous pouvez les modifier ou ajouter les vôtres
- Les modifications sont sauvegardées en localStorage

---

## 📱 Vue Mobile

Le design est **responsive** :
- ✅ Adapté aux téléphones
- ✅ Adapté aux tablettes  
- ✅ Adapté aux écrans PC

Les photos/vidéos s'affichent correctement sur tous les appareils.

---

## 🔐 Sécurité

### Accès Limité
- Seul l'administrateur (admin/admin123) peut :
  - Voir la gestion des véhicules
  - Ajouter/modifier/supprimer des véhicules
  - Voir les réservations

### Pas de Risques
- Les photos sont stockées localement
- Les données sont en localStorage (navigateur)
- Aucune donnée n'est envoyée à un serveur

---

## ✅ Checklist Avant de Commencer

- ✅ Vous avez les credentials : admin / admin123
- ✅ Les fichiers photos/vidéos sont prêts
- ✅ Les fichiers sont dans `/media/vehicules/`
- ✅ Vous connaissez les prix en FCFA
- ✅ Vous connaissez les caractéristiques des véhicules

---

## 🎓 Résumé des Étapes

1. **Se connecter** → admin / admin123
2. **Voir les véhicules** → "🚗 Gestion des Véhicules"
3. **Ajouter un nouveau** → "➕ Ajouter un Véhicule"
4. **Entrer l'URL de la photo** → `../media/vehicules/photo.jpg`
5. **Sauvegarder** → "✅ Enregistrer"
6. **Vérifier** → La photo apparaît ! ✅

---

## 📞 Support

En cas de problème :
1. Vérifier les fichiers dans `/media/vehicules/`
2. Vérifier le chemin entré dans l'URL
3. Consulter le dossier "INDEX_DOCUMENTATION.md"
4. Recharger la page (F5)

---

**Date** : 15 janvier 2026  
**Statut** : ✅ Ready to Use
