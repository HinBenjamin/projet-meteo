import pandas as pd
from controles import verify

def test_temp_isna() :
    df = pd.DataFrame({"temperature_2m":  [1, None], "time" : ["12:00", "13:00"]})
    assert verify(df) == "Températures manquantes"
    
    
def test_time_isnotunique() :
    df = pd.DataFrame({"temperature_2m":  [1, 2], "time" : ["12:00", "12:00"]})
    assert verify(df) == "Doublons détectés"
    
    
def test_isgood() :
    df = pd.DataFrame({"temperature_2m":  [1, 2], "time" : ["12:00", "13:00"]})
    assert verify(df) is None