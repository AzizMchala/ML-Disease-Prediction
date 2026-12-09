# kidney : recall sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± ecart-type (article). [article in range] = article dans [min, max].

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D12 | 98+/-1 (100) [article in range] | 99+/-2 (100) [article in range] | 97+/-2 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] |
| D13 | 99+/-2 (100) [article in range] | 98+/-3 (100) [article in range] | 98+/-3 (100) [article in range] | 100+/-1 (100) [article in range] | 99+/-2 (100) [article in range] | 98+/-1 (100) [article in range] | 99+/-1 (50) | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 98+/-2 (100) [article in range] | 99+/-1 (98) | 99+/-1 (100) [article in range] |
| D14 | 67+/-20 (100) | 81+/-6 (100) | 59+/-15 (100) | 76+/-13 (100) | 72+/-12 (100) | 78+/-16 (100) [article in range] | 72+/-15 (54) | 76+/-8 (100) | 78+/-7 (100) | 81+/-6 (100) | 70+/-8 (100) | 76+/-10 (100) | 73+/-14 (96) | 78+/-8 (100) | 78+/-7 (100) |

## Synthese par dataset

| Dataset | ecart-type moyen | ecart moyen a l'article | article dans nos seeds |
|---|---|---|---|
| D12 | 0.4 pts | -0.5 pts | 15/15 |
| D13 | 1.2 pts | +2.8 pts | 13/15 |
| D14 | 10.9 pts | -22.3 pts | 1/15 |

Total : article dans l'intervalle de nos seeds pour 29/45 couples (dataset, modele).