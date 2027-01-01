from sqlalchemy import create_engine
from config import db_url
import pandas as pd

# on lit le fichier csv
meteo = pd.read_csv("data/meteo.csv")

# on crée une connexion 
connexion = create_engine(db_url)

# on crée un base de données à partir du csv
meteo.to_sql("temperatures",
            connexion,
            if_exists= "replace", 
            index = False)
            
