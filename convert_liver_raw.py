"""Convertit les fichiers bruts UCI (sans en-tête) en D5.csv / D6.csv dans data/raw/liver/.

Placer dans data/raw/liver/ :
  - bupa.data  (UCI Liver Disorders)
  - Indian Liver Patient Dataset (ILPD).csv  (UCI ILPD)   [ou indian_liver_patient.csv de Kaggle]
puis : python convert_liver_raw.py
"""
import pandas as pd

from src import config

D = config.DATA_DIR / "liver"
D5_COLS = ["mcv", "alkphos", "sgpt", "sgot", "gammagt", "drinks", "selector"]
D6_COLS = ["Age", "Gender", "Total_Bilirubin", "Direct_Bilirubin", "Alkaline_Phosphotase",
           "Alamine_Aminotransferase", "Aspartate_Aminotransferase", "Total_Protiens",
           "Albumin", "Albumin_and_Globulin_Ratio", "Dataset"]

bupa = D / "bupa.data"
if bupa.exists():
    pd.read_csv(bupa, header=None, names=D5_COLS).to_csv(D / "D5.csv", index=False)
    print("D5.csv écrit")
else:
    print("bupa.data introuvable")

for name in ["Indian Liver Patient Dataset (ILPD).csv", "ilpd.csv", "indian_liver_patient.csv"]:
    f = D / name
    if f.exists():
        first = f.open().readline()
        df = pd.read_csv(f, header=0 if first.startswith("Age") else None)
        if df.columns.tolist() != D6_COLS:
            df.columns = D6_COLS
        df.to_csv(D / "D6.csv", index=False)
        print(f"D6.csv écrit depuis {name}")
        break
else:
    print("fichier ILPD introuvable")
