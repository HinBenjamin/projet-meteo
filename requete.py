import sqlite3 
import pandas as pd

# on crée une liste de ville 
villes = ["Berlin", "Paris", "Lyon"]


    
# on crée la connexion avec la base de donneés    
connexion = sqlite3.connect(database="data/meteo.db")

# on crée la requête
request = "SELECT ville, MAX(temperature_2m) AS T_max, AVG(temperature_2m) FROM temperatures GROUP BY ville  ORDER BY AVG(temperature_2m)"
    
# on stocke le résulata
res = pd.read_sql(request, connexion)
    
# on quitte la connexion
connexion.close()

# on affiche le résultat
print(res)
