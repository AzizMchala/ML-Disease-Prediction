# liver : accuracy sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± écart-type (article). ✓ = article dans [min, max] de nos seeds.

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D7 | 79±3 (100) | 77±3 (100) | 76±4 (100) | 79±3 (100) | 79±3 (100) | 74±3 (100) | 78±2 (100) | 78±2 (100) | 80±3 (100) | 77±3 (100) | 78±3 (100) | 81±3 (100) | 77±4 (100) | 80±2 (100) | 80±3 (100) |

## Synthèse par dataset

| Dataset | écart-type moyen | écart moyen à l'article | article dans nos seeds |
|---|---|---|---|
| D7 | 3.0 pts | -21.8 pts | 0/15 |

Total : article dans l'intervalle de nos seeds pour 0/15 couples (dataset, modèle).