"""Maladies du foie : D5 à D7 (responsable : Fedi).

Valeurs "expected" = tableau 2 de l'article : (lignes, positifs, négatifs).
Placer les CSV dans data/raw/liver/ (D5.csv, D6.csv, D7.csv).
D5 et D6 viennent d'UCI (fichiers sans en-tête) : lancer d'abord
    python convert_liver_raw.py
qui crée D5.csv et D6.csv avec les noms de colonnes ci-dessous.
"""


def _d5(df):
    # BUPA : "selector" n'est PAS un diagnostic, juste le découpage train/test des
    # auteurs. Dans le fichier original : 145 lignes à 1 et 200 lignes à 2. L'article
    # annonce 200/145 -> la classe "positive" de l'article = selector == 2.
    df["selector"] = (df["selector"] == 2).astype(int)
    return df


def _d6(df):
    # ILPD : Dataset = 1 (malade du foie, 416) / 2 (non malade, 167).
    # L'article (tableau 2 : « 167/416 ») prend la classe 167 comme positive : ses precision /
    # recall de la famille bagging (0,35 / 0,20) correspondent à la classe « non malade » et pas
    # à la classe « malade » (0,75 / 0,85 chez nous). On suit sa convention pour comparer :
    # 1 = non malade (167), 0 = malade (416). Accuracy et AUC n'en dépendent pas.
    df["Dataset"] = (df["Dataset"] == 2).astype(int)
    return df


def _d7(df):
    # Cancer : Y (310) = positif ; N (140) = classe 0. Chaque patient a un cancer du foie :
    # les colonnes HCC_* / ICC_* ne sont remplies que pour un type de cancer (fuite de données).
    df["Cancer"] = (df["Cancer"].str.strip() == "Y").astype(int)
    return df


DATASETS = {
    "D5": {
        "disease": "liver",
        "name": "Liver Disorders (BUPA)",
        "url": "https://archive.ics.uci.edu/dataset/60/liver+disorders",
        "files": ["D5.csv"],
        "target": "selector",
        "expected": (345, 200, 145),
        # 6 variables : mcv, alkphos, sgpt, sgot, gammagt (tests sanguins), drinks (verres d'alcool/jour)
        "transform": _d5,
    },
    "D6": {
        "disease": "liver",
        "name": "Indian Liver Patient Dataset (ILPD)",
        "url": "https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset",
        "files": ["D6.csv", "indian_liver_patient.csv"],
        "target": "Dataset",
        # 416 malades / 167 sains ; positif = « non malade » comme l'article (voir _d6)
        "expected": (583, 167, 416),
        # 10 variables : Age, Gender (texte), Total_Bilirubin, Direct_Bilirubin,
        # Alkaline_Phosphotase, Alamine_Aminotransferase, Aspartate_Aminotransferase,
        # Total_Protiens, Albumin, Albumin_and_Globulin_Ratio (4 manquants)
        "transform": _d6,
    },
    "D7": {
        "disease": "liver",
        "name": "COVID-19 Effect on Liver Cancer Prediction",
        "url": "https://www.kaggle.com/datasets/fedesoriano/covid19-effect-on-liver-cancer-prediction-dataset",
        "files": ["D7.csv"],
        "target": "Cancer",
        "expected": (450, 310, 140),
        "transform": _d7,
    },
}