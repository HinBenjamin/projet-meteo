# Projet météo : un pipeline ETL en Python

Ce projet récupère les températures horaires de Berlin, Paris et Lyon pour l'année 2021, les rassemble dans un tableau, les charge dans une base SQLite et compare les villes en SQL.

## Sources des données

Deux API d'[Open-Meteo](https://open-meteo.com/), sans clé d'accès :

- **géocodage** : trouve la latitude et la longitude à partir du nom de la ville ;
- **archive météo** (réanalyse ERA5) : donne les températures heure par heure.

Les heures sont en GMT et les températures en °C.

## Chemin des données

```
API de géocodage + API d'archive
     │  extract.py     récupère les données de chaque ville
     ▼
data/meteo_<ville>.json     (réponses brutes, un fichier par ville)
     │  transform.py   ajoute la colonne "ville", contrôle et rassemble
     ▼
data/meteo.csv              (26 280 lignes : time, temperature_2m, ville)
     │  load.py        charge le tableau dans la table "temperatures"
     ▼
data/meteo.db
     │  requete.py     compare les villes en SQL
     ▼
résultat
```

## Contrôles

- `extract.py` s'arrête si une ville est introuvable ou si l'API météo renvoie une erreur.
- `transform.py` s'arrête si une ville a des températures manquantes ou des heures en double.
- `load.py` remplace la table à chaque lancement : le relancer ne crée pas de doublons.

## Lancer le projet

Il faut Python 3. Depuis la racine du projet :

```bash
python3 -m pip install -r requirements.txt
mkdir -p data
python3 extract.py
python3 transform.py
python3 load.py
python3 requete.py
```

Le dossier `data/` n'est pas versionné : les scripts recréent son contenu.

## Résultats pour 2021

| Ville | Heure la plus chaude | Moyenne annuelle |
|---|---|---|
| Berlin | **34,5 °C** | 9,8 °C |
| Paris | 32,1 °C | 11,6 °C |
| Lyon | 32,9 °C | **12,3 °C** |

Berlin a connu l'heure la plus chaude des trois villes, tout en ayant la moyenne annuelle la plus basse.

## Limites et suite prévue

- L'année et la liste des villes sont écrites dans le code (la liste apparaît dans `extract.py` et dans `transform.py`).
- Les coupures réseau ne sont pas gérées.
- Les versions des bibliothèques ne sont pas fixées.
- Pas encore de tests ni d'automatisation.
- Ensuite : PostgreSQL, Docker, puis Airflow.
