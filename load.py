import sqlite3
import pandas as pd

# on lit le fichier csv
meteo = pd.read_csv("data/meteo.csv")

# on crée une connexion 
connexion = sqlite3.connect("data/meteo.db")

# ob 
meteo.to_sql("temperatures",
            connexion,
            if_exists= "replace", 
            index = False)
            
# on ferme la connexion 
connexion.close()