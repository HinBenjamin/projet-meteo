import os 

# on défini notre configuration
villes = ["Berlin", "Paris", "Lyon"]
start_date =  "2021-01-01"
end_date =  "2021-12-31"

# on défini l'url du conteneur où se situe la base de données 
db_url = os.getenv("DB_URL", "postgresql+psycopg://postgres@127.0.0.1:5432/postgres")

