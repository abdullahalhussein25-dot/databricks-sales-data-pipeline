# Databricks notebook source
# DBTITLE 1,1 - Rohdaten laden
"""Silver-Schicht: Verkaufsdaten mit pandas bereinigen und als Delta-Tabelle speichern.

Ausführung: Databricks-Notebook mit verfügbarer SparkSession `spark`.
Hinweis: Der Overwrite-Modus ersetzt die Zieltabelle bei jedem Lauf.
"""

import numpy as np
import pandas as pd

SOURCE_CSV = "/Volumes/workspace/default/verkaufsdaten_raw/data_engineering_50_verkaufsdaten.csv"
SILVER_TABLE = "workspace.default.verkaufsdaten_silver"

df = pd.read_csv(SOURCE_CSV)
df_clean = df.copy()
print(f"Rohdatensätze: {len(df)}")

# COMMAND ----------
# DBTITLE 1,2 - Datenqualität und Bereinigung
# Vollständig identische Datensätze entfernen.
df_clean = df_clean.drop_duplicates().copy()

# Fehlende Städtenamen ergänzen und Schreibweise vereinheitlichen.
df_clean["stadt"] = df_clean["stadt"].fillna("Unbekannt").str.strip().str.title()

# Ungültige Mengen wie fehlende Werte behandeln; anschließend Median einsetzen.
df_clean.loc[df_clean["menge"] < 0, "menge"] = np.nan
mengen_median = df_clean["menge"].median()
df_clean["menge"] = df_clean["menge"].fillna(mengen_median)

# Fehlende Einzelpreise wie im ursprünglichen Notebook durch den Median ersetzen.
preis_median = df_clean["einzelpreis_eur"].median()
df_clean["einzelpreis_eur"] = df_clean["einzelpreis_eur"].fillna(preis_median)

# Fehlende Rabatte als 0 % behandeln.
df_clean["rabatt_prozent"] = df_clean["rabatt_prozent"].fillna(0)

# Verkäufe mit unzulässigen Preisen oder Rabatten ausschließen.
df_clean = df_clean.loc[
    (df_clean["einzelpreis_eur"] > 0)
    & df_clean["rabatt_prozent"].between(0, 100)
].copy()

# COMMAND ----------
# DBTITLE 1,3 - Umsatz und Datentypen
# Umsatz nach Abzug des prozentualen Rabatts.
df_clean["umsatz_eur"] = (
    df_clean["menge"]
    * df_clean["einzelpreis_eur"]
    * (1 - df_clean["rabatt_prozent"] / 100)
).round(2)

# Datentypen für die weitere Analyse vorbereiten.
df_clean["datum"] = pd.to_datetime(df_clean["datum"])
# Zusätzliche Integer-Spalte: kompatibel mit der vorhandenen Silver-Tabelle.
df_clean["menge_int"] = df_clean["menge"].astype(int)

print(f"Bereinigte Datensätze: {len(df_clean)}")
print("Verbleibende fehlende Werte je Spalte:")
print(df_clean.isna().sum())

# COMMAND ----------
# DBTITLE 1,4 - Silver als Delta-Tabelle speichern
spark_df = spark.createDataFrame(df_clean)
(
    spark_df.write
    .format("delta")
    .mode("overwrite")
    .saveAsTable(SILVER_TABLE)
)

print(f"In {SILVER_TABLE} gespeicherte Zeilen: {spark.table(SILVER_TABLE).count()}")
