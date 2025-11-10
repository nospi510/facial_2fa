# Système d'Authentification Double Facteur avec Reconnaissance Faciale Biométrique

[![EC2T](https://via.placeholder.com/800x200/0066cc/ffffff?text=Ecole+Centrale+des+Logiciels+Libres+et+de+Telecommunications)]  
**Projet M2 - Intelligence Artificielle Appliquée**  
*Développé dans le cadre du module IA Appliquée, École Centrale des Logiciels Libres et de Télécommunications (ECLT), RTN.sn*  
**Date de rendu : 10/02/22025**  
**Auteur : [Nick Alix SPINO]**  
**Projet choisi : Projet 3 - Système d’authentification double facteur avec reconnaissance faciale biométrique**

## Description

Ce projet implémente un système d'authentification à deux facteurs (2FA) sécurisé basé sur la reconnaissance faciale biométrique, utilisant les technologies **OpenCV**, **face_recognition** et **Flask**. L'application web est conteneurisée avec **Docker** et **docker compose**, exposée sur le **port 5001**.

### Objectif
Mettre en place un système 2FA où l'utilisateur s'authentifie d'abord via un nom d'utilisateur et mot de passe (premier facteur), puis vérifie son identité via une capture en temps réel de son visage (deuxième facteur biométrique). Une fois authentifié, l'utilisateur accède à une page de bienvenue designée.

- **Flux principal** :
  1. Page de login (HTML/Flask).
  2. Vérification des identifiants → Redirection vers page de capture faciale (JS + WebRTC pour caméra réelle).
  3. Capture et envoi de l'image (base64) au serveur → Encodage et comparaison avec une image connue.
  4. Si match, accès à la page de bienvenue (CSS responsive).

Aucune simulation : la reconnaissance est effectuée en live via la caméra de l'appareil (compatible webcams, mobiles). Seuil de tolérance : 0.6 (euclidien).

### Technologies Utilisées
- **Backend** : Flask (Python 3.9+)
- **Biométrie** : OpenCV (capture/prétraitement), face_recognition (encodage/comparaison)
- **Frontend** : HTML, CSS (design responsive), JavaScript (getUserMedia pour caméra)
- **Déploiement** : Docker, docker-compose (port 5001)
- **Dépendances** : Voir `requirements.txt`

## Prérequis
- **Docker** et **docker-compose** installés (version 3.8+).
- Une **webcam** fonctionnelle (intégrée ou externe) pour les tests.
- Un navigateur moderne (Chrome, Firefox, Safari) supportant WebRTC.
- Une image de référence de votre visage : `images/known_face.jpg` (JPEG, frontale, claire ; ~500x500px).

**Notes** :
- Les permissions caméra sont gérées par le navigateur (autorisez l'accès).
- Testé sur Linux/Mac/Windows ; compatible mobile (via navigateur).
- Pas d'HTTPS requis en local ; pour prod, activez-le pour WebRTC.

## Installation

1. **Cloner/Préparer le projet** :
   ```
   git clone [votre-repo]  # Ou créez le dossier manuellement
   cd facial_2fa_project
   ```

2. **Préparer l'image connue** :
   - Prenez une photo réelle de votre visage (frontale, bonne lumière).
   - Placez-la dans `./images/known_face.jpg`.

3. **Build et Lancement avec Docker** :
   ```
   # Build l'image et Lancer en mode détaché
   docker-compose up -d --build

   # Vérifier les logs (optionnel)
   docker-compose logs -f app
   ```

   - Le service sera accessible sur `http://localhost:5001`.
   - Volume monté : `./images` → `/app/images` (pour persistance).



## Utilisation

1. **Accès à l'application** :
   - Ouvrez `http://localhost:5001` dans votre navigateur.
   - Page de login : Saisissez `admin` (username) et `secret` (password) pour la démo.

2. **Authentification 2FA** :
   - Après login réussi → Redirection vers page faciale.
   - Autorisez l'accès à la caméra (pop-up navigateur).
   - Positionnez votre visage dans le cadre vidéo.
   - Cliquez **"Vérifier Visage"** → Capture automatique et envoi au serveur.
     - Succès : Redirection vers `/welcome` (page designée avec carte de bienvenue).
     - Échec : Message d'erreur (ex. "Visage non reconnu") ; réessayez.

3. **Page de Bienvenue** :
   - Interface responsive avec header ECLLT-inspired, carte d'accès autorisé, et lien déconnexion.
   - Pour tester l'échec : Utilisez un autre visage ou bloquez la caméra.

4. **Tests Avancés** :
   - **Multi-appareils** : Testez sur mobile (caméra frontale auto).
   - **Temps réel** : Reconnaissance ~0.5s sur hardware standard.
   - **Sécurité** : Sessions Flask pour état ; étendez pour prod (DB users, hashing mots de passe).

5. **Arrêt** :
   ```
   docker-compose down
   ```
## Structure du Projet

```
facial_2fa_project/
├── app.py                  # Backend Flask (routes, reconnaissance)
├── templates/              # Templates Jinja2
│   ├── login.html          # Formulaire login
│   ├── facial.html         # Page caméra JS
│   └── welcome.html        # Page bienvenue designée
├── static/                 # Assets frontend
│   ├── style.css           # Styles CSS (gradient, responsive)
│   └── script.js           # JS pour capture caméra (getUserMedia, fetch)
├── images/                 # Données biométriques
│   └── known_face.jpg      # Image de référence (fournir manuellement)
├── Dockerfile              # Build image Python + deps système (dlib/cmake)
├── docker-compose.yml      # Orchestration (port 5001, volumes)
└── requirements.txt        # Dépendances Python (Flask, OpenCV, etc.)
```

## Architecture


- **Client** : Browser → JS Caméra → POST /login & /recognize.
- **Serveur** : Flask → face_recognition (OpenCV) → Comparaison vs known.jpg → Sessions.

## Résultats et Tests

- **Succès** : Authentification complète en <2s ; page welcome accessible.
- **Limites** : Sensible à l'éclairage/angle ; un seul user (étendre avec DB).
- **Performances** : Encodage live efficace ; Docker build ~5min (dû à dlib).



## Perspectives d'Amélioration

- Support multi-utilisateurs (SQLite pour encodings).
- Amélioration robustesse (préprocessing OpenCV pour lumière).
- Intégration HTTPS/WSGI pour production.
- Ajout logs/audits.

## Licence

Ce projet est open-source sous licence MIT. Utilisez-le à des fins éducatives ; respectez la RGPD pour la biométrie en prod.
