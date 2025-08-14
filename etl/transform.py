import pandas as pd 
import numpy as np
import datetime
from extract import load_data
from load import save_data

# Charger les données depuis extract.py
airlines, airports, flights= load_data()


### airlines ### 
airlines["AIRLINE"]= airlines["AIRLINE"].str.strip() # Supprimer les espaces avant et après le texte dans la colonne AIRLINE
print("Données 1 traitées")
### airports ### 
airports= airports.fillna(0)     # remplacer les valeurs NaN par 0
print("Données 2 traitées")
### flights ### 

# Création d’une colonne DATE: Transformer les colonnes 'YEAR', 'MONTH', 'DAY' 
# en une seule colonne DATE au format datetime (YYYY-MM-DD) à l’aide de pd.to_datetime.

flights["DATE"]=pd.to_datetime(flights[['YEAR','MONTH','DAY']])

#  Suppression des colonnes qui ne seront pas utilisées dans l’analyse :
# 'YEAR', 'MONTH', 'DAY', 'DAY_OF_WEEK'

flights.drop (['YEAR','MONTH','DAY','DAY_OF_WEEK'],axis=1,inplace=True)

#  Conversion des colonnes horaires en datetime.time:
#  + Colonnes concernées : 'SCHEDULED_DEPARTURE', 'DEPARTURE_TIME', 'SCHEDULED_ARRIVAL', 'ARRIVAL_TIME'.
#  + Créer une fonction format_heure(hhmm) pour convertir un format numérique HHMM en objet datetime.time.

def format_heure(hhmm):
    if pd.isnull(hhmm):return np.nan
    chaine = "{0:04d}".format(int(hhmm))
    h=int(chaine[0:2])
    m=int(chaine[2:4])
    if not (0 <= h <= 24):return np.nan
    if h==24 : h=0
    heure=datetime.time(h,m)
    return heure

flights['SCHEDULED_DEPARTURE']=flights["SCHEDULED_DEPARTURE"].apply(format_heure)
flights['DEPARTURE_TIME']=flights["DEPARTURE_TIME"].apply(format_heure)
flights['ARRIVAL_TIME']=flights["ARRIVAL_TIME"].apply(format_heure)
flights['SCHEDULED_ARRIVAL']=flights["SCHEDULED_ARRIVAL"].apply(format_heure)

# Suppression des colonnes colonnes qui ne seront pas utilisées dans l’analyse :
# TAXI_OUT','TAXI_IN', 'WHEELS_ON', 'WHEELS_OFF','AIR_SYSTEM_DELAY','SECURITY_DELAY', 'AIRLINE_DELAY', 'LATE_AIRCRAFT_DELAY','WEATHER_DELAY',SCHEDULED_TIME','ELAPSED_TIME','AIR_TIME','DISTANCE'

flights.drop(['TAXI_OUT','TAXI_IN', 'WHEELS_ON', 'WHEELS_OFF','AIR_SYSTEM_DELAY','SECURITY_DELAY', 'AIRLINE_DELAY', 'LATE_AIRCRAFT_DELAY','WEATHER_DELAY','SCHEDULED_TIME','ELAPSED_TIME','AIR_TIME','DISTANCE'],axis = 1, inplace = True)

# + Création d’une colonne STATUS (état du vol)
#  + Déterminer la situation du vol selon :
# "CANCELLED" si CANCELLED == 1
# "DIVERTED" si DIVERTED == 1
# "Delayed" si ARRIVAL_DELAY > 0
# Sinon "On Time"

conditions = [
    flights["CANCELLED"] == 1,
    flights["ARRIVAL_DELAY"]> 0 ,
    flights["DIVERTED"]== 1]
valeurs = ["CANCELLED", "Delayed","DIVERTED"]
flights["STATUS"]= np.select(conditions, valeurs,"On-time")

# Suppression des colonnes CANCELLED et DIVERTED : Ces informations sont déjà résumées dans la colonne STATUS.

flights.drop(['CANCELLED','DIVERTED'],axis=1,inplace=True)	

# + Création d’un DataFrame cancellation : Contient uniquement les vols annulés avec les colonnes : 'AIRLINE', 'FLIGHT_NUMBER', 'CANCELLATION_REASON'.

cancellation = flights[flights["STATUS"] == "CANCELLED"][["AIRLINE", "FLIGHT_NUMBER", "CANCELLATION_REASON"]]

# + Suppression de la colonne CANCELLATION_REASON dans flights : Après avoir extrait les données vers cancellation.

flights.drop("CANCELLATION_REASON",axis=1,inplace=True)	

print("Données 3 traitées")

# + Ajout d’une colonne DESCRIPTION dans cancellation
# Traduire le code de CANCELLATION_REASON en description lisible :
# "A" → "Airline/Carrier"
# "B" → "Weather"
# "C" → "National Air System"
# "D" → "Security"

conditions = [
    cancellation["CANCELLATION_REASON"] == "A",
    cancellation["CANCELLATION_REASON"] == "B",
    cancellation["CANCELLATION_REASON"] == "C",
    cancellation["CANCELLATION_REASON"] == "D"]
valeurs = ["Airline/Carrier", "Weather" ,"National Air System","Security"]
cancellation["DESCRIPTION"]= np.select(conditions, valeurs,"Unknown")

print("nv Données 4  traitées")

# sauvegarder DataFrame
save_data(airlines,"airlines_clean")
save_data(airports,"airports_clean")
save_data(flights,"flights_clean")
save_data(cancellation,"cancellation_clean")
