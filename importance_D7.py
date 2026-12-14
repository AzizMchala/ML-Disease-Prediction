import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

from src.datasets import load
from src.preprocessing import prepare

DROP = ["Bleed", "Etiology", "Cirrhosis", "Surveillance_programme",
        "HCC_TNM_Stage", "HCC_BCLC_Stage", "ICC_TNM_Stage"]

df, target = load("D7")
df = df.drop(columns=DROP)
X_tr, X_te, y_tr, y_te = prepare(df, target)

rf = RandomForestClassifier(n_estimators=300, random_state=0).fit(X_tr, y_tr)
imp = pd.Series(rf.feature_importances_, index=X_tr.columns).sort_values(ascending=False)
print("Importance des variables :\n", imp.round(3).to_string())
print("\nTest accuracy :", round(rf.score(X_te, y_te), 3))

# On retire les variables une par une (de la plus importante) et on regarde la chute
X = pd.concat([X_tr, X_te]); y = list(y_tr) + list(y_te)
cols = list(imp.index)
print("\nRetrait cumulatif des variables les plus importantes :")
for k in range(0, 7):
    use = cols[k:]
    acc = cross_val_score(RandomForestClassifier(n_estimators=200, random_state=0), X[use], y, cv=5).mean()
    print(f"sans les {k} premières -> acc CV = {acc:.3f}")