# kidney : auc sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± ecart-type (article). [article in range] = article dans [min, max].

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D12 | 100+/-0 (98) | 99+/-1 (98) [article in range] | 99+/-1 (98) [article in range] | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (94) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (97) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) |
| D13 | 100+/-0 (100) [article in range] | 99+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (96) | 100+/-0 (99) | 100+/-0 (99) | 100+/-0 (99) | 100+/-0 (99) | 100+/-0 (99) | 100+/-0 (100) [article in range] | 100+/-0 (97) | 100+/-0 (100) [article in range] |
| D14 | 79+/-10 (62) [article in range] | 78+/-10 (70) [article in range] | 72+/-8 (67) [article in range] | 81+/-4 (67) | 83+/-5 (67) | 78+/-5 (67) | 80+/-7 (71) [article in range] | 82+/-5 (75) [article in range] | 83+/-4 (79) [article in range] | 83+/-2 (62) | 84+/-7 (62) | 80+/-8 (71) [article in range] | 77+/-13 (62) [article in range] | 83+/-3 (79) [article in range] | 80+/-7 (78) [article in range] |

## Synthese par dataset

| Dataset | ecart-type moyen | ecart moyen a l'article | article dans nos seeds |
|---|---|---|---|
| D12 | 0.1 pts | +2.2 pts | 2/15 |
| D13 | 0.1 pts | +0.7 pts | 8/15 |
| D14 | 6.5 pts | +10.9 pts | 10/15 |

Total : article dans l'intervalle de nos seeds pour 20/45 couples (dataset, modele).