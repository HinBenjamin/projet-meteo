# importation des biblithèques 
import requests
import json
import sys 

# on associe à l'url à une variable 
url = "https://archive-api.open-meteo.com/v1/era5?latitude=52.52&longitude=13.41&start_date=2021-01-01&end_date=2021-12-31&hourly=temperature_2m" 



# on fait un appel à ce même objet
respond = requests.get(url)

# on affiche cette réponse 
print(respond.status_code)

# on affiche un message d'erreur
if respond.status_code != 200 : 
    print(f"Erreur {respond.status_code} : vérifie l'url")
    sys.exit(1)

# on extrait nos données et les associe à un objet
data = respond.json()

# on ouvre les données et on les verse dans un fichier 
with open("data/meteo.json", mode = "w") as weather : 
    json.dump(data, weather)