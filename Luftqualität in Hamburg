import os
import pandas as pd
from analysis import merge_csvs, plot_timeseries
from ml_model import run_randomforest
from weather import load_weather_data

def main():
    os.makedirs("output", exist_ok=True)

    merged_df = merge_csvs()

    if merged_df is not None and not merged_df.empty:
        print("✅ Zusammengeführte Daten erfolgreich geladen:")
        print(merged_df.head(10))

        print("🔍 Verfügbare Spalten:", merged_df.columns.tolist())

        # 🔹 Wetterdaten laden
        weather_df = load_weather_data()
        merged_df = pd.merge(merged_df, weather_df, on='Jahr', how='left')
        print("✅ Wetterdaten erfolgreich gemerged. Neue Spalten:")
        print(merged_df.columns)

        # 🔹 Verkehrsdaten laden
        traffic_df = pd.read_csv("output/Verkehrsentwicklung_CSV.csv", sep=";", encoding="utf-8")
        traffic_df.columns = traffic_df.columns.str.strip()
        traffic_df['Jahr'] = traffic_df['Jahr'].str.extract(r'(\d{4})').astype(int)

        # Robust cast für BAB DTV
        traffic_df['BAB DTV in Kfz/24h'] = traffic_df['BAB DTV in Kfz/24h'].astype(str).str.replace('.', '',
                                                                                                    regex=False)
        traffic_df['Verkehrsdichte'] = traffic_df['BAB DTV in Kfz/24h'].astype(int)

        traffic_df = traffic_df[['Jahr', 'Verkehrsdichte']]
        merged_df = pd.merge(merged_df, traffic_df, on='Jahr', how='left')
        print("✅ Verkehrsdaten erfolgreich gemerged. Neue Spalten:")
        print(merged_df.columns)

        # 🔹 Zeitreihenplots
        for pollutant in ["PM10", "PM2.5", "NO2"]:
            if pollutant in merged_df["Schadstoff"].unique():
                plot_timeseries(merged_df, pollutant)
            else:
                print(f"⚠️ {pollutant} nicht in den Daten gefunden.")

        # 🔹 ML Modell + SHAP
        run_randomforest(merged_df)

    else:
        print("⚠️ Keine Daten gefunden oder Merge fehlgeschlagen.")

if __name__ == "__main__":
    main()
