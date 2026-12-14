# liver : accuracy sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± écart-type (article). ✓ = article dans [min, max] de nos seeds.

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D5 | 73±3 (70) ✓ | 64±3 (70) | 68±7 (68) ✓ | 74±5 (68) ✓ | 75±4 (68) | 69±4 (75) | 73±5 (65) ✓ | 73±8 (70) ✓ | 77±4 (81) ✓ | 76±8 (78) ✓ | 72±7 (77) ✓ | 73±2 (71) ✓ | 73±5 (82) | 74±5 (66) | 73±6 (81) |
| D6 | 70±3 (70) ✓ | 69±3 (70) ✓ | 69±3 (72) ✓ | 71±2 (72) ✓ | 71±2 (72) ✓ | 70±2 (76) | 71±1 (70) ✓ | 71±1 (80) | 70±3 (74) | 69±3 (72) ✓ | 70±2 (70) ✓ | 73±2 (77) | 71±1 (76) | 73±1 (71) ✓ | 71±1 (72) ✓ |
| D7 | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ | 100±nan (100) ✓ |

## Synthèse par dataset

| Dataset | écart-type moyen | écart moyen à l'article | article dans nos seeds |
|---|---|---|---|
| D5 | 5.0 pts | -0.1 pts | 9/15 |
| D6 | 1.9 pts | -2.5 pts | 10/15 |
| D7 | nan pts | +0.0 pts | 15/15 |

Total : article dans l'intervalle de nos seeds pour 34/45 couples (dataset, modèle).