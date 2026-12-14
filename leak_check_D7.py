import pandas as pd
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

from src.datasets import load

df, target = load("D7")
rows = []
for c in df.columns:
    if c == target:
        continue
    x = pd.DataFrame({"v": df[c]})
    x["na"] = df[c].isna().astype(int)  # tient compte du fait que la valeur est manquante
    if x["v"].dtype == object:
        x["v"] = x["v"].astype("category").cat.codes
    x["v"] = x["v"].fillna(-1)
    acc = cross_val_score(DecisionTreeClassifier(max_depth=3, random_state=0), x, df[target], cv=5).mean()
    rows.append((c, round(acc, 3), round(df[c].isna().mean(), 2)))

res = pd.DataFrame(rows, columns=["colonne", "acc_une_seule_colonne", "part_NaN"])
print(res.sort_values("acc_une_seule_colonne", ascending=False).to_string(index=False))
print("\nBaseline (toujours predire la classe majoritaire) :", round(df[target].mean(), 3))