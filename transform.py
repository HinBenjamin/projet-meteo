# importation des bibiothèques
import json 
import sys
import pandas as pd 

# on importe les données en mode lecture
with open("data/meteo.json", mode = "r") as fichier : 
    df = json.load(fichier)

# on affiche les clés du data frame
print(df.keys())

# on affiche les 3 premieères heures et les 3 premières témpératures
df = pd.DataFrame(df["hourly"])
print(df.head())

# on regarde si les températures sont manquantes et si oui combien
if df["temperature_2m"].isna().sum() != 0 : 
    print(df["temperature_2m"].isna().sum())
    sys.exit(1)

# on regarder aussi si il y'a des doublons dans les heures
if df["time"].duplicated().sum() != 0 : 
    print(df["time"].duplicated().sum())
    sys.exit(1)
    
# on crée une fichier csv avec la colonne que l'on a extraite
df.to_csv("data/meteo.csv", index=False)