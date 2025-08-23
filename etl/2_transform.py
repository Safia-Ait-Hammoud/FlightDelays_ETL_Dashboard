import pandas as pd 
import numpy as np
import datetime
from extract import load_data
from load import save_data

def clean_airlines(airlines: pd.DataFrame) -> pd.DataFrame:
    airlines["AIRLINE"]= airlines["AIRLINE"].str.strip() 
    print("Données 1 traitées")
    return airlines


def clean_airports(airports:pd.DataFrame) -> pd.DataFrame:
    airports= airports.fillna(0)     
    print("Données 2 traitées")
    return airports

def format_date(flights:pd.DataFrame) -> pd.DataFrame:
    flights["DATE"]=pd.to_datetime(flights[['YEAR','MONTH','DAY']])
    flights.drop (['YEAR','MONTH','DAY','DAY_OF_WEEK'],axis=1,inplace=True)
    return flights

def format_heure(hhmm):
    if pd.isnull(hhmm):return np.nan
    chaine = "{0:04d}".format(int(hhmm))
    h=int(chaine[0:2])
    m=int(chaine[2:4])
    if not (0 <= h <= 24):return np.nan
    if h==24 : h=0
    heure=datetime.time(h,m)
    return heure

def clean_flights(flights:pd.DataFrame)-> tuple[pd.DataFrame, pd.DataFrame]:
    flights = format_date(flights)
    
    for colonne in ['SCHEDULED_DEPARTURE','DEPARTURE_TIME','ARRIVAL_TIME','SCHEDULED_ARRIVAL']:
        flights[colonne]=flights[colonne].apply(format_heure)

    flights.drop(['TAXI_OUT','TAXI_IN', 'WHEELS_ON', 'WHEELS_OFF','AIR_SYSTEM_DELAY','SECURITY_DELAY', 'AIRLINE_DELAY', 'LATE_AIRCRAFT_DELAY','WEATHER_DELAY','SCHEDULED_TIME','ELAPSED_TIME','AIR_TIME','DISTANCE'],axis = 1, inplace = True)

    conditions = [
        flights["CANCELLED"] == 1,
        flights["ARRIVAL_DELAY"]> 0 ,
        flights["DIVERTED"]== 1]
    
    valeurs = ["CANCELLED", "Delayed","DIVERTED"]

    flights["STATUS"]= np.select(conditions, valeurs,"On-time")

    flights.drop(['CANCELLED','DIVERTED'],axis=1,inplace=True)	

    cancellation = flights[flights["STATUS"] == "CANCELLED"][["AIRLINE", "FLIGHT_NUMBER", "CANCELLATION_REASON"]]

    flights.drop("CANCELLATION_REASON",axis=1,inplace=True)	

    print("Données 3 traitées")

    conditions = [
        cancellation["CANCELLATION_REASON"] == "A",
        cancellation["CANCELLATION_REASON"] == "B",
        cancellation["CANCELLATION_REASON"] == "C",
        cancellation["CANCELLATION_REASON"] == "D"]
    
    valeurs = ["Airline/Carrier", "Weather" ,"National Air System","Security"]

    cancellation["DESCRIPTION"]= np.select(conditions, valeurs,"Unknown")

    print("nv Données 4  traitées")

    return flights,cancellation


