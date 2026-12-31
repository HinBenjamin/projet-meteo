# importation des biblithèques 
import requests
import json
import sys 
from config import villes, start_date, end_date

# on colle l'url de géolocalisation des villes 
url_geo = "https://geocoding-api.open-meteo.com/v1/search"


# on associe à l'url à une variable 
url = "https://archive-api.open-meteo.com/v1/era5" 

# on fait unr boucle pour étudier plusieurs villes 
for ville in villes : 
    
    try : 
        reponse_geo = requests.get(url_geo, params={"name" : ville, "count" :  1}, timeout = 30)
        reponse_geo.raise_for_status()
        
    except requests.exceptions.RequestException as erreur : 
        print(f"Problème réseau : {erreur}")
        sys.exit(1)
       
    # on réccupère les données d'appel api  
    geo = reponse_geo.json()
    
    if "results" not in geo : 
        print(f"Ville introuvable : {ville}")
        sys.exit(1)
        
        
    # on crée alors deux objets pour les coordonnées des villes
    latitude = geo["results"][0]["latitude"]
    longitude = geo["results"][0]["longitude"]
    

    # on branche les variables 
    parameter = {
        "latitude" : latitude,
        "longitude" : longitude,
        "start_date" : start_date,
        "end_date" : end_date,
        "hourly" : "temperature_2m"
    }

    try :
        # on fait un appel à ce même objet
        respond = requests.get(url, params=parameter, timeout = 30)
        respond.raise_for_status()
    except requests.exceptions.RequestException as erreur : 
        print(f"Problème réseau : {erreur}")
        sys.exit(1)

    # on affiche cette réponse 
    print(respond.status_code)



    # on extrait nos données et les associe à un objet
    data = respond.json()

    # on ouvre les données et on les verse dans un fichier 
    with open(f"data/meteo_{ville}.json", mode = "w") as weather : 
        json.dump(data, weather)