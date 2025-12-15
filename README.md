# Hamburg Air Quality Analytics (2014–2024)

**University Project – Data Analytics & Machine Learning**

Dieses Projekt analysiert die **Luftqualität in Hamburg** über einen Zeitraum von **2014 bis 2024**.  
Im Fokus stehen die Schadstoffe **PM10**, **PM2.5** und **NO₂**, deren Entwicklung mithilfe von Datenanalyse, Visualisierung und Machine Learning untersucht wird.

Ziel des Projekts ist es, reale Umweltmessdaten systematisch aufzubereiten, mit externen Einflussfaktoren (Wetter, Verkehr) zu kombinieren und die Ergebnisse nachvollziehbar und erklärbar darzustellen.

---

## Motivation & Zielsetzung

Luftverschmutzung stellt ein zentrales gesellschaftliches und gesundheitliches Problem dar.  
Dieses Projekt verfolgt folgende Ziele:

- Analyse der zeitlichen Entwicklung der Luftqualität  
- Klassifikation der Luftqualität anhand gesetzlicher Grenzwerte  
- Untersuchung möglicher Zusammenhänge zwischen Luftqualität, Wetter und Verkehrsaufkommen  
- Anwendung von Machine Learning inklusive Explainable AI (SHAP)

Das Projekt wurde im Rahmen eines universitären Projekts umgesetzt.

---

## Datenquellen

Die Analyse basiert auf mehreren realen Datenquellen.

### Luftqualitätsdaten
- Jahresbilanzen des Umweltbundesamts (UBA)
- Schadstoffe: PM10, PM2.5, NO₂
- Aggregation auf Jahresbasis
- Klassifikation der Luftqualität (gut / schlecht) gemäß EU-Grenzwerten

### Wetterdaten
- Historische Wetterdaten (Meteostat)
- Jahresweise Aggregation u. a. von:
  - Durchschnittstemperatur
  - Niederschlag
  - Windgeschwindigkeit
  - Luftdruck
  - Sonnenscheindauer

### Verkehrsdaten
- Jahresbezogene Verkehrsentwicklung
- Nutzung der durchschnittlichen täglichen Verkehrsmenge (DTV)
- Ableitung einer Kennzahl für Verkehrsdichte

---

## Funktionaler Überblick

Das Projekt bildet einen vollständigen Analyse-Workflow ab:

1. Zusammenführung mehrerer CSV-Dateien mit Luftqualitätsdaten  
2. Automatische Erkennung des Schadstofftyps anhand des Dateinamens  
3. Klassifikation der Luftqualität auf Basis definierter Grenzwerte  
4. Zusammenführung mit Wetter- und Verkehrsdaten auf Jahresebene  
5. Visualisierung der zeitlichen Entwicklung je Schadstoff  
6. Training eines Machine-Learning-Modells zur Klassifikation  
7. Erklärung der Modellergebnisse mittels SHAP (Explainable AI)

---

## Projektstruktur

Ergebnisse & Outputs

Zusammengeführter und klassifizierter Datensatz (merged_classified.csv)

Visualisierungen der Jahresmittelwerte je Schadstoff

Klassifikationsergebnisse (Confusion Matrix, Classification Report)

SHAP-Analysen zur Erklärung der Modellentscheidungen

Eingesetzte Technologien

Python

Pandas

NumPy

Matplotlib

Scikit-learn

SHAP

Meteostat

Akademischer Kontext

Dieses Projekt wurde als Universitätsprojekt umgesetzt und dient der Anwendung von:

Datenanalyse

Feature Engineering

Maschinellem Lernen

Explainable Artificial Intelligence (XAI)

Autor

Nadeem Hakimi
Bachelorstudent Wirtschaftsinformatik
Leuphana Universität Lüneburg


Lizenz

Dieses Projekt dient akademischen Zwecken.
Die verwendeten Datensätze unterliegen den jeweiligen Nutzungsbedingungen der jeweiligen Datenanbieter.
