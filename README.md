# Projet météo : un pipeline ETL en Python

Ce projet récupère les températures horaires de Berlin, Paris et Lyon pour l'année 2021, les rassemble dans un tableau, les charge dans une base PostgreSQL et compare les villes en SQL.

## Sources des données

Deux API d'[Open-Meteo](https://open-meteo.com/), sans clé d'accès :

- **géocodage** : trouve la latitude et la longitude à partir du nom de la ville ;
- **archive météo** (réanalyse ERA5) : donne les températures heure par heure.

Les heures sont en GMT et les températures en °C.

## Chemin des données

`main.py` enchaîne les quatre scripts dans cet ordre :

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
PostgreSQL, table "temperatures"   (serveur lancé avec Docker)
     │  requete.py     compare les villes en SQL
     ▼
résultat
```

## Contrôles

- `extract.py` s'arrête si une ville est introuvable, si une des deux API renvoie une erreur ou si elle ne répond pas (délai de 30 secondes).
- `transform.py` s'arrête si une ville a des températures manquantes ou des heures en double.
- `load.py` remplace la table à chaque lancement : le relancer ne crée pas de doublons.

## Lancer le projet

Il faut Python 3 et Docker (application démarrée).

### 1. Démarrer PostgreSQL (la première fois)

Saisir un mot de passe de votre choix (rien ne s'affiche pendant la saisie) :

```bash
read -s PGPASSWORD
```

Puis créer le serveur :

```bash
export PGPASSWORD
docker run --name meteo-postgres -e POSTGRES_PASSWORD="$PGPASSWORD" -p 127.0.0.1:5432:5432 -d postgres:17
```

Les fois suivantes, relancer le serveur avec `docker start meteo-postgres`, et dans un nouveau terminal saisir à nouveau le même mot de passe (`read -s PGPASSWORD`, puis `export PGPASSWORD`).

Le mot de passe n'est jamais écrit dans le code : la connexion le lit dans la variable `PGPASSWORD`.

### 2. Lancer le pipeline

Depuis la racine du projet :

```bash
python3 -m pip install -r requirements.txt
mkdir -p data
python3 main.py
```

`main.py` s'arrête au premier script qui échoue. Chaque script peut aussi être lancé seul, dans l'ordre du schéma ci-dessus.

Le dossier `data/` n'est pas versionné : il faut le créer une fois, puis les scripts remplissent son contenu.

## Lancer les tests

Les tests vérifient les contrôles de `controles.py` (températures manquantes, heures en double, données correctes) :

```bash
python3 -m pytest
```

`pytest` s'installe avec `requirements.txt`.

## Configuration

Les villes et les dates se règlent dans `config.py` :

```python
villes = ["Berlin", "Paris", "Lyon"]
start_date = "2021-01-01"
end_date = "2021-12-31"
```

## Résultats pour 2021

| Ville | Heure la plus chaude | Moyenne annuelle |
|---|---|---|
| Berlin | **34,5 °C** | 9,8 °C |
| Paris | 32,1 °C | 11,6 °C |
| Lyon | 32,9 °C | **12,3 °C** |

Berlin a connu l'heure la plus chaude des trois villes, tout en ayant la moyenne annuelle la plus basse.

## Limites et suite prévue

- Pour changer les villes ou les dates, il faut modifier `config.py` : il n'y a pas d'option en ligne de commande.
- Après une erreur réseau, il n'y a pas de nouvel essai automatique.
- Les tests ne couvrent que les contrôles de `controles.py`.
- Pas encore de lancement planifié.
- L'adresse de la base est écrite dans `load.py` et dans `requete.py`.
- Ensuite : mettre le pipeline lui-même dans Docker, puis Airflow.
