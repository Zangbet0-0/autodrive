# Carte de Navigation AutoDrive

## 🗺️ Flux de Navigation

### 1. **Page Accueil (index.html)**
- Accès à : 
  - ✅ `login.html` (Se connecter)
  - ✅ `adminlog.html` (Accès Admin en rouge)
  - ✅ `mes-locations.html` (Mes locations - visible si connecté)
  - ✅ `insription.html` (via lien d'inscription login.html)

---

### 2. **Authentification Client (login.html)**
- Identifiants de test :
  - Email: `marie.martin@email.com` / Password: `marie2024`
  - Email: `john.doe@email.com` / Password: `johndoe2024`

- Navigation :
  - ✅ Lien vers `index.html` (Retour accueil)
  - ✅ Lien vers `insription.html` (S'inscrire)
  - ✅ Lien vers `adminlog.html` (Accès Admin)

- À la connexion réussie :
  - Redirection vers `index.html`
  - Affichage du lien "Mes locations" dans la nav

---

### 3. **Inscription Client (insription.html)**
- Formulaire en 3 étapes
- Navigation :
  - ✅ Lien vers `login.html` (Déjà inscrit?)
  - ✅ Lien vers `index.html` (Retour accueil)

---

### 4. **Mes Locations (mes-locations.html)**
- ✅ Vérifie l'authentification (localStorage)
- Si non connecté → Redirection vers `login.html`
- Affiche le nom de l'utilisateur connecté
- Navigation :
  - ✅ Lien vers `index.html` (Retour accueil)
  - ✅ Bouton Déconnexion

---

### 5. **Authentification Admin (adminlog.html)**
- **Identifiants obligatoires :**
  - Username: `admin`
  - Password: `admin123`

- Navigation :
  - ✅ Lien vers `index.html` (Retour accueil)

- À la connexion réussie :
  - Sauvegarde de la session (`localStorage.adminLoggedIn = true`)
  - Redirection vers `gestion.html`

---

### 6. **Page Gestion Admin (gestion.html)**
- ✅ Vérifie l'authentification (localStorage)
- Si non connecté → Redirection vers `adminlog.html`
- Affiche le bouton "Déconnexion"
- Navigation :
  - ✅ Lien vers `index.html` (Retour au site)
  - ✅ Bouton Déconnexion (fonction `logoutAdmin()`)

- Vérification de session :
  - Toutes les 30 secondes
  - Si session expirée → Redirection vers `adminlog.html`

---

## 🔐 Système de Sécurité

### Client (localStorage)
```javascript
localStorage.setItem('user', JSON.stringify({
  name: user.name,
  email: user.email,
  phone: user.phone,
  type: 'client',
  loggedIn: true,
  loginTime: new Date().toISOString()
}));
```

### Admin (localStorage)
```javascript
localStorage.setItem('adminLoggedIn', 'true');
localStorage.setItem('adminUsername', username);
localStorage.setItem('loginTime', new Date().getTime());
```

---

## 📊 Schéma de Navigation Complet

```
┌─────────────────┐
│  index.html     │ (Accueil)
│  (PUBLIC)       │
└────────┬────────┘
         │
    ┌────┴──────────────────────────┐
    │                               │
    v                               v
┌─────────────────┐        ┌─────────────────┐
│ login.html      │        │ adminlog.html   │
│ (Client Auth)   │        │ (Admin Auth)    │
└────┬────┬───────┘        └────┬────────────┘
     │    │                     │
     │    v                     v
     │ ┌──────────────┐     ┌──────────────┐
     │ │inscription   │     │gestion.html  │
     │ │.html         │     │ (Admin Panel) │
     │ └──────────────┘     └──────────────┘
     │
     └──────────> mes-locations.html
                 (Client Reservations)
```

---

## ✅ Checklist de Connexion

- [x] Page accueil avec lien de connexion admin
- [x] Page adminlog.html créée avec authentification
- [x] Identifiants admin: `admin` / `admin123`
- [x] Vérification de session sur gestion.html
- [x] Vérification de session sur mes-locations.html
- [x] Navigation bidirectionnelle fonctionnelle
- [x] Boutons de déconnexion actifs
- [x] Gestion des redirections après authentification
- [x] Affichage des noms d'utilisateur
- [x] Support "Se souvenir de moi" pour clients

---

## 🚀 Comment Tester

### Test Admin :
1. Aller à index.html
2. Cliquer sur "Admin" (lien rouge)
3. Entrer : admin / admin123
4. ✅ Vous êtes redirigé vers gestion.html

### Test Client :
1. Aller à index.html
2. Cliquer sur "Se connecter"
3. Entrer un email de test : `marie.martin@email.com` / `marie2024`
4. ✅ Vous êtes redirigé vers index.html
5. Cliquer sur "Mes locations"
6. ✅ Vous voyez vos réservations

---

**Date de création:** 15 Janvier 2026
