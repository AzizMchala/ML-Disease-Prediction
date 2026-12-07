"""Maladies de la peau : D15 et D16 (responsables : Khalil et Elyesse).

Valeurs "expected" = tableau 2 de l'article : (lignes, None, None) car multiclasses.
Placer les CSV dans data/raw/skin/ (D15.csv / HAM10000_metadata.csv, D16.csv).
"""
import pandas as pd

D16_COLUMNS = [
    "erythema",
    "scaling",
    "definite_borders",
    "itching",
    "koebner_phenomenon",
    "polygonal_papules",
    "follicular_papules",
    "oral_mucosal_involvement",
    "knee_and_elbow_involvement",
    "scalp_involvement",
    "family_history",
    "melanin_incontinence",
    "eosinophils_in_the_infiltrate",
    "pnl_infiltrate",
    "fibrosis_of_the_papillary_dermis",
    "exocytosis",
    "acanthosis",
    "hyperkeratosis",
    "parakeratosis",
    "clubbing_of_the_rete_ridges",
    "elongation_of_the_rete_ridges",
    "thinning_of_the_suprapapillary_epidermis",
    "spongiform_pustule",
    "munro_microabcess",
    "focal_hypergranulosis",
    "disappearance_of_the_granular_layer",
    "vacuolisation_and_damage_of_basal_layer",
    "spongiosis",
    "saw_tooth_appearance_of_retes",
    "follicular_horn_plug",
    "perifollicular_parakeratosis",
    "inflammatory_monoluclear_infiltrate",
    "band_like_infiltrate",
    "age",
    "class",
]


def _transform_d15(df: pd.DataFrame) -> pd.DataFrame:
    # Nettoyage des espaces éventuels sur les colonnes texte ; la cible 'dx'
    # (7 classes : akiec, bcc, bkl, df, mel, nv, vasc) est encodée 0..6 par prepare().
    df = df.copy()
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].where(df[col].isna(), df[col].astype(str).str.strip())
    return df


def _transform_d16(df: pd.DataFrame) -> pd.DataFrame:
    # Si le fichier UCI brut n'a pas d'en-tête, on applique les 35 noms officiels.
    # La colonne 'age' contient 8 valeurs '?' -> converties en NaN puis imputées
    # par la médiane du train dans src/preprocessing.py (sans fuite).
    df = df.copy()
    if list(df.columns) != D16_COLUMNS and len(df.columns) == len(D16_COLUMNS):
        df.columns = D16_COLUMNS
    if "age" in df.columns:
        df["age"] = pd.to_numeric(df["age"], errors="coerce")
    return df


DATASETS = {
    "D15": {
        "disease": "skin",
        "name": "Skin Cancer MNIST: HAM10000 (Metadata)",
        "url": "https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000",
        "files": ["D15.csv", "HAM10000_metadata.csv"],
        "target": "dx",
        "expected": (10015, None, None),
        # 6 variables : lesion_id, image_id, dx_type, age, sex, localization
        # 7 classes : nv (6705), mel (1113), bkl (1099), bcc (514), akiec (327), vasc (142), df (115)
        "transform": _transform_d15,
    },
    "D16": {
        "disease": "skin",
        "name": "Dermatology (UCI)",
        "url": "https://archive.ics.uci.edu/dataset/33/dermatology",
        "files": ["D16.csv", "dermatology.csv"],
        "target": "class",
        "expected": (366, None, None),
        # 34 variables (12 cliniques + 22 histopathologiques) ; 6 classes (1..6)
        # 8 valeurs manquantes '?' dans 'age'
        "transform": _transform_d16,
    },
}
