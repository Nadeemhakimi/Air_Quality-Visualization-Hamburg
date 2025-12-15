import pandas as pd

def load_weather_data():
    # Lade deine CSV-Dateien
    df1 = pd.read_csv("output/Meteostat2014-2023.csv")
    df2 = pd.read_csv("output/Meteostat2024.csv")

    # Verbinde beide DataFrames
    df = pd.concat([df1, df2], ignore_index=True)
    print("✅ Wetterdaten geladen:", df.shape)

    # Konvertiere Datum
    df['date'] = pd.to_datetime(df['date'])

    # Extrahiere Jahr für den Merge mit deinen Luftqualitätsdaten
    df['Jahr'] = df['date'].dt.year

    # Aggregiere auf Jahresbasis (Durchschnittswerte)
    df_yearly = df.groupby('Jahr').agg({
        'tavg': 'mean',
        'tmin': 'mean',
        'tmax': 'mean',
        'prcp': 'sum',
        'snow': 'sum',
        'wspd': 'mean',
        'wpgt': 'mean',
        'pres': 'mean',
        'tsun': 'sum'
    }).reset_index()

    print("✅ Wetterdaten aggregiert auf Jahresbasis:")
    print(df_yearly.head())

    return df_yearly

if __name__ == "__main__":
    load_weather_data()
