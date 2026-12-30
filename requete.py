import sqlite3 
import pandas as pd

connexion = sqlite3.connect(database="data/meteo.db")
request = "SELECT * FROM temperatures ORDER BY temperature_2m DESC LIMIT 1"
res = pd.read_sql(request, connexion)
print(res)

connexion.close()
