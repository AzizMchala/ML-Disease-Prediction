# kidney : nos résultats vs l'article (protocole calibré : D14 test=20% seed=4)

Chaque case : **nous** / article (en %). Écart = nous - article. Precision/recall/F1 calculés avec la même moyenne que l'article : classe positive pour le bagging et le classical boosting, pondérée pour les autres.


## accuracy

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D14 | **83** / 100 | **89** / 100 | **78** / 100 | **83** / 100 | **83** / 100 | **67** / 100 | **78** / 72 | **83** / 100 | **83** / 100 | **89** / 95 | **78** / 100 | **78** / 100 | **83** / 96 | **83** / 100 | **83** / 100 | 16.8 pts |

Meilleur modèle : D14 nous=DT / article=CBag

## precision

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D14 | **100** / 100 | **100** / 100 | **100** / 100 | **100** / 100 | **100** / 100 | **71** / 100 | **100** / 60 | **88** / 100 | **88** / 100 | **91** / 100 | **85** / 100 | **85** / 100 | **88** / 96 | **88** / 100 | **88** / 100 | 11.1 pts |

Meilleur modèle : D14 nous=CBag / article=CBag

## recall

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D14 | **67** / 100 | **78** / 100 | **56** / 100 | **67** / 100 | **67** / 100 | **56** / 100 | **56** / 54 | **83** / 100 | **83** / 100 | **89** / 100 | **78** / 100 | **78** / 100 | **83** / 96 | **83** / 100 | **83** / 100 | 23.2 pts |

Meilleur modèle : D14 nous=XGB / article=CBag

## f1

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D14 | **80** / 100 | **88** / 100 | **71** / 100 | **80** / 100 | **80** / 100 | **62** / 100 | **71** / 54 | **83** / 100 | **83** / 100 | **89** / 100 | **77** / 100 | **77** / 100 | **83** / 96 | **83** / 100 | **83** / 100 | 19.7 pts |

Meilleur modèle : D14 nous=XGB / article=CBag

## auc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D14 | **80** / 62 | **89** / 70 | **81** / 67 | **77** / 67 | **80** / 67 | **73** / 67 | **80** / 71 | **81** / 75 | **83** / 79 | **84** / 62 | **93** / 62 | **81** / 71 | **83** / 62 | **83** / 79 | **81** / 78 | 12.7 pts |

Meilleur modèle : D14 nous=LGBM / article=Cat

## auprc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D14 | **86** / 40 | **89** / 49 | **82** / 43 | **86** / 43 | **86** / 43 | **81** / 43 | **88** / 49 | **90** / 52 | **90** / 58 | **91** / 42 | **94** / 42 | **89** / 49 | **88** / 41 | **89** / 56 | **90** / 68 | 40.0 pts |

Meilleur modèle : D14 nous=LGBM / article=Multi

## Écart moyen absolu par métrique

| accuracy | precision | recall | f1 | auc | auprc |
|---|---|---|---|---|---|
| 16.8 pts | 11.1 pts | 23.2 pts | 19.7 pts | 12.7 pts | 40.0 pts |

Cases d'accuracy à ±3 points de l'article : 0 %