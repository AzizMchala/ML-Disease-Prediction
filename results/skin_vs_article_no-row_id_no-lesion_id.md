# skin : nos résultats vs l'article (seed=42)

Chaque case : **nous** / article (en %). Écart = nous - article. Precision/recall/F1 calculés avec la même moyenne que l'article : classe positive pour le bagging et le classical boosting, pondérée pour les autres.


## accuracy

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D15 | **72** / 100 | **71** / 100 | **72** / 100 | **72** / 100 | **73** / 100 | **69** / 100 | **72** / 100 | **71** / 100 | **73** / 100 | **72** / 100 | **72** / 100 | **72** / 98 | **73** / 100 | **72** / 100 | **72** / 100 | 28.0 pts |

Meilleur modèle : D15 nous=ET / article=CBag

## precision

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D15 | **68** / 100 | **68** / 100 | **68** / 100 | **68** / 100 | **68** / 100 | **53** / 100 | **68** / 96 | **63** / 100 | **69** / 100 | **69** / 100 | **68** / 100 | **69** / 98 | **69** / 100 | **68** / 100 | **70** / 100 | 32.6 pts |

Meilleur modèle : D15 nous=Multi / article=CBag

## recall

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D15 | **72** / 100 | **71** / 100 | **72** / 100 | **72** / 100 | **73** / 100 | **69** / 100 | **72** / 96 | **71** / 100 | **73** / 100 | **72** / 100 | **72** / 100 | **72** / 98 | **73** / 100 | **72** / 100 | **72** / 100 | 27.7 pts |

Meilleur modèle : D15 nous=ET / article=CBag

## f1

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D15 | **70** / 100 | **69** / 100 | **69** / 100 | **69** / 100 | **69** / 100 | **59** / 100 | **69** / 96 | **67** / 100 | **70** / 100 | **70** / 100 | **69** / 100 | **70** / 98 | **70** / 100 | **69** / 100 | **69** / 100 | 31.1 pts |

Meilleur modèle : D15 nous=CBag / article=CBag

## auc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D15 | **91** / 100 | **91** / 100 | **91** / 100 | **92** / 100 | **91** / 100 | **90** / 100 | **91** / 100 | **89** / 100 | **91** / 100 | **91** / 100 | **91** / 100 | **89** / 97 | **91** / 100 | **91** / 100 | **91** / 100 | 9.1 pts |

Meilleur modèle : D15 nous=RF / article=CBag

## auprc

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi | écart moyen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D15 | **43** / 100 | **41** / 100 | **41** / 100 | **43** / 100 | **43** / 100 | **39** / 100 | **40** / 100 | **35** / 100 | **42** / 100 | **43** / 100 | **42** / 100 | **38** / 99 | **42** / 100 | **42** / 100 | **41** / 100 | 58.9 pts |

Meilleur modèle : D15 nous=CBag / article=CBag

## Écart moyen absolu par métrique

| accuracy | precision | recall | f1 | auc | auprc |
|---|---|---|---|---|---|
| 28.0 pts | 32.6 pts | 27.7 pts | 31.1 pts | 9.1 pts | 58.9 pts |

Cases d'accuracy à ±3 points de l'article : 0 %