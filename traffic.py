import pandas as pd

def load_traffic_data():
    """
    Lädt Verkehrsdaten aus der CSV-Datei im Output-Ordner.
    Erwartet Spalten mit Jahr und Verkehrsdichte-relevanten Features.
    """
    file_path = "output/Verkehrsentwicklung_CSV.csv"

    try:
        print(f"✅ Verkehrsdaten geladen: {file_path}")
        # ➡️ explizit Semikolon als Separator angeben
        df = pd.read_csv(file_path, sep=';', encoding='utf-8')

        # ➡️ Debug: Zeige erste Zeilen
        print(df.head())

        # ➡️ Spalte 'Jahr' bereinigen, falls Sternchen o.Ä. enthalten sind
        df['Jahr'] = df['Jahr'].str.extract(r'(\d{4})').astype(int)

        # ➡️ Beispiel: Nur relevante Spalten behalten
        df = df[['Jahr', 'BAB DTV in Kfz/24h']]
        df.rename(columns={'BAB DTV in Kfz/24h': 'Verkehrsdichte'}, inplace=True)

        # ➡️ Debug: Finales DF anzeigen
        print("✅ Verkehrsdaten vorbereitet:")
        print(df.head())

        return df

    except Exception as e:
        print(f"❌ Fehler beim Laden der Verkehrsdaten: {e}")
        return pd.DataFrame()
