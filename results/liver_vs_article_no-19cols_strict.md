# liver : nos résultats vs l'article (seed=42)

Chaque case : **nous** / article (en %). Écart = nous - article. Precision/recall/F1 calculés avec la même moyenne que l'article : classe positive pour le bagging et le classical boosting, pondérée pour les autres.


## accuracy

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D7 | **79** / 100 | **76** / 100 | **72** / 100 | **81** / 100 | **79** / 100 | **72** / 100 | **79** / 100 | **79** / 100 | **83** / 100 | **81** / 100 | **76** / 100 | **80** / 100 | **70** / 100 | **79** / 100 | **78** / 100 | 22.4 pts |

Meilleur modèle : D7 nous=Cat / article=CBag

## precision

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D7 | **81** / 100 | **78** / 100 | **81** / 100 | **86** / 100 | **82** / 100 | **73** / 100 | **86** / 100 | **80** / 100 | **83** / 100 | **81** / 100 | **74** / 100 | **79** / 100 | **68** / 100 | **78** / 100 | **77** / 100 | 20.8 pts |

Meilleur modèle : D7 nous=RF / article=CBag

## recall

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D7 | **90** / 100 | **90** / 100 | **77** / 100 | **87** / 100 | **89** / 100 | **95** / 100 | **82** / 87 | **79** / 100 | **83** / 100 | **81** / 100 | **76** / 100 | **80** / 100 | **70** / 100 | **79** / 100 | **78** / 100 | 16.7 pts |

Meilleur modèle : D7 nous=RSub / article=CBag

## f1

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D7 | **85** / 100 | **84** / 100 | **79** / 100 | **86** / 100 | **85** / 100 | **83** / 100 | **84** / 100 | **79** / 100 | **83** / 100 | **80** / 100 | **74** / 100 | **79** / 100 | **69** / 100 | **78** / 100 | **76** / 100 | 19.7 pts |

Meilleur modèle : D7 nous=RF / article=CBag

## auc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D7 | **86** / 96 | **80** / 96 | **78** / 99 | **88** / 99 | **86** / 99 | **76** / 99 | **86** / 99 | **85** / 99 | **90** / 99 | **87** / 99 | **85** / 99 | **85** / 99 | **84** / 94 | **88** / 99 | **87** / 99 | 13.6 pts |

Meilleur modèle : D7 nous=Cat / article=Dagg

## auprc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D7 | **94** / 94 | **89** / 94 | **87** / 94 | **95** / 94 | **94** / 94 | **89** / 94 | **93** / 87 | **92** / 94 | **96** / 94 | **95** / 94 | **94** / 94 | **94** / 94 | **94** / 94 | **95** / 94 | **94** / 92 | 2.1 pts |

Meilleur modèle : D7 nous=Cat / article=CBag

## Écart moyen absolu par métrique

| accuracy | precision | recall | f1 | auc | auprc |
|---|---|---|---|---|---|
| 22.4 pts | 20.8 pts | 16.7 pts | 19.7 pts | 13.6 pts | 2.1 pts |

Cases d'accuracy à ±3 points de l'article : 0 %