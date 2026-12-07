# kidney : auprc sur 6 seeds [0, 1, 2, 3, 4, 42] (split 80/20)

Case : moyenne ± ecart-type (article). [article in range] = article dans [min, max].

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D12 | 100+/-0 (98) | 99+/-1 (98) [article in range] | 99+/-1 (98) [article in range] | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) | 100+/-0 (98) |
| D13 | 100+/-0 (100) [article in range] | 99+/-1 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (100) [article in range] | 100+/-0 (94) | 100+/-0 (99) | 100+/-0 (100) [article in range] | 100+/-0 (99) | 100+/-0 (99) | 100+/-0 (99) | 100+/-0 (100) [article in range] | 100+/-0 (98) | 100+/-0 (100) [article in range] |
| D14 | 82+/-13 (40) | 73+/-12 (49) | 71+/-9 (43) | 85+/-4 (43) | 87+/-5 (43) | 77+/-5 (43) | 83+/-8 (49) | 86+/-5 (52) | 83+/-9 (58) | 85+/-7 (42) | 86+/-6 (42) | 83+/-7 (49) | 81+/-11 (41) | 86+/-5 (56) | 84+/-8 (68) |

## Synthese par dataset

| Dataset | ecart-type moyen | ecart moyen a l'article | article dans nos seeds |
|---|---|---|---|
| D12 | 0.1 pts | +1.9 pts | 2/15 |
| D13 | 0.1 pts | +0.7 pts | 9/15 |
| D14 | 7.6 pts | +34.2 pts | 0/15 |

Total : article dans l'intervalle de nos seeds pour 11/45 couples (dataset, modele).