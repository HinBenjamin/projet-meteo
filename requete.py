from sqlalchemy import create_engine
import pandas as pd

    
# on crée la connexion avec la base de donneés    
connexion = create_engine("postgresql+psycopg://postgres@127.0.0.1:5432/postgres")

# on crée la requête
request = "SELECT ville, MAX(temperature_2m) AS T_max, AVG(temperature_2m) FROM temperatures GROUP BY ville  ORDER BY AVG(temperature_2m)"
    
# on stocke le résulata
res = pd.read_sql(request, connexion)
    

# on affiche le résultat
print(res)
