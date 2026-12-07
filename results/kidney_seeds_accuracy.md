# kidney : accuracy sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± ecart-type (article). [article in range] = article dans [min, max].

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D12 | 98+/-1 (100) | 99+/-1 (100) [article in range] | 97+/-2 (100) | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] |
| D13 | 99+/-1 (100) [article in range] | 98+/-1 (100) [article in range] | 98+/-2 (100) | 99+/-1 (100) [article in range] | 99+/-1 (100) [article in range] | 99+/-1 (100) [article in range] | 100+/-1 (98) | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 98+/-2 (100) [article in range] | 99+/-1 (98) | 99+/-1 (100) [article in range] |
| D14 | 73+/-13 (100) | 78+/-10 (100) | 69+/-10 (100) | 74+/-8 (100) | 75+/-8 (100) | 73+/-8 (100) | 75+/-3 (72) [article in range] | 76+/-8 (100) | 78+/-7 (100) | 81+/-6 (95) | 70+/-8 (100) | 76+/-10 (100) | 73+/-14 (96) | 78+/-8 (100) | 78+/-7 (100) |

## Synthese par dataset

| Dataset | ecart-type moyen | ecart moyen a l'article | article dans nos seeds |
|---|---|---|---|
| D12 | 0.4 pts | -0.5 pts | 13/15 |
| D13 | 1.0 pts | -0.4 pts | 12/15 |
| D14 | 8.4 pts | -22.4 pts | 1/15 |

Total : article dans l'intervalle de nos seeds pour 26/45 couples (dataset, modele).