# kidney : precision sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± ecart-type (article). [article in range] = article dans [min, max].

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D12 | 98+/-1 (100) [article in range] | 100+/-1 (100) [article in range] | 99+/-1 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] |
| D13 | 99+/-1 (100) [article in range] | 99+/-1 (100) [article in range] | 98+/-2 (100) [article in range] | 99+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-1 (100) [article in range] | 100+/-0 (96) | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 99+/-1 (99) [article in range] | 100+/-1 (99) [article in range] | 98+/-2 (100) [article in range] | 99+/-1 (98) | 99+/-1 (100) [article in range] |
| D14 | 78+/-16 (100) [article in range] | 79+/-16 (100) [article in range] | 76+/-16 (100) [article in range] | 75+/-14 (100) [article in range] | 78+/-12 (100) [article in range] | 72+/-7 (100) | 79+/-12 (60) | 78+/-9 (100) | 79+/-8 (100) | 82+/-6 (100) | 72+/-9 (100) | 79+/-11 (100) | 76+/-15 (96) | 79+/-8 (100) | 79+/-8 (100) |

## Synthese par dataset

| Dataset | ecart-type moyen | ecart moyen a l'article | article dans nos seeds |
|---|---|---|---|
| D12 | 0.4 pts | -0.3 pts | 15/15 |
| D13 | 0.8 pts | +0.0 pts | 13/15 |
| D14 | 11.2 pts | -19.7 pts | 5/15 |

Total : article dans l'intervalle de nos seeds pour 33/45 couples (dataset, modele).