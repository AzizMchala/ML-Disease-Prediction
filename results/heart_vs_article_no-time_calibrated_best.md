# heart : nos résultats vs l'article (protocole calibré : D4 test=10% seed=17)

Chaque case : **nous** / article (en %). Écart = nous - article. Precision/recall/F1 calculés avec la même moyenne que l'article : classe positive pour le bagging et le classical boosting, pondérée pour les autres.


## accuracy

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D4 | **80** / 68 | **73** / 68 | **77** / 70 | **77** / 70 | **77** / 70 | **80** / 77 | **83** / 70 | **77** / 75 | **70** / 73 | **83** / 73 | **83** / 77 | **83** / 70 | **83** / 99 | **73** / 91 | **77** / 75 | 8.2 pts |

Meilleur modèle : D4 nous=CBoost / article=CStack

## precision

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D4 | **75** / 67 | **60** / 67 | **64** / 68 | **71** / 68 | **80** / 68 | **83** / 77 | **86** / 66 | **76** / 80 | **69** / 76 | **84** / 73 | **87** / 77 | **84** / 70 | **87** / 99 | **72** / 91 | **76** / 78 | 9.2 pts |

Meilleur modèle : D4 nous=LGBM / article=CStack

## recall

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D4 | **60** / 48 | **60** / 48 | **70** / 52 | **50** / 52 | **40** / 52 | **50** / 44 | **60** / 86 | **77** / 75 | **70** / 73 | **83** / 73 | **83** / 77 | **83** / 70 | **83** / 99 | **73** / 90 | **77** / 75 | 10.4 pts |

Meilleur modèle : D4 nous=XGB / article=CStack

## f1

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D4 | **67** / 56 | **60** / 56 | **67** / 51 | **59** / 51 | **53** / 51 | **62** / 62 | **71** / 75 | **75** / 73 | **70** / 71 | **82** / 73 | **81** / 76 | **82** / 70 | **81** / 99 | **71** / 94 | **76** / 73 | 8.0 pts |

Meilleur modèle : D4 nous=XGB / article=CStack

## auc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D4 | **89** / 77 | **76** / 68 | **85** / 65 | **88** / 65 | **87** / 65 | **86** / 70 | **86** / 68 | **87** / 70 | **89** / 69 | **90** / 71 | **88** / 79 | **86** / 67 | **92** / 88 | **87** / 84 | **90** / 81 | 14.6 pts |

Meilleur modèle : D4 nous=CStack / article=CStack

## auprc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D4 | **83** / 66 | **71** / 58 | **67** / 54 | **82** / 54 | **77** / 54 | **80** / 65 | **82** / 62 | **80** / 64 | **81** / 60 | **85** / 59 | **83** / 64 | **82** / 55 | **88** / 61 | **80** / 64 | **84** / 76 | 19.4 pts |

Meilleur modèle : D4 nous=CStack / article=Multi

## Écart moyen absolu par métrique

| accuracy | precision | recall | f1 | auc | auprc |
|---|---|---|---|---|---|
| 8.2 pts | 9.2 pts | 10.4 pts | 8.0 pts | 14.6 pts | 19.4 pts |

Cases d'accuracy à ±3 points de l'article : 13 %