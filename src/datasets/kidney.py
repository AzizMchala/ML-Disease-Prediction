"""Maladies renales : D12 a D14 (responsable : Rami).

Les valeurs "expected" viennent du tableau 2 de l'article.
La classe positive (malade) doit toujours etre encodee a 1.
"""

import numpy as np
import pandas as pd


def _clean_text(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    for col in df.select_dtypes(include=["object", "string"]).columns:
        values = df[col].astype("string").str.strip()
        values = values.str.replace(r"[\t \u00a0]+", " ", regex=True)
        values = values.replace({"": pd.NA, "?": pd.NA})
        df[col] = values.astype(object)
    return df


def _transform_d12(df: pd.DataFrame) -> pd.DataFrame:
    df = _clean_text(df)

    for col in ("pcv", "wc", "rc"):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "id" in df.columns:
        df = df.drop(columns=["id"])

    df["classification"] = (
        df["classification"].astype("string").str.lower().str.strip()
        .map({"ckd": 1, "notckd": 0})
    )
    if df["classification"].isna().any():
        raise ValueError("D12: classes inconnues dans la colonne classification")
    df["classification"] = df["classification"].astype(int)
    return df


def _transform_d13(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    if set(df["Class"].dropna().unique()) - {0, 1}:
        raise ValueError("D13: valeurs inattendues dans la cible Class")
    df["Class"] = df["Class"].astype(int)
    return df


def _transform_d14(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    # Le fichier Kaggle est trié par classe (45 sains puis 45 malades) et contient
    # l'index d'export "Unnamed: 0". L'article annonce 7 attributs : il a donc gardé
    # cet index, qui révèle la classe (fuite). On le garde sous le nom "row_id" pour
    # reproduire l'article ; le résultat honnête s'obtient avec --drop row_id.
    if "Unnamed: 0" in df.columns:
        df = df.rename(columns={"Unnamed: 0": "row_id"})
    if set(df["target"].dropna().unique()) - {0, 1}:
        raise ValueError("D14: valeurs inattendues dans la cible target")
    df["target"] = df["target"].astype(int)
    return df


DATASETS = {
    "D12": {
        "disease": "kidney",
        "name": "Chronic Kidney Dataset",
        "url": "https://www.kaggle.com/datasets/mansoordaku/ckdisease",
        "files": ["D12.csv", "kidney_disease.csv"],
        "target": "classification",
        "expected": (400, 150, 250),
        "transform": _transform_d12,
    },
    "D13": {
        "disease": "kidney",
        "name": "Chronic Kidney Disease",
        "url": "https://www.kaggle.com/datasets/abhia1999/chronic-kidney-disease",
        "files": ["D13.csv", "new_model.csv"],
        "target": "Class",
        "expected": (400, 250, 150),
        "transform": _transform_d13,
    },
    "D14": {
        "disease": "kidney",
        "name": "Kidney Stone Dataset",
        "url": "https://www.kaggle.com/datasets/harshghadiya/kidneystone",
        "files": ["D14.csv", "kidney_stone.csv", "kidneyStone.csv"],
        "target": "target",
        "expected": (90, 45, 45),
        "transform": _transform_d14,
    },
}
