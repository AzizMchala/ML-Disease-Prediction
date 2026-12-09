"""Peau : D15 et D16 (multiclasse).

D15 = métadonnées HAM10000 (Kaggle kmader/skin-cancer-mnist-ham10000, fichier
HAM10000_metadata.csv, 10015 lignes, 7 diagnostics). D16 = UCI Dermatology (366 lignes,
34 variables, 6 classes).

Valeurs "expected" = tableau 2 de l'article : (lignes, None, None) car multiclasse.
"""
import pandas as pd

DERM_COLS = [
    "erythema", "scaling", "definite_borders", "itching", "koebner_phenomenon",
    "polygonal_papules", "follicular_papules", "oral_mucosal_involvement",
    "knee_and_elbow_involvement", "scalp_involvement", "family_history",
    "melanin_incontinence", "eosinophils_infiltrate", "pnl_infiltrate",
    "fibrosis_papillary_dermis", "exocytosis", "acanthosis", "hyperkeratosis",
    "parakeratosis", "clubbing_rete_ridges", "elongation_rete_ridges",
    "thinning_suprapapillary_epidermis", "spongiform_pustule", "munro_microabcess",
    "focal_hypergranulosis", "disappearance_granular_layer",
    "vacuolisation_damage_basal_layer", "spongiosis", "saw_tooth_appearance_retes",
    "follicular_horn_plug", "perifollicular_parakeratosis",
    "inflammatory_mononuclear_infiltrate", "band_like_infiltrate", "age", "class",
]


def _transform_d15(df: pd.DataFrame) -> pd.DataFrame:
    # Le fichier est trié par diagnostic (25 blocs consécutifs). L'article annonce
    # 6 attributs et 100 % pour presque tous les modèles, ce qu'on ne retrouve qu'avec
    # une variable de position (row_id). On reconstruit donc :
    # row_id, lesion_id, dx_type, age, sex, localization -> dx (6 attributs).
    # Protocole honnête : --drop row_id lesion_id (et dx_type, posé après le diagnostic).
    df = df.copy().reset_index(drop=True)
    df.insert(0, "row_id", range(len(df)))
    return df.drop(columns=["image_id"])


def _read_d16(path) -> pd.DataFrame:
    df = pd.read_csv(path, header=None, names=DERM_COLS, na_values="?")
    return df


def _transform_d16(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if "class" not in df.columns:  # fichier brut sans en-tête
        df.columns = DERM_COLS
    df["age"] = pd.to_numeric(df["age"].replace("?", pd.NA), errors="coerce")
    df["class"] = df["class"].astype(int)
    return df


DATASETS = {
    "D15": {
        "disease": "skin",
        "name": "Skin Cancer MNIST: HAM10000 (métadonnées)",
        "url": "https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000",
        "files": ["D15.csv", "HAM10000_metadata.csv"],
        "target": "dx",
        "expected": (10015, None, None),
        "transform": _transform_d15,
    },
    "D16": {
        "disease": "skin",
        "name": "Dermatology (UCI 33)",
        "url": "https://archive.ics.uci.edu/dataset/33/dermatology",
        "files": ["D16.csv"],
        "target": "class",
        "expected": (366, None, None),
        "transform": _transform_d16,
    },
}
