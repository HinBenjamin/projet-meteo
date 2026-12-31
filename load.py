from sqlalchemy import create_engine
import pandas as pd

# on lit le fichier csv
meteo = pd.read_csv("data/meteo.csv")

# on crée une connexion 
connexion = create_engine("postgresql+psycopg://postgres@127.0.0.1:5432/postgres")

# on crée un base de données à partir du csv
meteo.to_sql("temperatures",
            connexion,
            if_exists= "replace", 
            index = False)
            
