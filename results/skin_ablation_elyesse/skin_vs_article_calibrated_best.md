# skin : nos résultats vs l'article (protocole calibré : D16 test=25% seed=6)

Chaque case : **nous** / article (en %). Écart = nous - article. Precision/recall/F1 calculés avec la même moyenne que l'article : classe positive pour le bagging et le classical boosting, pondérée pour les autres.


## accuracy

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D16 | **97** / 96 | **92** / 96 | **97** / 96 | **95** / 96 | **96** / 96 | **95** / 96 | **93** / 96 | **80** / 96 | **97** / 96 | **96** / 96 | **96** / 96 | **93** / 96 | **95** / 96 | **95** / 96 | **97** / 97 | 2.2 pts |

Meilleur modèle : D16 nous=CBag / article=Multi

## precision

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D16 | **97** / 92 | **93** / 92 | **97** / 92 | **95** / 92 | **96** / 92 | **95** / 92 | **94** / 92 | **71** / 92 | **97** / 92 | **96** / 92 | **96** / 92 | **94** / 92 | **95** / 92 | **95** / 92 | **97** / 92 | 4.4 pts |

Meilleur modèle : D16 nous=CBag / article=CBag

## recall

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D16 | **97** / 96 | **92** / 96 | **97** / 96 | **95** / 96 | **96** / 96 | **95** / 96 | **93** / 96 | **80** / 96 | **97** / 96 | **96** / 96 | **96** / 96 | **93** / 96 | **95** / 96 | **95** / 96 | **97** / 97 | 2.2 pts |

Meilleur modèle : D16 nous=CBag / article=Multi

## f1

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D16 | **97** / 94 | **92** / 94 | **97** / 94 | **95** / 94 | **96** / 94 | **94** / 94 | **93** / 94 | **74** / 94 | **97** / 94 | **96** / 94 | **96** / 94 | **93** / 94 | **94** / 94 | **95** / 94 | **97** / 94 | 2.7 pts |

Meilleur modèle : D16 nous=CBag / article=CBag

## auc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D16 | **100** / 89 | **97** / 89 | **99** / 89 | **100** / 89 | **100** / 89 | **100** / 89 | **100** / 89 | **95** / 89 | **100** / 89 | **100** / 89 | **100** / 89 | **100** / 89 | **100** / 89 | **100** / 89 | **100** / 89 | 10.2 pts |

Meilleur modèle : D16 nous=CBag / article=CBag

## auprc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D16 | **98** / 68 | **87** / 73 | **97** / 69 | **99** / 69 | **99** / 69 | **98** / 72 | **98** / 65 | **81** / 66 | **99** / 69 | **98** / 66 | **98** / 65 | **99** / 65 | **99** / 73 | **99** / 73 | **99** / 76 | 27.3 pts |

Meilleur modèle : D16 nous=RF / article=Multi

## Écart moyen absolu par métrique

| accuracy | precision | recall | f1 | auc | auprc |
|---|---|---|---|---|---|
| 2.2 pts | 4.4 pts | 2.2 pts | 2.7 pts | 10.2 pts | 27.3 pts |

Cases d'accuracy à ±3 points de l'article : 87 %