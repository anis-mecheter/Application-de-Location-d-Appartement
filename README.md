# Application de Location d'Appartement

## Description
Cette application permet aux utilisateurs de saisir leurs informations personnelles pour demander un appartement et de consulter les données existantes depuis une base MySQL.  
L'application est développée avec **Python** et utilise **Tkinter** pour l'interface graphique du bureau et **Kivy** pour la version mobile. Elle utilise **PyMySQL** pour la gestion de la base de données.

---

## Fonctionnalités
- Saisie des informations personnelles : Nom, Prénom, Date de naissance, Email, Numéro de téléphone, NIN, Ville, Commune, Type d'appartement.
- Validation des données saisies (format email, numéro de téléphone, NIN, date de naissance, etc.).
- Enregistrement des données dans une base MySQL.
- Recherche et affichage des utilisateurs selon la ville et la commune.
- Interface graphique interactive avec boutons, spinners et popups (Tkinter pour le bureau, Kivy pour le mobile).

---

## Prérequis
- Python 3.x
- Tkinter (inclus par défaut avec Python)
- Kivy (`pip install kivy`)
- PyMySQL (`pip install pymysql`)
- Une base de données MySQL

---

## Installation
1. Cloner le projet ou télécharger le code.
2. Installer les dépendances :
```bash
pip install kivy pymysql
```
---

## Structure du projet
/DevoirPython
│
├── DesktopApp.py               # Version bureau (Tkinter)
├── MonbileApp.py               # Version mobile (Kivy)
├── location_appartement.sql    # La base de donnees
└── README.md                   # le fichier README
