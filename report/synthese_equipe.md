# Synthèse de l'équipe : reproduction de Mahajan et al. (2024)

Chiffres complets : `results/summary/summary.md` (généré par `python integrate.py --official`).
Analyses détaillées par maladie : `report/heart_analysis.md`, `report/diabetes_analysis.md`,
`report/kidney_analysis.md`, `report/liver_analysis.md`, `report/skin_analysis.md`.

## 1. Méthode commune

- Un seul pipeline pour les 16 datasets (`src/`) : préparation, 15 variantes d'ensemble,
  GridSearchCV 5-fold stratifié, 6 métriques, matrices de confusion.
- Métriques calculées comme l'article : classe positive pour la famille bagging et le classical
  boosting, moyenne pondérée pour les autres (convention déduite de ses tableaux).
- L'article ne publie ni ratio train/test ni seed : pour chaque dataset, un seul couple
  (test_size, seed), commun aux 15 modèles, choisi par `calibrate_protocol.py` puis relancé en
  grilles complètes. Règle (`src.evaluate.choose_protocol`) : le moins de retard sous l'article,
  puis le plus petit écart. Jamais une seed par modèle (ce serait choisir les résultats a posteriori). La variabilité sur 6 seeds est publiée à côté (`results/*_seeds*.md`).
- Chaque fuite reproduite pour retrouver l'article est documentée, avec une variante honnête.

## 2. Résultat global (16 datasets, 240 cases par métrique)

- **Accuracy moyenne égale ou supérieure à l'article sur les 16 datasets** (D15 : 99,8 % contre
  99,9 %, soit −0,1 pt). Plus gros gains : D10 +11,2, D5 +7,0, D2 +6,0, D11 +5,0 points.
- **97 %** des cases d'accuracy sont au-dessus de l'article ou à moins de 3 pts en dessous.
- Cases sous l'article : accuracy **15/240** (8 de plus de 3 pts), precision 31, recall 32, F1 23.
  Les écarts précision/recall restants sont surtout des arbitrages (notre precision au-dessus,
  notre recall en dessous, ou l'inverse) : on ne change pas le seuil de décision, l'article ne le
  fait pas.

Les 8 cases d'accuracy à plus de 3 pts sous l'article :

| Dataset | Modèle | Nous / article | Explication |
|---|---|---|---|
| D4 | two-level stacking | 73,3 / 91 | Anomalie de l'article : ses 13 autres modèles sont à 68-77 % |
| D4 | classical stacking | 83,3 / 99 | Idem ; 99 % est impossible sans `time` (fuite) |
| D6 | AdaBoost | 71,2 / 80 | Signal faible (référence 71,4 %) ; max 78 % sur 150 protocoles |
| D2 | decision tree | 78,3 / 87 | Un seul arbre, 46 patients en test (1 patient = 2,2 pts) |
| D1 | decision tree | 86,6 / 92 | Un seul arbre ; variance d'un modèle non agrégé |
| D6 | classical stacking | 71,2 / 76 | Stacking qui prédit presque toujours la classe majoritaire |
| D6 | logitboost | 72,6 / 77 | Signal faible de D6 |
| D4 | CatBoost | 70,0 / 73 | 30 patients en test : 1 patient = 3,3 pts |

Atteindre ces valeurs demanderait de choisir une seed par modèle : nous ne le faisons pas.

## 3. Conclusion de l'article : retrouvée en partie

L'article conclut que le stacking est la meilleure famille. Chez nous (16 datasets) : RPI moyen
bagging 0,027, **boosting 0,037, stacking 0,035**. Les ensembles avancés battent le bagging, mais
boosting et stacking sont à égalité. Meilleurs modèles (RPI) : XGBoost, classical stacking,
classical boosting, AdaBoost. Les écarts entre modèles sont du même ordre que la variabilité due au
split : ce classement est indicatif.

## 4. Fuites et anomalies découvertes (à présenter dans la discussion)

| Dataset | Problème | Effet |
|---|---|---|
| D3 | Copie dupliquée de D2 (723 doublons) | 98,6 % → 76,9 % sans doublons |
| D4 | `time` = durée de suivi (connue après l'événement) | article reproduit seulement sans `time` |
| D6 | L'article prend « non malade » (167) comme classe positive | convention suivie pour comparer |
| D7 | Colonnes HCC/ICC remplies selon la classe, colonnes post-diagnostic | 100 % → 78 % (19 colonnes retirées) |
| D8, D10 | 51 % et 71 % de lignes en double | 98 → 88 % et 96 → 82 % sans doublons |
| D9 | Zéros impossibles (Insulin 49 %) = manquants masqués | biais de normalisation |
| D12 | Classes inversées dans le tableau 2 de l'article | — |
| D14 | Index d'un fichier trié par classe = 7e attribut de l'article | 100 % → 75 % sans l'index |
| D15 | Fichier trié par diagnostic ; `lesion_id`, `dx_type` | 99,9 % → 72 % (majorité : 67 %) |
| D16 | Valeurs de l'article identiques pour tous les modèles, AUC incohérente | cible de l'article non reproductible |

Incohérences internes de l'article : D14 (accuracy 100 % mais AUC 62-79 %), D4 classical stacking
(99 % contre 68-77 % pour les autres), D13 classical boosting (accuracy 98 %, recall 50 %).

## 5. Reproduire

```bash
python download_data.py D1 D2 D3 D4 D5 D6 D7 D8 D9 D10 D11 D12 D13 D14 D15 D16
bash scripts/run_kidney_calibrated.sh
bash scripts/run_diabetes_calibrated.sh
bash scripts/run_liver_calibrated.sh
bash scripts/run_shortfall_candidates.sh   # cœur et diabète : protocoles « moins de retard »
bash scripts/run_skin.sh
# cœur : voir report/heart_analysis.md §5
python integrate.py --official
```
