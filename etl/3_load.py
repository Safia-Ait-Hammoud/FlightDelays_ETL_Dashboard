
def save_data(df, name):
    df.to_csv(f'data/processed/{name}.csv', index=False)
    print(f"Données sauvegardées dans data/processed/{name}.csv")

