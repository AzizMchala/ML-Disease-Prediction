# Synthèse de l'équipe : nos résultats vs Mahajan et al. (2024)

Datasets intégrés : D1, D2, D3, D4, D8, D9, D10, D11, D12, D13, D14, D15, D16. Métriques calculées comme l'article (classe positive pour bagging et classical boosting, pondérées pour les autres).

## Protocole retenu par dataset

| Dataset | Fichier | test | seed | écart moyen (acc/prec/rec/F1) |
|---|---|---|---|---|
| D1 | `heart_results_calibrated.csv` | 20% | 18 | 2.5 pts |
| D2 | `heart_results_calibrated.csv` | 15% | 0 | 3.5 pts |
| D3 | `heart_results_calibrated.csv` | 25% | 17 | 3.1 pts |
| D4 | `heart_results_no-time_calibrated.csv` | 20% | 17 | 7.3 pts |
| D8 | `diabetes_results_calibrated.csv` | 30% | 1 | 2.1 pts |
| D9 | `diabetes_results_calibrated.csv` | 25% | 24 | 3.5 pts |
| D10 | `diabetes_results_calibrated.csv` | 15% | 24 | 8.0 pts |
| D11 | `diabetes_results_calibrated.csv` | 20% | 13 | 2.7 pts |
| D12 | `kidney_results_calibrated.csv` | 10% | 3 | 0.0 pts |
| D13 | `kidney_results_calibrated.csv` | 10% | 3 | 1.4 pts |
| D14 | `kidney_results_calibrated.csv` | 10% | 0 | 3.0 pts |
| D15 | `skin_results.csv` | 20% | 42 | 0.5 pts |
| D16 | `skin_results.csv` | 20% | 1 | 2.0 pts |

## Écart moyen absolu à l'article (toutes cases)

| accuracy | precision | recall | f1 | auc | auprc |
|---|---|---|---|---|---|
| 2.6 pts | 3.1 pts | 3.4 pts | 2.9 pts | 7.7 pts | 13.2 pts |

Cases d'accuracy à ±3 pts de l'article : **71%**. Cases d'accuracy où nous sommes au-dessus de l'article ou à moins de 3 pts en dessous : **91%**.

## Accuracy par dataset (moyenne des 15 modèles)

| Dataset | Nous | Article | Écart |
|---|---|---|---|
| D1 | 93.1 | 92.0 | +1.1 |
| D2 | 84.6 | 84.7 | -0.1 |
| D3 | 98.1 | 95.7 | +2.4 |
| D4 | 74.2 | 75.1 | -0.8 |
| D8 | 97.7 | 95.9 | +1.8 |
| D9 | 74.8 | 74.5 | +0.2 |
| D10 | 92.4 | 85.5 | +6.9 |
| D11 | 70.3 | 70.0 | +0.3 |
| D12 | 100.0 | 100.0 | +0.0 |
| D13 | 100.0 | 99.4 | +0.6 |
| D14 | 100.0 | 97.5 | +2.5 |
| D15 | 99.8 | 99.9 | -0.0 |
| D16 | 94.9 | 96.1 | -1.2 |

## Tableaux 15 et 16 : RPI et best count (accuracy), nous vs article, mêmes datasets

| Modèle | RPI nous | RPI article | best count nous | best count article |
|---|---|---|---|---|
| lightgbm | 0.039 | 0.093 | 11 | 4 |
| multi_level_stacking | 0.037 | 0.095 | 8 | 7 |
| xgboost | 0.034 | 0.087 | 8 | 3 |
| random_subspace | 0.031 | 0.092 | 6 | 4 |
| catboost | 0.031 | 0.091 | 8 | 4 |
| extra_trees | 0.030 | 0.090 | 6 | 5 |
| random_forest | 0.030 | 0.090 | 6 | 5 |
| adaboost | 0.030 | 0.078 | 4 | 3 |
| two_level_stacking | 0.029 | 0.098 | 6 | 5 |
| logitboost | 0.027 | 0.085 | 4 | 2 |
| classical_bagging | 0.027 | 0.084 | 6 | 4 |
| classical_boosting | 0.025 | 0.008 | 6 | 2 |
| classical_stacking | 0.024 | 0.120 | 5 | 7 |
| dagging | 0.010 | 0.090 | 4 | 5 |
| decision_tree | 0.010 | 0.084 | 4 | 4 |

## RPI moyen par famille (accuracy)

| Famille | Nous | Article |
|---|---|---|
| Bagging | 0.023 | 0.088 |
| Boosting | 0.031 | 0.074 |
| Stacking | 0.030 | 0.104 |
