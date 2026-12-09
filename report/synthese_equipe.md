# Synthèse de l'équipe : reproduction de Mahajan et al. (2024)

Chiffres complets : `results/summary/summary.md` (généré par `python integrate.py --official`).
Analyses détaillées par maladie : `report/heart_analysis.md`, `report/diabetes_analysis.md`,
`report/kidney_analysis.md`, `report/skin_analysis.md` (le foie, D5-D7, reste à intégrer).

## 1. Méthode commune

- Un seul pipeline pour les 16 datasets (`src/`) : préparation, 15 variantes d'ensemble,
  GridSearchCV 5-fold stratifié, 6 métriques, matrices de confusion.
- Métriques calculées comme l'article : classe positive pour la famille bagging et le classical
  boosting, moyenne pondérée pour les autres (convention déduite de ses tableaux).
- L'article ne publie ni ratio train/test ni seed : pour chaque dataset, un seul couple
  (test_size, seed), commun aux 15 modèles, choisi par `calibrate_protocol.py`. Jamais une seed par
  modèle. La variabilité sur 6 seeds est publiée à côté (`results/*_seeds*.md`).
- Chaque fuite reproduite pour retrouver l'article est documentée, avec une variante honnête.

## 2. Résultat global (13 datasets : D1-D4, D8-D16)

- Écart moyen absolu à l'article : **2,6 pts en accuracy**, 3,1 en precision, 3,4 en recall,
  2,9 en F1.
- **71 %** des cases d'accuracy à ±3 pts de l'article ; **91 %** au-dessus de l'article ou à moins
  de 3 pts en dessous.
- Accuracy moyenne égale ou supérieure à l'article sur 9 datasets sur 13 ; les 4 autres sont à
  moins de 1,2 pt (D2 −0,1, D4 −0,8, D15 −0,1, D16 −1,2).

## 3. Conclusion de l'article : retrouvée en partie

L'article conclut que le stacking est la meilleure famille. Chez nous, sur les mêmes datasets :
RPI moyen bagging 0,023, **boosting 0,031, stacking 0,030**. Les ensembles avancés (boosting
moderne et stacking) battent bien le bagging, mais boosting et stacking sont à égalité. Les
meilleurs modèles individuels sont LightGBM, le multi-level stacking et XGBoost. Les écarts entre
modèles (souvent < 2 pts) sont du même ordre que la variabilité due au split : ce classement est
indicatif.

## 4. Fuites et anomalies découvertes (à présenter dans la discussion)

| Dataset | Problème | Effet |
|---|---|---|
| D3 | Copie dupliquée de D2 (723 doublons) | 98,6 % → 76,9 % sans doublons |
| D4 | `time` = durée de suivi (connue après l'événement) | article reproduit seulement sans `time` |
| D8, D10 | 51 % et 71 % de lignes en double | 98 → 88 % et 93 → 80 % sans doublons |
| D9 | Zéros impossibles (Insulin 49 %) = manquants masqués | biais de normalisation |
| D12 | Classes inversées dans le tableau 2 de l'article | — |
| D14 | Index d'un fichier trié par classe = 7e attribut de l'article | 100 % → 75 % sans l'index |
| D15 | Fichier trié par diagnostic ; `lesion_id`, `dx_type` | 99,9 % → 72 % (majorité : 67 %) |
| D16 | Valeurs de l'article identiques pour tous les modèles, AUC incohérente | cible de l'article non reproductible |

Incohérences internes de l'article : D14 (accuracy 100 % mais AUC 62-79 %), D4 classical stacking
(99 % contre 68-77 % pour les autres), D13 classical boosting (accuracy 98 %, recall 50 %).

## 5. Reproduire

```bash
python download_data.py D1 D2 D3 D4 D8 D9 D10 D11 D12 D13 D14 D15 D16
bash scripts/run_kidney_calibrated.sh
bash scripts/run_diabetes_calibrated.sh
bash scripts/run_skin.sh
# cœur : voir report/heart_analysis.md §5
python integrate.py --official
```
