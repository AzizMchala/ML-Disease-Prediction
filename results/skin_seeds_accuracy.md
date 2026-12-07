# skin : accuracy sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± écart-type (article). ✓ = article dans [min, max] de nos seeds.

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D15 | 79±1 (100) | 77±0 (100) | 70±1 (100) | 79±1 (100) | 79±1 (100) | 85±1 (100) | 74±1 (100) | 71±0 (100) | 75±1 (100) | 77±0 (100) | 77±2 (100) | 73±2 (98) | 77±1 (100) | 80±0 (100) | 79±0 (100) |
| D16 | 95±3 (96) ✓ | 95±2 (96) ✓ | 96±2 (96) ✓ | 97±2 (96) ✓ | 97±2 (96) ✓ | 96±2 (96) ✓ | 96±3 (96) ✓ | 79±4 (96) | 98±1 (96) ✓ | 96±2 (96) ✓ | 97±2 (96) ✓ | 97±2 (96) ✓ | 97±1 (96) ✓ | 97±2 (96) ✓ | 96±2 (97) ✓ |

## Synthèse par dataset

| Dataset | écart-type moyen | écart moyen à l'article | article dans nos seeds |
|---|---|---|---|
| D15 | 0.8 pts | -23.2 pts | 0/15 |
| D16 | 2.1 pts | -0.8 pts | 14/15 |

Total : article dans l'intervalle de nos seeds pour 14/30 couples (dataset, modèle).