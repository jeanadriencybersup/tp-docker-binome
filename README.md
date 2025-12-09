# TP Docker - Architecture Micro-services Sécurisée

## 👥 Auteurs (Binôme)
* Membre 1
* Membre 2

## 📋 Description du Projet
Ce projet déploie une architecture micro-services complète pour une API de gestion de visites. L'infrastructure est entièrement conteneurisée avec Docker et orchestrée via Docker Compose.

L'architecture respecte les principes de séparation des responsabilités et de sécurité (isolation réseau, moindre privilège).

## 🚀 Démarrage Rapide

### Prérequis
* Docker & Docker Compose installés.

### Lancement
Pour construire les images et lancer l'infrastructure :
```bash
docker compose up -d --build
```

### Vérification
* **API via Proxy :** `http://localhost:8080`
* **Monitoring :** `docker compose logs -f monitor`

---

## 🏗️ Architecture Technique

L'application est divisée en 4 services distincts :

1.  **Reverse Proxy (NGINX)** : Point d'entrée unique (Port 8080). Il redirige le trafic vers l'API.
2.  **API (Python Flask)** : Traite les requêtes et communique avec la base de données.
3.  **Base de Données (PostgreSQL)** : Stocke l'historique des visites.
4.  **Monitoring (Bash)** : Analyse les logs de l'API en temps réel.

### 🔒 Sécurité & Réseaux
Nous avons mis en place une **segmentation réseau stricte** :

* **Réseau Frontend** : Relie uniquement NGINX et l'API.
* **Réseau Backend** : Relie uniquement l'API et la Base de Données.
* **Sécurité** : Le Reverse Proxy ne peut PAS communiquer avec la Base de Données.

### 💾 Gestion des Données (Volumes)
* `db_data` : Volume nommé pour persister les données de PostgreSQL (survie au redémarrage).
* `./logs` : Volume bind mount partagé entre l'API (écriture) et le Monitoring (lecture).

---

## 🛠️ Justification des Choix Techniques

### 1. Images de base : Alpine Linux
Nous avons systématiquement utilisé les versions **Alpine** (Python, Nginx, Postgres).
* **Pourquoi ?** Pour réduire drastiquement la taille des images (moins de 100Mo pour l'API) et réduire la surface d'attaque (moins de paquets inutiles installés).

### 2. Sécurité du Conteneur API
Conformément aux bonnes pratiques :
* **Utilisateur non-root** : Création d'un `appuser` dédié pour ne pas lancer le processus en root.
* **Read-Only** : Le conteneur tourne en lecture seule (`read_only: true`), sauf pour le dossier `/app/logs`.

### 3. Monitoring "Sidecar"
Le service de monitoring est découplé de l'application. Il utilise un volume partagé pour lire les logs sans interférer avec les performances de l'API.

---

## 🧪 Tests effectués
* ✅ Connexion DB réussie (Retour JSON `db_status: Connectée`).
* ✅ Isolation réseau vérifiée (NGINX ne ping pas la DB).
* ✅ Persistance des données vérifiée après redémarrage.
