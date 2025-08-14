import pandas as pd


def load_data():
    airlines = pd.read_csv('data/raw/airlines.csv')       # Nombre de lignes : 14 /  Nombre de colonnes : 2
    airports = pd.read_csv('data/raw/airports.csv')        # Nombre de lignes : 322 /  Nombre de colonnes : 7
    flights = pd.read_csv('data/raw/flights.csv', low_memory=False)   # Nombre de lignes : 5819079 /  Nombre de colonnes : 31
    return airlines, airports, flights


