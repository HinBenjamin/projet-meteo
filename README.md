# Projet météo : un pipeline ETL en Python

Ce projet récupère les températures horaires de Berlin pour l'année 2021, les met en tableau, les charge dans une base SQLite et les interroge en SQL.

## Source des données

[API d'archive d'Open-Meteo](https://open-meteo.com/) (réanalyse ERA5), sans clé d'accès. Les heures sont en GMT et les températures en °C.

## Chemin des données

```
API Open-Meteo
     │  extract.py     appelle l'API et enregistre la réponse brute
     ▼
data/meteo.json
     │  transform.py   met les données en tableau
     ▼
data/meteo.csv
     │  load.py        charge le tableau dans la table "temperatures"
     ▼
data/meteo.db
     │  requete.py     interroge la base en SQL
     ▼
résultat
```

## Lancer le projet

Il faut Python 3. Depuis la racine du projet :

```bash
python3 -m pip install requests pandas
mkdir -p data
python3 extract.py
python3 transform.py
python3 load.py
python3 requete.py
```

Le dossier `data/` n'est pas versionné : les scripts recréent son contenu.

## Résultat

`requete.py` donne l'heure la plus chaude de 2021 à Berlin : **34,6 °C le 19 juin à 12 h GMT**.

## Limites et suite prévue

- Une seule ville et une seule année, écrites dans le code.
- Pas encore de gestion des erreurs de l'API.
- Pas encore de contrôle de qualité des données (valeurs manquantes, doublons).
- Pas encore d'automatisation.
