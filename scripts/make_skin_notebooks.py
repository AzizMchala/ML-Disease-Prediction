"""Génère les notebooks EDA de la peau (D15, D16) sur le modèle des notebooks du cœur."""
import nbformat as nbf
from pathlib import Path

SETUP = """import sys, pathlib
sys.path.insert(0, str(pathlib.Path.cwd().parents[1]))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from src.datasets import load, REGISTRY

DS = '{ds}'
df, target = load(DS)   # vérifie aussi la taille face au tableau 2 de l'article
REGISTRY[DS]['name'], df.shape"""

COMMON = [
    ("md", "## 1. Structure des variables"),
    ("code", "df.head()"),
    ("code", "pd.DataFrame({'dtype': df.dtypes, 'n_unique': df.nunique(), 'n_missing': df.isna().sum()})"),
    ("md", "## 2. Variable cible (multiclasse)"),
    ("code", "counts = df[target].value_counts()\nprint(counts, '\\n', (counts / len(df)).round(3))\ncounts.plot.bar(title=f'{DS} : répartition de {target}'); plt.show()"),
    ("md", "## 3. Valeurs manquantes et doublons"),
    ("code", "print(df.isna().sum()[df.isna().sum() > 0])\nprint(df.duplicated().sum(), 'doublons sur', len(df))"),
]

D15 = [
    ("md", "# CRISP-DM phase 2 : Data Understanding, D15 (HAM10000, métadonnées)\n\nResponsables : Khalil et Elyesse (peau)\n\n"
           "**À surveiller :** l'article annonce 6 attributs et ~100 % d'accuracy sur des métadonnées seules "
           "(âge, sexe, localisation). C'est suspect : la littérature obtient ~75-80 % avec ces variables."),
    ("code", SETUP.format(ds="D15")),
    *COMMON,
    ("md", "## 4. Le fichier est trié par diagnostic : l'ordre des lignes révèle la classe"),
    ("code", "runs = (df[target] != df[target].shift()).sum()\nprint('nombre de blocs consécutifs de même classe :', runs)\n"
             "df.groupby(target)['row_id'].agg(['min', 'max', 'count'])"),
    ("md", "Chaque diagnostic occupe une plage continue de `row_id` : un arbre de décision sur `row_id` seul "
           "retrouve la classe. `lesion_id` (identifiant de lésion, plusieurs images par lésion) et `dx_type` "
           "(méthode de confirmation du diagnostic, connue après celui-ci) sont aussi des fuites."),
    ("code", "from sklearn.tree import DecisionTreeClassifier\nfrom sklearn.model_selection import cross_val_score, StratifiedKFold\n"
             "y = df[target].astype('category').cat.codes\n"
             "for cols in (['row_id'], ['age', 'sex', 'localization']):\n"
             "    X = pd.get_dummies(df[cols], drop_first=False).fillna(-1)\n"
             "    print(cols, cross_val_score(DecisionTreeClassifier(random_state=0), X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0)).mean().round(3))"),
    ("md", "## 5. Distributions"),
    ("code", "df['age'].hist(bins=20); plt.title('âge'); plt.show()\n"
             "for c in ['sex', 'localization', 'dx_type']:\n    print(pd.crosstab(df[c], df[target]), '\\n')"),
    ("md", "## 6. Conclusions pour la préparation (phase 3)\n\n"
           "- Mode « article » : `row_id`, `lesion_id`, `dx_type`, `age`, `sex`, `localization` → reproduit ~100 %.\n"
           "- Mode honnête : `--drop row_id lesion_id` (fuites d'ordre et d'identifiant).\n"
           "- Âge manquant (57 lignes) imputé par la médiane du train ; catégorielles encodées.\n"
           "- Classe `nv` très majoritaire (67 %) : regarder le F1 pondéré, pas seulement l'accuracy."),
]

D16 = [
    ("md", "# CRISP-DM phase 2 : Data Understanding, D16 (Dermatology, UCI)\n\nResponsables : Khalil et Elyesse (peau)\n\n"
           "**À surveiller :** 6 maladies érythémato-squameuses, 34 attributs (12 cliniques, 22 histopathologiques). "
           "L'article donne exactement les mêmes valeurs (96 %) pour les 15 modèles."),
    ("code", SETUP.format(ds="D16")),
    *COMMON,
    ("md", "## 4. Variables les plus liées à la classe"),
    ("code", "from sklearn.feature_selection import mutual_info_classif\n"
             "X = df.drop(columns=target).fillna(df['age'].median())\n"
             "pd.Series(mutual_info_classif(X, df[target], random_state=0), X.columns).sort_values(ascending=False).head(10).round(3)"),
    ("md", "## 5. Hypothèse sur les chiffres de l'article\n\n"
           "Precision 0,92 ≈ 0,96², F1 0,94 et AUPRC 0,65-0,76 avec une accuracy de 96 % identique pour tous les "
           "modèles : signature d'une prédiction dégénérée. On vérifie qu'aucune colonne n'a une classe majoritaire à 96 %."),
    ("code", "(df.apply(lambda s: s.value_counts(normalize=True).iloc[0])).sort_values(ascending=False).head(6).round(3)"),
    ("md", "## 6. Conclusions pour la préparation (phase 3)\n\n"
           "- 8 âges manquants (`?`) imputés par la médiane du train.\n"
           "- Cible : la vraie classe (6 maladies) ; métriques en moyenne pondérée.\n"
           "- Aucune colonne ne reproduit une cible à 96 % : les valeurs de l'article restent inexpliquées."),
]

for name, cells in [("01_eda_D15", D15), ("02_eda_D16", D16)]:
    nb = nbf.v4.new_notebook()
    nb.cells = [nbf.v4.new_markdown_cell(s) if t == "md" else nbf.v4.new_code_cell(s) for t, s in cells]
    p = Path("notebooks/skin") / f"{name}.ipynb"
    nbf.write(nb, p)
    print(p)
