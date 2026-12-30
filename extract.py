# importation des biblithèques 
import requests
import json
import sys 

# on crée une liste de villes
villes = ["Berlin", "Paris", "Lyon"]
url_geo = "https://geocoding-api.open-meteo.com/v1/search"


# crée des variables extraite de l'url pour plus de clareté
start_date =  "2021-01-01"
end_date =  "2021-12-31"

# on associe à l'url à une variable 
url = "https://archive-api.open-meteo.com/v1/era5" 

# on fait unr boucle pour étudier plusieurs villes 
for ville in villes : 
    reponse_geo = requests.get(url_geo, params={"name" : ville, "count" :  1})
    geo = reponse_geo.json()
    if "results" not in geo : 
        print(f"Villes introuvables : {ville}")
        sys.exit(1)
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


    # on fait un appel à ce même objet
    respond = requests.get(url, params=parameter)

    # on affiche cette réponse 
    print(respond.status_code)

    # on affiche un message d'erreur
    if respond.status_code != 200 : 
        print(f"Erreur {respond.status_code} : vérifie l'url")
        sys.exit(1)

    # on extrait nos données et les associe à un objet
    data = respond.json()

    # on ouvre les données et on les verse dans un fichier 
    with open(f"data/meteo_{ville}.json", mode = "w") as weather : 
        json.dump(data, weather)