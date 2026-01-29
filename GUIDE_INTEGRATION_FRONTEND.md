# 🔌 Guide d'Intégration Frontend-Backend

## 📌 Vue d'ensemble

Ce guide explique comment intégrer l'API Flask dans vos pages HTML.

---

## 🎯 Étapes d'Intégration

### Étape 1: Charger les scripts API

Ajouter dans chaque fichier HTML, avant le `</body>`:

```html
<!-- Charger l'API helper -->
<script src="../static/js/api.js"></script>

<!-- Votre script personnalisé -->
<script>
    // Votre code ici
</script>
```

### Étape 2: Utiliser l'API

La variable globale `api` est disponible partout.

---

## 📝 Exemples Pratiques

### 1. Afficher tous les véhicules (index.html)

```html
<div id="vehicles-container"></div>

<script src="../static/js/api.js"></script>
<script>
    document.addEventListener('DOMContentLoaded', async () => {
        try {
            const data = await api.getVehicles();
            const container = document.getElementById('vehicles-container');
            
            data.vehicles.forEach(vehicle => {
                const html = `
                    <div class="vehicle-card">
                        <h3>${vehicle.brand} ${vehicle.model}</h3>
                        <p>${vehicle.description}</p>
                        <p>Prix: ${vehicle.price_per_day} FCFA/jour</p>
                        ${vehicle.image_url ? `<img src="${vehicle.image_url}" alt="${vehicle.brand}">` : ''}
                        ${vehicle.video_url ? `<video src="${vehicle.video_url}" controls></video>` : ''}
                    </div>
                `;
                container.innerHTML += html;
            });
        } catch (error) {
            showNotification('Erreur: ' + error.message, 'error');
        }
    });
</script>
```

### 2. Login Client (login.html)

```html
<form id="login-form">
    <input type="email" id="email" placeholder="Email" required>
    <input type="password" id="password" placeholder="Mot de passe" required>
    <button type="submit">Se connecter</button>
</form>

<script src="../static/js/api.js"></script>
<script>
    document.getElementById('login-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;
        
        try {
            const response = await api.loginClient(email, password);
            api.saveUser(response.user);
            showNotification('Connexion réussie!', 'success');
            
            // Redirection après 1 seconde
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 1000);
        } catch (error) {
            showNotification('Identifiants invalides', 'error');
        }
    });
</script>
```

### 3. Login Admin (adminlog.html)

```html
<form id="admin-login-form">
    <input type="text" id="username" placeholder="Username" required>
    <input type="password" id="password" placeholder="Mot de passe" required>
    <button type="submit">Connexion Admin</button>
</form>

<script src="../static/js/api.js"></script>
<script>
    document.getElementById('admin-login-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;
        
        try {
            const response = await api.loginAdmin(username, password);
            localStorage.setItem('adminLoggedIn', 'true');
            localStorage.setItem('adminUsername', response.admin.username);
            showNotification('Connexion admin réussie!', 'success');
            
            setTimeout(() => {
                window.location.href = 'gestion.html';
            }, 1000);
        } catch (error) {
            showNotification('Identifiants admin invalides', 'error');
        }
    });
</script>
```

### 4. Gestion des Véhicules (gestion.html)

```html
<div id="vehicles-admin-container"></div>

<h3>Ajouter un véhicule</h3>
<form id="add-vehicle-form">
    <input type="text" id="brand" placeholder="Marque" required>
    <input type="text" id="model" placeholder="Modèle" required>
    <input type="number" id="year" placeholder="Année">
    <input type="number" id="price" placeholder="Prix par jour" required>
    <textarea id="description" placeholder="Description"></textarea>
    <button type="submit">Ajouter Véhicule</button>
</form>

<script src="../static/js/api.js"></script>
<script>
    // Charger les véhicules
    async function loadVehicles() {
        try {
            const data = await api.getVehicles();
            const container = document.getElementById('vehicles-admin-container');
            container.innerHTML = '';
            
            data.vehicles.forEach(vehicle => {
                const html = `
                    <div class="vehicle-admin-card">
                        <h4>${vehicle.brand} ${vehicle.model}</h4>
                        <p>Année: ${vehicle.year || 'N/A'}</p>
                        <p>Prix: ${vehicle.price_per_day} FCFA/jour</p>
                        <p>Statut: ${vehicle.status}</p>
                        <button onclick="deleteVehicle(${vehicle.id})">Supprimer</button>
                        <button onclick="editVehicle(${vehicle.id})">Éditer</button>
                        <input type="file" id="image-${vehicle.id}" accept="image/*">
                        <button onclick="uploadImage(${vehicle.id})">Upload Image</button>
                    </div>
                `;
                container.innerHTML += html;
            });
        } catch (error) {
            showNotification('Erreur: ' + error.message, 'error');
        }
    }
    
    // Ajouter un véhicule
    document.getElementById('add-vehicle-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const vehicleData = {
            brand: document.getElementById('brand').value,
            model: document.getElementById('model').value,
            year: parseInt(document.getElementById('year').value) || null,
            price_per_day: parseFloat(document.getElementById('price').value),
            description: document.getElementById('description').value,
            status: 'available'
        };
        
        try {
            const response = await api.createVehicle(vehicleData);
            showNotification('Véhicule créé!', 'success');
            document.getElementById('add-vehicle-form').reset();
            loadVehicles();
        } catch (error) {
            showNotification('Erreur: ' + error.message, 'error');
        }
    });
    
    // Supprimer un véhicule
    async function deleteVehicle(vehicleId) {
        if (confirm('Êtes-vous sûr?')) {
            try {
                await api.deleteVehicle(vehicleId);
                showNotification('Véhicule supprimé!', 'success');
                loadVehicles();
            } catch (error) {
                showNotification('Erreur: ' + error.message, 'error');
            }
        }
    }
    
    // Uploader une image
    async function uploadImage(vehicleId) {
        const fileInput = document.getElementById(`image-${vehicleId}`);
        const file = fileInput.files[0];
        
        if (!file) {
            showNotification('Sélectionnez un fichier', 'error');
            return;
        }
        
        try {
            const response = await api.uploadImage(vehicleId, file);
            showNotification('Image uploadée!', 'success');
            loadVehicles();
        } catch (error) {
            showNotification('Erreur: ' + error.message, 'error');
        }
    }
    
    // Charger au démarrage
    document.addEventListener('DOMContentLoaded', loadVehicles);
</script>
```

### 5. Réservations Client (mes-locations.html)

```html
<div id="reservations-container"></div>

<script src="../static/js/api.js"></script>
<script>
    document.addEventListener('DOMContentLoaded', async () => {
        const user = api.getUser();
        
        if (!user) {
            window.location.href = 'login.html';
            return;
        }
        
        try {
            const data = await api.getUserReservations(user.id);
            const container = document.getElementById('reservations-container');
            
            if (data.reservations.length === 0) {
                container.innerHTML = '<p>Aucune réservation</p>';
                return;
            }
            
            data.reservations.forEach(reservation => {
                const html = `
                    <div class="reservation-card">
                        <h4>${reservation.vehicle_info}</h4>
                        <p>Du: ${new Date(reservation.start_date).toLocaleDateString()}</p>
                        <p>Au: ${new Date(reservation.end_date).toLocaleDateString()}</p>
                        <p>Coût: ${reservation.total_cost} FCFA</p>
                        <p>Statut: ${reservation.status}</p>
                    </div>
                `;
                container.innerHTML += html;
            });
        } catch (error) {
            showNotification('Erreur: ' + error.message, 'error');
        }
    });
</script>
```

### 6. Navigation avec Authentification

```html
<!-- Dans la navbar de toutes les pages -->
<nav>
    <a href="index.html">Accueil</a>
    <div id="nav-auth"></div>
</nav>

<script src="../static/js/api.js"></script>
<script>
    function updateNavigation() {
        const navAuth = document.getElementById('nav-auth');
        
        if (api.isAdmin()) {
            navAuth.innerHTML = `
                <span>Admin</span>
                <a href="gestion.html">Gestion</a>
                <button onclick="logout()">Déconnexion</button>
            `;
        } else if (api.isLoggedIn()) {
            const user = api.getUser();
            navAuth.innerHTML = `
                <span>${user.name}</span>
                <a href="mes-locations.html">Mes locations</a>
                <button onclick="logout()">Déconnexion</button>
            `;
        } else {
            navAuth.innerHTML = `
                <a href="login.html">Se connecter</a>
                <a href="adminlog.html" style="color: red;">Admin</a>
            `;
        }
    }
    
    function logout() {
        api.logout();
        showNotification('Déconnexion réussie', 'success');
        setTimeout(() => {
            window.location.href = 'index.html';
        }, 1000);
    }
    
    document.addEventListener('DOMContentLoaded', updateNavigation);
</script>
```

---

## 🚨 Gestion des Erreurs

### Try-Catch Pattern

```javascript
try {
    const response = await api.someMethod();
    // Succès
} catch (error) {
    // Erreur
    showNotification('Erreur: ' + error.message, 'error');
}
```

### Afficher les Notifications

```javascript
// Info
showNotification('Message informatif', 'info');

// Succès
showNotification('Opération réussie', 'success');

// Erreur
showNotification('Une erreur s\'est produite', 'error');
```

---

## 🔒 Vérification de Sécurité

```javascript
// Vérifier si l'utilisateur est connecté
if (!api.isLoggedIn()) {
    window.location.href = 'login.html';
    return;
}

// Vérifier si c'est un admin
if (!api.isAdmin()) {
    window.location.href = 'index.html';
    return;
}

// Récupérer les données de l'utilisateur
const user = api.getUser();
console.log(user.name, user.email);
```

---

## 📚 Référence Complète des Méthodes

### Authentification
```javascript
api.loginClient(email, password)
api.registerClient(name, email, password, phone)
api.loginAdmin(username, password)
api.logout()
api.isLoggedIn()
api.isAdmin()
api.getUser()
api.saveUser(user)
```

### Véhicules
```javascript
api.getVehicles()
api.getVehicle(vehicleId)
api.createVehicle(vehicleData)
api.updateVehicle(vehicleId, vehicleData)
api.deleteVehicle(vehicleId)
```

### Médias
```javascript
api.uploadImage(vehicleId, file)
api.uploadVideo(vehicleId, file)
api.getImageUrl(vehicleId)
api.getVideoUrl(vehicleId)
```

### Réservations
```javascript
api.createReservation(reservationData)
api.getUserReservations(userId)
api.getAllReservations()
api.updateReservation(reservationId, reservationData)
api.deleteReservation(reservationId)
```

---

## 🧪 Test depuis la Console du Navigateur

```javascript
// Récupérer tous les véhicules
api.getVehicles().then(data => console.log(data));

// Tester un login
api.loginClient('marie.martin@email.com', 'marie2024').then(r => console.log(r));

// Créer un véhicule
api.createVehicle({
    brand: 'Toyota',
    model: 'Camry',
    price_per_day: 35000
}).then(r => console.log(r));

// Créer une réservation
api.createReservation({
    user_id: 1,
    vehicle_id: 1,
    start_date: '2026-01-25T09:00:00',
    end_date: '2026-01-28T18:00:00'
}).then(r => console.log(r));
```

---

## 📊 Bonnes Pratiques

### ✅ À FAIRE
- Toujours utiliser try-catch pour les appels API
- Afficher une notification utilisateur après chaque action
- Vérifier l'authentification avant d'afficher du contenu sensible
- Utiliser `api.getUser()` pour accéder aux données utilisateur
- Valider les données avant de les envoyer

### ❌ À NE PAS FAIRE
- Stocker les mots de passe en localStorage
- Faire des appels API sans gérer les erreurs
- Faire confiance au frontend pour la sécurité
- Afficher les erreurs techniques directement
- Laisser le debug mode en production

---

**✅ Frontend Intégré à l'API!**

*Dernière mise à jour: 22 Janvier 2026*
