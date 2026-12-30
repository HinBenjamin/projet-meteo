# importation des bibiothèques
import json 
import sys
import pandas as pd 

# On rentre une liste de villes
villes = ["Berlin", "Paris", "Lyon"]

# On initialise un tableau 
tableau = []

# On crée une boucle pour crée un fichier csv pour chaque ville 
for ville in villes : 
    
    # on importe les données en mode lecture
    with open(f"data/meteo_{ville}.json", mode = "r") as fichier : 
        data = json.load(fichier)

    # on ne prend en compte que le bloc hourly 
    df = pd.DataFrame(data["hourly"])
    
    # on ajoute au data frame une colonne ville
    df["ville"] = ville
    
    # on regarde si les températures sont manquantes et si oui combien
    if df["temperature_2m"].isna().sum() != 0 : 
        print(f"{ville} : Température manquante")
        sys.exit(1)

    # on regarder aussi si il y'a des doublons dans les heures
    if df["time"].duplicated().sum() != 0 : 
        print(f"{ville} : Doublons détectés")
        sys.exit(1)
        
    # on ajoute df à la liste des tableaux
    tableau.append(df)

# on colle les éléments de tableaux
total = pd.concat(tableau, ignore_index=True)

# on affiche la taille de total 
print(total.shape)

# on enregistre total comme csv sans les index 
with open("data/meteo.csv", mode = "w") as fichier : 
    total.to_csv("data/meteo.csv", index = False)
    