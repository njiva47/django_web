# Projet Django — Blog & Store (Prototype pédagogique)

Ce projet est un prototype réalisé dans le cadre d'un exercice d'apprentissage Django. Il comprend deux applications :

- **blog** : gestion simple d'articles
- **store** : gestion de catégories, produits et commandes (avec relations `ForeignKey` et `ManyToMany` via un modèle intermédiaire)

## Prérequis

- Python 3.10+ installé
- pip installé

## Installation

### 1. Cloner ou récupérer le projet

```cmd
cd chemin\vers\mon_projet
```

### 2. Créer et activer un environnement virtuel

```cmd
python -m venv venv
venv\Scripts\activate
```

Ton invite de commande doit afficher `(venv)` devant le chemin.

### 3. Installer les dépendances

```cmd
pip install django
```

### 4. Appliquer les migrations

```cmd
python manage.py makemigrations
python manage.py migrate
```

### 5. Créer un superutilisateur (optionnel, pour accéder à l'admin)

```cmd
python manage.py createsuperuser
```

### 6. Peupler la base de données avec des données de test

```cmd
python manage.py peupler
```

Cette commande crée automatiquement :
- 2 articles de blog
- 2 catégories de produits (Électronique, Vêtements)
- 3 produits
- 1 utilisateur de test (`testuser` / `test1234`)

### 7. Lancer le serveur

```cmd
python manage.py runserver
```

## Utilisation

Une fois le serveur lancé, ouvre ton navigateur sur les adresses suivantes :

| Page | URL |
|---|---|
| Accueil | http://127.0.0.1:8000/ |
| Liste des articles (blog) | http://127.0.0.1:8000/blog/articles/ |
| Liste des produits (store) | http://127.0.0.1:8000/store/produits/ |
| Produits par catégorie | http://127.0.0.1:8000/store/categorie/<id>/ |
| Administration Django | http://127.0.0.1:8000/admin/ |

La page d'accueil contient des liens directs vers le blog et le store.

## Structure du projet

```
mon_projet/
├── config/              # Configuration du projet (settings, urls principales)
├── blog/                # App blog
│   ├── models.py        # Modèle Article
│   ├── views.py         # Vue liste_articles
│   ├── urls.py
│   └── management/
│       └── commands/
│           └── peupler.py   # Commande pour peupler la base
├── store/               # App store
│   ├── models.py        # Modèles Categorie, Produit, Commande, LigneCommande
│   ├── views.py         # Vues liste_produits, produits_par_categorie
│   └── urls.py
├── templates/
│   ├── accueil.html
│   ├── blog/
│   │   └── liste_articles.html
│   └── store/
│       └── liste_produits.html
└── manage.py
```

## Modèle de données — Store

- **Categorie** → **Produit** : relation un-à-plusieurs (`ForeignKey`)
- **Commande** ↔ **Produit** : relation plusieurs-à-plusieurs via le modèle intermédiaire `LigneCommande` (permet de stocker la quantité commandée)

## Dépannage rapide

| Erreur | Cause probable |
|---|---|
| `ModuleNotFoundError: No module named 'blog.urls'` | Le fichier `urls.py` n'existe pas dans l'app concernée |
| `AttributeError: module 'blog.views' has no attribute '...'` | La fonction n'a pas été ajoutée dans `views.py` |
| `Page not found (404)` sur `/` | Aucune vue n'est définie pour le chemin racine |
| `TemplateDoesNotExist` | Vérifier que `TEMPLATES.DIRS` pointe bien vers `BASE_DIR / 'templates'` dans `settings.py` |
| `no such table` | Les migrations n'ont pas été appliquées (`python manage.py migrate`) |

## Pour aller plus loin

- Ajouter des vues détail (article unique, produit unique)
- Créer une vue et un template pour les commandes
- Ajouter la pagination sur les listes
- Styliser avec du CSS ou un framework front-end
