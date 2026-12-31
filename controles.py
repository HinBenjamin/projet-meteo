# on crée un fonction qui regarde s'il y'a des températures qui manquantes ou qui sont en doublons 
def verify(df) : 
    if df["temperature_2m"].isna().sum() != 0 : 
        return "Températures manquantes"
    
    if df["time"].duplicated().sum() != 0 : 
        return "Doublons détectés"
    
    return None
        
    
