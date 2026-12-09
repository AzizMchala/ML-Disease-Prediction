# Maladies rénales (D12-D14) : Data Understanding, résultats et analyse critique

Responsable : Rami (EDA, préparation, premières expériences) ; harmonisation, calibrage et
analyse de fuite D14 : Aziz. Section destinée aux parties « Description des données » et
« Résultats et discussion » du rapport.

## 1. Données (CRISP-DM phase 2)

Téléchargement : `python download_data.py D12 D13 D14`. Préparation : `src/datasets/kidney.py`.
Notebooks EDA exécutés : `notebooks/kidney/01_eda_D12.ipynb`, `01_eda_D13.ipynb`, `01_eda_D14.ipynb`.

| | Dataset (Kaggle) | Lignes | Pos/Nég | Variables | Constat EDA principal |
|---|---|---|---|---|---|
| D12 | Chronic Kidney Disease (mansoordaku/ckdisease) | 400 | 250/150 | 24 | 1012 valeurs manquantes ; texte bruité (`\tckd`, `?`) ; `pcv`, `wc`, `rc` stockés en texte |
| D13 | Chronic Kidney Disease (abhia1999) | 400 | 250/150 | 13 | Version nettoyée de D12 (0 manquant, 0 doublon) |
| D14 | Kidney Stone (harshghadiya/kidneystone) | 90 | 45/45 | 6 + index | **Fichier trié par classe** (45 « 0 » puis 45 « 1 ») avec la colonne d'index `Unnamed: 0` |

Préparation :
- **D12** : suppression des tabulations et espaces parasites, `?` → manquant, `pcv/wc/rc` convertis
  en numériques, suppression de `id`, cible `ckd = 1`, `notckd = 0`. Imputation par la médiane du train.
- **D13** : cible `Class` déjà en 0/1, aucune transformation.
- **D14** : l'index d'export est conservé sous le nom `row_id` pour reproduire l'article
  (voir §4.1). La variante honnête l'enlève (`--drop row_id`).

**Écart avec le tableau 2 de l'article (D12).** L'article indique 150 positifs / 250 négatifs ;
le fichier contient 250 `ckd` et 150 `notckd`. Il s'agit d'une inversion dans le tableau de
l'article : nous gardons la convention médicale (malade = 1).

Variables les plus liées à la cible : D12/D13 `hemo` (hémoglobine), `pcv`, `sc` (créatinine),
`sg` (densité urinaire), `al` (albumine). Ce sont des marqueurs cliniques classiques de
l'insuffisance rénale, pas des identifiants. Test de fuite (Rami) : sans `sc`, `hemo` et `sg`,
l'accuracy moyenne de D12 passe seulement de 99,3 % à 97,8 % → signal clinique réel, pas fuite.

## 2. Protocole (phases 3-4)

Identique au cœur : LabelEncoder, imputation médiane du train, split stratifié, Pipeline
`StandardScaler → modèle`, GridSearchCV 5-fold stratifié (scoring accuracy), 15 variantes,
6 métriques + matrice de confusion. Métriques au format de l'article : classe positive pour la
famille bagging et le classical boosting, moyenne pondérée pour les autres (`ARTICLE_WEIGHTED_MODELS`).

**Protocole calibré.** L'article ne donne ni ratio ni seed. Pour chaque dataset, on cherche un seul
couple (test_size, seed), commun aux 15 modèles, parmi 150 candidats (test 10/15/20/25/30 % ×
seeds 0-29) avec `calibrate_protocol.py`, puis on relance les grilles complètes sur les 3 meilleurs
(`--tag _calibrated`). On ne choisit jamais une seed par modèle.

## 3. Résultats

Détails : `results/kidney_vs_article_calibrated_best.md` (protocole retenu : test 10 %, seed 3
pour D12 et D13, seed 0 pour D14) ; variabilité sur 6 seeds : `results/kidney_seeds_*.md`.

| Dataset | Accuracy moyenne (15 modèles) | Écart moyen à l'article (accuracy) | Precision | Recall | F1 |
|---|---|---|---|---|---|
| D12 | **100 %** | **0,0 pt** | 0,0 | 0,0 | 0,0 |
| D13 | **100 %** | **0,6 pt** | 0,7 | 3,8 | 0,6 |
| D14 (comme l'article, avec `row_id`) | **100 %** | **2,5 pts** | 2,9 | 3,3 | 3,3 |
| D14 honnête (`--drop row_id`, 6 seeds) | 75 % (50-89 %) | | | | |

**93 % des cases d'accuracy sont à ±3 points de l'article, et sur les 45 cases nous sommes égaux
ou supérieurs à l'article.** Les seuls écarts viennent de valeurs de l'article inférieures à 100 %
(ex. classical boosting D14 : 72 %), alors que tous nos modèles atteignent 100 %.

Sur 6 seeds avec split 80/20 (`results/kidney_results.csv`), D12 et D13 restent à 99-100 %
(écart-type 0,4 et 1,0 pt) : leur performance ne dépend pas du protocole choisi.

## 4. Analyse critique

1. **D14 : fuite par l'index (découverte majeure).** Le fichier Kaggle est trié par classe et
   contient l'index d'export `Unnamed: 0`. L'article annonce **7 attributs** pour D14, soit les 6
   variables médicales + cet index. Or l'index révèle la classe (index < 45 → classe 0) : un simple
   arbre de décision atteint 100 %. En gardant l'index, nous retrouvons les 100 % de l'article ;
   sans lui, l'accuracy tombe à **75 % en moyenne (50-89 % selon seed et modèle)**. Les 100 % de
   l'article sur D14 ne mesurent donc pas la capacité à détecter un calcul rénal.

2. **Incohérences internes de l'article sur D14.** L'article donne 100 % d'accuracy mais une AUC de
   62-79 % et une AUPRC de 40-68 % pour les mêmes modèles. C'est mathématiquement impossible : un
   classifieur parfait sur le test a forcément AUC = AUPRC = 100 %. Ces colonnes viennent
   probablement d'une autre exécution. Nos écarts AUC/AUPRC sur D14 (30,7 et 52,1 pts) ne sont donc
   pas des erreurs de reproduction. De même, D13 classical boosting : accuracy 98 % mais recall 50 %.

3. **D12 / D13 : performances quasi parfaites et légitimes.** D13 est la version nettoyée de D12.
   Les variables les plus prédictives (hémoglobine, créatinine, densité urinaire) sont les critères
   diagnostiques de la maladie rénale chronique : la tâche est réellement facile. Le retrait de ces
   variables ne fait perdre que 0,4 à 1,5 pt.

4. **Petits échantillons.** D14 n'a que 90 lignes : avec 10 % de test, 9 patients ; un patient =
   11 points d'accuracy. Le résultat honnête de D14 doit être lu comme un intervalle (50-89 %).

5. **Hypothèses documentées.** D13 `Class = 1` = malade (cohérent avec 250/150 de l'article) ;
   D14 `target = 1` = présence d'un calcul (la description Kaggle parle d'une cible continue alors
   que le fichier est binaire).

## 5. Commandes pour reproduire

```bash
python download_data.py D12 D13 D14
python calibrate_protocol.py --datasets D12 D13 D14 --seeds 30 --test-sizes 0.1 0.15 0.2 0.25 0.3
python run_experiments.py --datasets D12 --test-size 0.1 --seeds 17 14 3 --tag _calibrated
python run_experiments.py --datasets D13 --test-size 0.1 --seeds 3 20 --tag _calibrated
python run_experiments.py --datasets D13 --test-size 0.15 --seeds 17 --tag _calibrated
python run_experiments.py --datasets D14 --test-size 0.1 --seeds 0 --tag _calibrated
python run_experiments.py --datasets D14 --drop row_id --seeds 0 1 2 3 4 42   # variante honnête
python compare_article.py kidney --suffix _calibrated --best
python run_experiments.py --datasets D12 D13 --seeds 0 1 2 3 4 42              # variabilité
python seed_analysis.py kidney
```
