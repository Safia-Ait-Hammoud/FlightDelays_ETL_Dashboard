import pandas as pd


def load_data():
    airlines = pd.read_csv('data/raw/airlines.csv')       
    airports = pd.read_csv('data/raw/airports.csv')        
    flights = pd.read_csv('data/raw/flights.csv', low_memory=False)   
    return airlines, airports, flights


