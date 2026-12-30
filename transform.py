# importation des bibiothèques
import json 
import pandas as pd 

# on importe les données en mode lecture
with open("data/meteo.json", mode = "r") as fichier : 
    df = json.load(fichier)

# on affiche les clés du data frame
print(df.keys())

# on affiche les 3 premieères heures et les 3 premières témpératures
df = pd.DataFrame(df["hourly"])
print(df.head())

# on crée une fichier csv avec la colonne que l'on a extraite
df.to_csv("data/meteo.csv", index=False)