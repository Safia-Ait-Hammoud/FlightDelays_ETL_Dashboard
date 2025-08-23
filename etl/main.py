import pandas as pd 
from extract import load_data
from transform import clean_airlines,clean_airports,clean_flights
from load import save_data

airlines, airports, flights= load_data()

airlines_clean = clean_airlines(airlines)
airports_clean = clean_airports(airports)
flights_clean, cancellation_clean = clean_flights(flights)

save_data(airlines_clean, "airlines_clean")
save_data(airports_clean, "airports_clean")
save_data(flights_clean, "flights_clean")
save_data(cancellation_clean, "cancellation_clean")