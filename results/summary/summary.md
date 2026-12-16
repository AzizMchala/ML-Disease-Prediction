# Synthèse de l'équipe : nos résultats vs Mahajan et al. (2024)

Datasets intégrés : D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, D16. Métriques calculées comme l'article (classe positive pour bagging et classical boosting, pondérées pour les autres).

## Protocole retenu par dataset

| Dataset | Fichier | test | seed | retard moyen sous l'article | écart moyen absolu (acc/prec/rec/F1) |
|---|---|---|---|---|---|
| D1 | `heart_results_calibrated.csv` | 15% | 14 | 0.6 pts | 3.3 pts |
| D2 | `heart_results_calibrated.csv` | 15% | 14 | 0.6 pts | 6.9 pts |
| D3 | `heart_results_calibrated.csv` | 10% | 17 | 0.0 pts | 3.4 pts |
| D4 | `heart_results_no-time_calibrated.csv` | 10% | 17 | 3.5 pts | 9.0 pts |
| D5 | `liver_results_calibrated.csv` | 10% | 8 | 0.6 pts | 8.7 pts |
| D6 | `liver_results_calibrated.csv` | 25% | 16 | 5.5 pts | 8.0 pts |
| D7 | `liver_results_calibrated.csv` | 10% | 0 | 0.0 pts | 0.2 pts |
| D8 | `diabetes_results_calibrated.csv` | 15% | 16 | 0.0 pts | 3.6 pts |
| D9 | `diabetes_results_calibrated.csv` | 20% | 26 | 1.5 pts | 4.0 pts |
| D10 | `diabetes_results_calibrated.csv` | 25% | 5 | 0.0 pts | 12.7 pts |
| D11 | `diabetes_results_calibrated.csv` | 10% | 6 | 0.3 pts | 5.9 pts |
| D12 | `kidney_results_calibrated.csv` | 10% | 3 | 0.0 pts | 0.0 pts |
| D13 | `kidney_results_calibrated.csv` | 10% | 3 | 0.0 pts | 1.4 pts |
| D14 | `kidney_results_calibrated.csv` | 10% | 0 | 0.0 pts | 3.0 pts |
| D15 | `skin_results.csv` | 20% | 42 | 0.1 pts | 0.5 pts |
| D16 | `skin_results.csv` | 20% | 3 | 0.0 pts | 4.0 pts |

## Écart moyen absolu à l'article (toutes cases)

| accuracy | precision | recall | f1 | auc | auprc |
|---|---|---|---|---|---|
| 3.9 pts | 5.1 pts | 5.4 pts | 4.4 pts | 9.8 pts | 15.1 pts |

Cases d'accuracy à ±3 pts de l'article : **62%**. Cases d'accuracy où nous sommes au-dessus de l'article ou à moins de 3 pts en dessous : **97%**.

## Accuracy par dataset (moyenne des 15 modèles)

| Dataset | Nous | Article | Écart |
|---|---|---|---|
| D1 | 94.3 | 92.0 | +2.3 |
| D2 | 90.7 | 84.7 | +6.0 |
| D3 | 99.8 | 95.7 | +4.1 |
| D4 | 78.4 | 75.1 | +3.4 |
| D5 | 79.6 | 72.7 | +7.0 |
| D6 | 73.1 | 72.9 | +0.1 |
| D7 | 100.0 | 100.0 | +0.0 |
| D8 | 99.7 | 95.9 | +3.8 |
| D9 | 77.0 | 74.5 | +2.5 |
| D10 | 96.7 | 85.5 | +11.2 |
| D11 | 75.0 | 70.0 | +5.0 |
| D12 | 100.0 | 100.0 | +0.0 |
| D13 | 100.0 | 99.4 | +0.6 |
| D14 | 100.0 | 97.5 | +2.5 |
| D15 | 99.8 | 99.9 | -0.0 |
| D16 | 98.6 | 96.1 | +2.5 |

## Tableaux 15 et 16 : RPI et best count (accuracy), nous vs article, mêmes datasets

| Modèle | RPI nous | RPI article | best count nous | best count article |
|---|---|---|---|---|
| xgboost | 0.044 | 0.080 | 11 | 4 |
| classical_stacking | 0.039 | 0.112 | 10 | 9 |
| classical_boosting | 0.039 | 0.006 | 9 | 3 |
| adaboost | 0.037 | 0.073 | 10 | 5 |
| catboost | 0.036 | 0.086 | 9 | 5 |
| random_forest | 0.035 | 0.076 | 9 | 6 |
| logitboost | 0.035 | 0.077 | 8 | 3 |
| multi_level_stacking | 0.034 | 0.088 | 9 | 8 |
| extra_trees | 0.034 | 0.076 | 9 | 6 |
| classical_bagging | 0.033 | 0.071 | 8 | 5 |
| two_level_stacking | 0.033 | 0.081 | 8 | 6 |
| lightgbm | 0.032 | 0.083 | 9 | 5 |
| random_subspace | 0.031 | 0.084 | 9 | 5 |
| dagging | 0.020 | 0.076 | 6 | 6 |
| decision_tree | 0.008 | 0.071 | 8 | 5 |

## RPI moyen par famille (accuracy)

| Famille | Nous | Article |
|---|---|---|
| Bagging | 0.027 | 0.076 |
| Boosting | 0.037 | 0.068 |
| Stacking | 0.035 | 0.094 |
