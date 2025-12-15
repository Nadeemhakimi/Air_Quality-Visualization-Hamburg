import pandas as pd
import matplotlib.pyplot as plt
import os
import re

def merge_csvs(folder="output"):
    """
    Führt alle CSV-Dateien im angegebenen Ordner zusammen,
    klassifiziert Luftqualität nach Grenzwerten und speichert eine zusammengeführte Datei.
    """
    merged_df = pd.DataFrame()

    try:
        for file in os.listdir(folder):
            if file.endswith(".csv"):
                filepath = os.path.join(folder, file)

                try:
                    df = pd.read_csv(filepath, sep=";")

                    # Jahr mit regex aus Dateiname extrahieren
                    year_match = re.search(r'(20\d{2})', file)
                    year = int(year_match.group(1)) if year_match else None
                    df["Jahr"] = year

                    # Jahresmittelwert als Zahl konvertieren
                    df["Jahresmittelwert in µg/m³"] = pd.to_numeric(df["Jahresmittelwert in µg/m³"], errors='coerce')

                    # Schadstoff und Klassifizierung bestimmen
                    pollutant_label = ""
                    if "pm2.5" in file:
                        pollutant_label = "PM2.5"
                        df["Luftqualitaet_Bewertung"] = df["Jahresmittelwert in µg/m³"].apply(
                            lambda x: "gut" if pd.notna(x) and x < 25 else ("schlecht" if pd.notna(x) else "unbekannt")
                        )
                    elif "Feinstaub" in file:
                        pollutant_label = "PM10"
                        df["Luftqualitaet_Bewertung"] = df["Jahresmittelwert in µg/m³"].apply(
                            lambda x: "gut" if pd.notna(x) and x < 40 else ("schlecht" if pd.notna(x) else "unbekannt")
                        )
                    elif "Stickstoffdioxid" in file:
                        pollutant_label = "NO2"
                        df["Luftqualitaet_Bewertung"] = df["Jahresmittelwert in µg/m³"].apply(
                            lambda x: "gut" if pd.notna(x) and x < 40 else ("schlecht" if pd.notna(x) else "unbekannt")
                        )
                    else:
                        df["Luftqualitaet_Bewertung"] = "unbekannt"

                    df["Schadstoff"] = pollutant_label

                    print(f"🔎 Verarbeitet: {file} (Jahr={year}, Schadstoff={pollutant_label})")
                    merged_df = pd.concat([merged_df, df], ignore_index=True)

                except Exception as e:
                    print(f"❌ Fehler beim Verarbeiten von {file}: {e}")

        output_path = os.path.join(folder, "merged_classified.csv")
        merged_df.to_csv(output_path, index=False)
        print(f"✅ Alle CSVs zusammengeführt ({len(merged_df)} Zeilen). Datei gespeichert unter {output_path}.")

        return merged_df

    except Exception as e:
        print(f"❌ Fehler beim Zusammenführen der CSVs: {e}")
        return pd.DataFrame()


def plot_timeseries(df, pollutant):
    """
    Plottet die Jahresmittelwerte für einen Schadstoff in Hamburg als Balkendiagramm.
    """
    try:
        # Filter für Hamburg und gewünschten Schadstoff
        df_hh = df[
            (df['Bundesland / Messnetz'].str.contains("Hamburg", na=False)) &
            (df['Schadstoff'] == pollutant)
        ].copy()

        if df_hh.empty:
            print(f"⚠️ Keine Daten für {pollutant} in Hamburg gefunden.")
            return

        # Jahresmittelwert als Zahl konvertieren und NaNs entfernen
        df_hh['Jahresmittelwert in µg/m³'] = pd.to_numeric(df_hh['Jahresmittelwert in µg/m³'], errors='coerce')
        df_hh = df_hh.dropna(subset=['Jahresmittelwert in µg/m³'])

        if df_hh.empty:
            print(f"⚠️ Keine gültigen Daten für {pollutant} in Hamburg.")
            return

        # Gruppieren nach Jahr und Mittelwert berechnen
        df_grouped = df_hh.groupby('Jahr')['Jahresmittelwert in µg/m³'].mean().reset_index()

        # Ausgabe im Terminal
        print(f"\n🔎 {pollutant} Jahresmittelwerte Hamburg:")
        for _, row in df_grouped.iterrows():
            print(f"- Jahr: {int(row['Jahr'])}, Durchschnitt: {row['Jahresmittelwert in µg/m³']:.1f} µg/m³")

        # Plot erstellen
        plt.figure(figsize=(10, 6))
        bars = plt.bar(df_grouped['Jahr'].astype(str), df_grouped['Jahresmittelwert in µg/m³'], color='steelblue')
        plt.title(f"{pollutant} Jahresmittelwerte in Hamburg", fontsize=14)
        plt.xlabel("Jahr", fontsize=12)
        plt.ylabel("µg/m³", fontsize=12)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        # Werte auf Balken anzeigen
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, height + 0.5, f'{height:.1f}',
                     ha='center', va='bottom', fontsize=10)

        plt.show()

    except Exception as e:
        print(f"❌ Fehler beim Plotten: {e}")
