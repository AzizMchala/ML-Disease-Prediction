# Maladies du foie (D5-D7) : Data Understanding, résultats et analyse critique

Responsable : Fedi. Modèle : `report/heart_analysis.md`. (Squelette : à remplir après exécution.)

## 1. Données (CRISP-DM phase 2)

| Dataset | Source | Lignes | Pos/Neg (article) | Pos/Neg (fichier) | Doublons | Manquants |
|---|---|---|---|---|---|---|
| D5 BUPA Liver Disorders | UCI | 345 | 200/145 | | | |
| D6 ILPD | UCI | 583 | 167/416 (ordre à vérifier) | | | |
| D7 COVID-19 / Liver Cancer | Kaggle | 450 | 310/140 | | | |

- D5 : cible `selector` (découpage train/test des auteurs, pas un diagnostic), valeur positive retenue :
- D6 : cible 1/2 converti en 1 = malade ; `Gender` encodé ; imputation médiane (train) pour `Albumin_and_Globulin_Ratio` :
- D7 : variable suspecte (fuite) :

## 2. Protocole (phases 3-4)
Identique à l'équipe : split stratifié, StandardScaler dans le Pipeline, GridSearchCV 5-fold, seeds 0 1 2 3 4 42.

## 3. Résultats
(tableaux nous vs article : `python compare_article.py liver`, sensibilité aux seeds : `python seed_analysis.py liver`)

## 4. Analyse critique
- Écarts avec l'article (±3-5 points attendus) et explications :
- D7 : 100 % dans l'article, fuite de données ? Résultat avec `--drop <colonne>` :
- Effet des doublons (`--dedup`) :
- Déséquilibre des classes (D6) : accuracy vs recall/F1/AUPRC :
- Modèle le meilleur par dataset, le stacking est-il le meilleur comme dans l'article ?

## 5. Commandes pour reproduire
```
python convert_liver_raw.py
python download_data.py D7
python run_experiments.py --datasets D5 D6 D7 --quick
python run_experiments.py --datasets D5 D6 D7 --seeds 0 1 2 3 4 42
python compare_article.py liver && python seed_analysis.py liver
```
