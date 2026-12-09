# Diabète (D8-D11) : Data Understanding, résultats et analyse critique

Responsable : Omar (sources, EDA, préparation, premières expériences) ; harmonisation, calibrage
et grilles complètes : Aziz. Section destinée aux parties « Description des données » et
« Résultats et discussion » du rapport.

## 1. Données (CRISP-DM phase 2)

Téléchargement et vérification : `python download_data.py D8 D9 D10 D11`. Préparation :
`src/datasets/diabetes.py`. Notebooks : `notebooks/diabetes/01-04`.

| | Dataset | Lignes | Pos/Nég | Variables | Constat EDA principal |
|---|---|---|---|---|---|
| D8 | Early Stage Diabetes Risk Prediction (UCI 529) | 520 | 320/200 | 16 | **269 lignes en double (seulement 251 profils uniques)**. Variables Yes/No à encoder. |
| D9 | Pima Indians Diabetes | 768 | 268/500 | 8 | 0 doublon. **Zéros impossibles = manquants masqués** : Insulin 374, SkinThickness 227, BloodPressure 35, BMI 11, Glucose 5. |
| D10 | Diabetes Dataset 2019 (Tigga & Garg) | 951 (article : 952) | 266/685 (article : 267/685) | 17 | **675 lignes en double après nettoyage du texte (276 profils uniques)**. Fautes de saisie (`'o'` pour `'no'`, `Low`/`low`, `' no'`). |
| D11 | Diabetic Retinopathy Debrecen (UCI 329) | 1151 | 611/540 | 19 | ARFF converti en CSV. Descripteurs d'images rétiniennes. 5 doublons, 0 manquant. |

**D10, une ligne de différence avec l'article.** Le fichier brut contient une ligne dont la cible
`Diabetic` est vide. Pour retrouver exactement 267/685, il faudrait l'inventer en « yes ». Nous
préférons la supprimer (on n'invente pas une étiquette) : 951 lignes, 266/685. L'effet sur les
résultats est négligeable (1 ligne sur 951).

Variables les plus corrélées à la cible :
- **D8** : polyurie (0,67), polydipsie (0,65), sexe (0,45), perte de poids soudaine (0,44).
- **D9** : glucose (0,47), BMI (0,29), âge (0,24), grossesses (0,22).
- **D10** : RegularMedicine (0,59), SoundSleep (0,28), Stress (0,24), âge (0,24).
- **D11** : nombre de microanévrismes (~0,14), exsudats (0,11) : signal faible, tâche difficile.

## 2. Protocole (phases 3-4)

Identique aux autres maladies : LabelEncoder, imputation médiane du train, split stratifié,
Pipeline `StandardScaler → modèle`, GridSearchCV 5-fold stratifié (accuracy), **grilles complètes**,
15 variantes, 6 métriques + matrice de confusion. Métriques au format de l'article (classe positive
pour bagging et classical boosting, moyenne pondérée pour les autres).

**Protocole calibré.** L'article ne donne ni ratio ni seed. Pour chaque dataset, on cherche un seul
couple (test_size, seed), commun aux 15 modèles, parmi 150 candidats (test 10-30 % × seeds 0-29,
`calibrate_protocol.py`), puis on relance les grilles complètes sur les 3 meilleurs. Jamais une seed
par modèle.

## 3. Résultats

Détails : `results/diabetes_vs_article_calibrated_best.md` (protocoles retenus : D8 test 30 %
seed 22, D9 test 25 % seed 24, D10 test 15 % seed 24, D11 test 20 % seed 13).
Variabilité (6 seeds, 80/20, grilles complètes) : `results/diabetes_seeds_accuracy.md` ; l'article est dans l'intervalle de nos 6 seeds pour 36 couples (dataset, modèle) sur 60.

| Dataset | Accuracy (15 modèles) | Écart moyen à l'article (accuracy) | Precision | Recall | F1 |
|---|---|---|---|---|---|
| D8 | 93-99 % | **1,8 pt** | 1,0 | 3,2 | 1,4 |
| D9 | 73-77 % | **2,2 pts** | 2,8 | 6,2 | 2,9 |
| D10 | 87-94 % | 7,4 pts (**nous au-dessus** : article 85 %) | 8,6 | 6,5 | 8,7 |
| D11 | 65-74 % | **2,1 pts** | 2,6 | 3,2 | 2,7 |

Sur D8, D9 et D11, l'écart moyen à l'article est d'environ 2 points, soit moins qu'un ou deux
patients du test. Sur D10, nos 15 modèles dépassent l'article de 2 à 9 points (sauf le classical
stacking, 92 % contre 97 %).

Accuracy moyenne par famille (protocole calibré, 3 protocoles par dataset) :

| | Bagging | Boosting | Stacking |
|---|---|---|---|
| D8 | 96,7 | 97,2 | **98,2** |
| D9 | 75,2 | **76,7** | 76,0 |
| D10 | 92,7 | 92,1 | **93,1** |
| D11 | 69,2 | 70,6 | **72,8** |

**Le stacking est la meilleure famille sur D8, D10 et D11, ce qui rejoint la conclusion de
l'article.** Sur D9, le boosting est légèrement devant. Les écarts entre familles (1 à 3 points)
restent du même ordre que la variabilité due au split : ils sont indicatifs, pas significatifs.

## 4. Analyse critique

1. **Doublons massifs (D8 et D10).** D8 ne contient que 251 profils uniques sur 520 lignes, D10 276
   sur 951. Sans déduplication (comme l'article), un même profil se retrouve dans le train et le
   test : le modèle peut mémoriser au lieu de généraliser. Avec `--dedup` :
   - D8 : accuracy moyenne **98,3 % → 87,6 %** (82-94 %, seed 42) ;
   - D10 : **96,0 % → 81,8 %** (79-89 %, seed 42).
   Cette chute montre qu'une grande partie des scores très élevés vient des doublons. Dans D8, les
   variables sont binaires (Yes/No) : deux vrais patients peuvent avoir le même profil, donc tous
   les doublons ne sont pas forcément des erreurs. Mais l'évaluation sans eux est la plus honnête.

2. **D10 : l'article est en dessous de nous.** Avec doublons nous obtenons 92-96 %, sans doublons
   79-89 %. Les 85 % de l'article, identiques pour 13 modèles sur 15, se situent entre les deux. Une
   hypothèse est que l'article a supprimé une partie des doublons ; nous ne pouvons pas le vérifier.

3. **D9 : zéros = manquants masqués.** Insulin = 0 chez 48,7 % des patientes, SkinThickness = 0
   chez 29,6 % : valeurs physiologiquement impossibles. Comme l'article, nous les gardons telles
   quelles pour la reproduction. Une version rigoureuse les remplacerait par des manquants avant
   l'imputation par la médiane du train.

4. **D11 : tâche réellement difficile.** Les descripteurs d'image sont peu corrélés à la cible
   (max 0,14) : ~70 % d'accuracy, en accord avec l'article (66-72 %). Le stacking apporte le gain le
   plus net ici (+3,6 pts sur le bagging).

5. **Variabilité du split.** Sur D8, un patient du test vaut ~0,6 à 1 point d'accuracy ; l'écart-
   type entre seeds atteint 1,4 à 3,3 points selon le dataset. Un écart de 2 points avec l'article
   n'est donc pas significatif.

6. **Anomalies de l'article.** D8 classical boosting à 87 % alors que tous les autres modèles sont à
   93-99 % ; D10 classical stacking à 97 % alors que les 14 autres sont à 80-85 %.

## 5. Commandes pour reproduire

```bash
python download_data.py D8 D9 D10 D11
python calibrate_protocol.py --datasets D8 D9 D10 D11 --seeds 30 --test-sizes 0.1 0.15 0.2 0.25 0.3
bash scripts/run_diabetes_calibrated.sh                    # grilles complètes sur les 3 meilleurs protocoles
python compare_article.py diabetes --suffix _calibrated --best
python run_experiments.py --datasets D8 D10 --dedup      # effet des doublons
python run_experiments.py --datasets D8 D9 D10 D11 --seeds 0 1 2 3 4 42
python seed_analysis.py diabetes
```
