from sqlalchemy import create_engine
from config import db_url
import pandas as pd

    
# on crée la connexion avec la base de donneés    
connexion = create_engine(db_url)

# on crée la requête
request = "SELECT ville, MAX(temperature_2m) AS T_max, AVG(temperature_2m) FROM temperatures GROUP BY ville  ORDER BY AVG(temperature_2m)"
    
# on stocke le résulata
res = pd.read_sql(request, connexion)
    

# on affiche le résultat
print(res)
