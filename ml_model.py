import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import shap

def run_randomforest(df):
    print("🔧 Starte Random Forest Klassifikation...")

    # 🔹 Filter Hamburg-Daten
    df_hh = df[df['Bundesland / Messnetz'].str.contains("Hamburg", na=False)].copy()

    # 🔹 Zielvariable: gut=0, schlecht=1
    df_hh['Label'] = df_hh['Luftqualitaet_Bewertung'].apply(
        lambda x: 0 if x == "gut" else (1 if x == "schlecht" else np.nan)
    )
    df_hh.dropna(subset=['Label'], inplace=True)

    # 🔹 Feature Engineering
    df_hh['Jahresmittelwert in µg/m³'] = pd.to_numeric(df_hh['Jahresmittelwert in µg/m³'], errors='coerce')
    df_hh = pd.get_dummies(df_hh, columns=['Schadstoff'], drop_first=True)

    features = ['Jahr', 'Jahresmittelwert in µg/m³', 'tavg', 'tmin', 'tmax', 'prcp', 'snow',
                'wspd', 'wpgt', 'pres', 'tsun', 'Verkehrsdichte'] + \
               [col for col in df_hh.columns if col.startswith('Schadstoff_')]

    X = df_hh[features].copy()
    y = df_hh['Label']

    # 🔧 Konvertiere bool-Spalten zu int
    bool_cols = X.select_dtypes(include=['bool']).columns.tolist()
    if bool_cols:
        print(f"🔧 Konvertiere bool-Spalten zu int: {bool_cols}")
        X.loc[:, bool_cols] = X[bool_cols].astype(int)

    # 🔹 Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 🔹 Modelltraining
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)

    # 🔹 Evaluation
    y_pred = rf_model.predict(X_test)
    print("🔎 Klassifikationsbericht:")
    print(classification_report(y_test, y_pred, target_names=['gut', 'schlecht']))

    # 🔹 Confusion Matrix
    plt.figure(figsize=(6, 5))
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['gut', 'schlecht'], yticklabels=['gut', 'schlecht'])
    plt.title("Confusion Matrix Random Forest Luftqualität")
    plt.xlabel("Vorhergesagt")
    plt.ylabel("Tatsächlich")
    plt.tight_layout()
    plt.show()

    # 🔹 Feature Importance
    importances = pd.Series(rf_model.feature_importances_, index=features).sort_values()
    plt.figure(figsize=(10, 6))
    importances.plot(kind='barh', color='steelblue')
    plt.title("Feature Importance (Random Forest)")
    plt.xlabel("Bedeutung")
    plt.tight_layout()
    plt.show()

    # 🔬 SHAP Analyse
    print("🔬 Starte SHAP-Analyse...")
    explainer = shap.Explainer(rf_model, X_test)
    shap_values = explainer(X_test)
    print(f"🔎 SHAP Explanation shape: {shap_values.shape}")

    # 📊 SHAP Summary Plot (global)
    shap.summary_plot(shap_values, X_test, plot_size=(12, 8), show=False)
    plt.title("Globale SHAP Feature Importance", fontsize=14)
    plt.xlabel("SHAP-Wert (Einfluss auf Vorhersage)", fontsize=12)
    plt.ylabel("Feature", fontsize=12)
    plt.xticks(fontsize=10)
    plt.yticks(fontsize=10)
    plt.tight_layout()
    plt.show()

    # 🔍 SHAP Waterfall Plot (lokal)
    sample_index = 0
    try:
        if isinstance(shap_values, shap.Explanation):
            if len(shap_values.shape) == 3:
                print("🔎 Multioutput detected, plotting for class 0.")
                shap.plots.waterfall(shap_values[sample_index, :, 0], max_display=15, show=False)
            elif len(shap_values.shape) == 2:
                shap.plots.waterfall(shap_values[sample_index], max_display=15, show=False)
            else:
                print("❌ Unerwartete SHAP shape.")

            plt.title("Lokaler SHAP Waterfall Plot (Sample 0)", fontsize=14)
            plt.xticks(fontsize=10)
            plt.yticks(fontsize=10)
            plt.tight_layout()
            plt.show()

        else:
            print(f"❌ Unerwarteter SHAP-Werte-Typ: {type(shap_values)}")

    except Exception as e:
        print(f"❌ Fehler bei SHAP Waterfall Plot: {e}")

    print("✅ Random Forest + SHAP abgeschlossen.")
