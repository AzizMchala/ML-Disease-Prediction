# kidney : f1 sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± ecart-type (article). [article in range] = article dans [min, max].

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D12 | 98+/-1 (100) | 99+/-1 (100) [article in range] | 98+/-2 (100) | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] |
| D13 | 99+/-1 (100) [article in range] | 98+/-1 (100) [article in range] | 98+/-2 (100) | 100+/-1 (100) [article in range] | 99+/-1 (100) [article in range] | 99+/-1 (100) [article in range] | 100+/-1 (98) | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 98+/-2 (100) [article in range] | 99+/-1 (98) | 99+/-1 (100) [article in range] |
| D14 | 70+/-16 (100) | 79+/-7 (100) | 65+/-13 (100) | 74+/-8 (100) | 74+/-8 (100) | 74+/-9 (100) | 74+/-5 (54) | 75+/-8 (100) | 78+/-7 (100) | 80+/-6 (100) | 70+/-7 (100) | 75+/-10 (100) | 73+/-14 (96) | 78+/-8 (100) | 78+/-7 (100) |

## Synthese par dataset

| Dataset | ecart-type moyen | ecart moyen a l'article | article dans nos seeds |
|---|---|---|---|
| D12 | 0.3 pts | -0.4 pts | 13/15 |
| D13 | 0.9 pts | -0.3 pts | 12/15 |
| D14 | 8.9 pts | -22.1 pts | 0/15 |

Total : article dans l'intervalle de nos seeds pour 25/45 couples (dataset, modele).