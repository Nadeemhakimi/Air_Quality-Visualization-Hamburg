import requests
import os
import pandas as pd
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

BASE_URL = "https://www.umweltbundesamt.de/daten/luft/luftdaten/jahresbilanzen"

def get_hamburg_stations():
    """
    Liest die Stationscodes für Hamburg aus stations.csv und gibt sie als Liste zurück.
    """
    df = pd.read_csv("stations.csv", sep=";")
    df_hh = df[df["Bundesland / Messnetz"].str.contains("Hamburg")]
    stations = df_hh["Stationscode"].tolist()
    print(f"✅ Gefundene Hamburg-Stationen: {stations}")
    return stations

def download_station_data(station, year, parameters, output_folder="output"):
    """
    Lädt die CSV-Daten für eine Station und ein Jahr mit Retry-Strategie herunter.
    Speichert sie im angegebenen output_folder.
    """
    # Stelle sicher, dass der Output-Ordner existiert
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    params = {
        "jahr": year,
        "bundesland": "Hamburg",
        "station": station,
        "parameter": parameters,
        "format": "csv"
    }

    # Baue eine Session mit Retry-Strategie
    session = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    try:
        response = session.get(BASE_URL, params=params, timeout=10)
        response.encoding = "utf-8"

        if response.status_code == 200 and "Stationscode" not in response.text:
            filename = f"{output_folder}/{station}_{year}.csv"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(response.text)
            print(f"✅ Heruntergeladen: {filename}")
            return filename
        else:
            print(f"⚠️ Keine Daten für {station} {year}")
            return None

    except requests.exceptions.Timeout:
        print(f"❌ Timeout bei {station} {year}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"❌ Fehler bei {station} {year}: {e}")
        return None
