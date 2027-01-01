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

Il faut Docker (application démarrée).

### 1. Choisir un mot de passe pour la base

Saisir un mot de passe (rien ne s'affiche pendant la saisie) :

```bash
read -s PGPASSWORD
```

Puis le rendre visible par les programmes lancés depuis ce terminal :

```bash
export PGPASSWORD
```

Le mot de passe n'est jamais écrit dans le code. Pour ne pas le saisir à chaque fois avec Docker Compose, on peut créer un fichier `.env` à la racine, contenant `PGPASSWORD=...` (ce fichier est ignoré par Git et par Docker).

### 2. Lancer la base et le pipeline

```bash
docker compose run --rm --build pipeline
```

Compose démarre PostgreSQL, attend qu'il soit prêt, construit l'image du pipeline et l'exécute. La base reste ensuite allumée ; `docker compose down` arrête tout.

Le port 5432 doit être libre sur la machine.

### Variante : lancer le pipeline avec Python, sans image Docker

Il faut Python 3 et le mot de passe dans la variable `PGPASSWORD` (le fichier `.env` n'est pas lu par Python).

```bash
docker compose up -d --wait db
python3 -m pip install -r requirements.txt
mkdir -p data
python3 main.py
```

`main.py` s'arrête au premier script qui échoue. Chaque script peut aussi être lancé seul, dans l'ordre du schéma ci-dessus.

Le dossier `data/` n'est pas versionné : il faut le créer une fois, puis les scripts remplissent son contenu.

## Planifier avec Airflow

Le DAG `dag_meteo` (`dags/meteo_dag.py`) enchaîne `extract`, `transform`, `load` et `requete`, une fois par jour à minuit UTC.

Avec le mot de passe de la base défini comme ci-dessus (`PGPASSWORD` ou `.env`) :

```bash
docker compose up -d --build airflow
```

Compose démarre PostgreSQL et Airflow. L'interface est sur http://127.0.0.1:8080, avec l'utilisateur `admin` et un mot de passe généré au démarrage :

```bash
docker compose exec airflow cat /opt/airflow/simple_auth_manager_passwords.json.generated
```

Dans l'interface, activer `dag_meteo`, puis cliquer sur **Trigger** pour le lancer sans attendre.

Les bibliothèques du pipeline sont installées dans un environnement séparé de celui d'Airflow (`Dockerfile.airflow`). Le mode `standalone` utilisé ici sert à apprendre, pas à la production, et rien ne se lance si l'ordinateur est éteint ou Docker fermé.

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

L'adresse de la base se change avec la variable d'environnement `DB_URL`. Par défaut, c'est PostgreSQL sur la machine locale (`127.0.0.1:5432`).

## Résultats pour 2021

| Ville  | Heure la plus chaude | Moyenne annuelle   |
| ------ | -------------------- | ------------------ |
| Berlin | **34,5 °C**   | 9,8 °C            |
| Paris  | 32,1 °C             | 11,6 °C           |
| Lyon   | 32,9 °C             | **12,3 °C** |

Berlin a connu l'heure la plus chaude des trois villes, tout en ayant la moyenne annuelle la plus basse.

## Limites et suite prévue

- Pour changer les villes ou les dates, il faut modifier `config.py` : il n'y a pas d'option en ligne de commande.
- Après une erreur réseau, il n'y a pas de nouvel essai automatique.
- Les tests ne couvrent que les contrôles de `controles.py`.
- Les dates étant fixes, chaque exécution planifiée recharge les mêmes données.
- Après `docker compose down`, la base repart vide : il faut relancer le pipeline pour la remplir.
- Ensuite : ne charger que les nouvelles données.
