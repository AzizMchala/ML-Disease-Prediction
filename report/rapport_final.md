---
title: "Apprentissage par ensemble pour la prédiction de maladies : reproduction et analyse critique de Mahajan et al. (2024)"
authors: "Aziz Mchala (maladies cardiaques, intégration), Fedi Aguerbaoui (foie), Omar Jebali (diabète), Rami Aggoun (rein), Khalil Ben Ezzine et Elyesse Ben Moussa (peau)"
---

# Apprentissage par ensemble pour la prédiction de maladies

Reproduction et analyse critique de Mahajan et al. (2024), A comparative evaluation of machine
learning ensemble approaches for disease prediction using multiple datasets, Health and
Technology 14, 597-613.

Équipe : Aziz Mchala (maladies cardiaques, D1-D4, intégration), Fedi Aguerbaoui (maladies du foie, D5-D7),
Omar Jebali (diabète, D8-D11), Rami Aggoun (maladie rénale, D12-D14), Khalil Ben Ezzine et Elyesse Ben Moussa
(maladies de la peau, D15-D16).

Code, données de résultats et notebooks : dépôt GitHub `AzizMchala/ML-Disease-Prediction`,
branche `main`. Toutes les valeurs de ce rapport sont regénérées par `python integrate.py
--official` et `python scripts/make_report_figures.py`.

---

## Introduction générale

**Problématique.** Le diagnostic précoce des maladies chroniques (cardiaques, hépatiques,
diabète, rénales, dermatologiques) repose de plus en plus sur des données cliniques tabulaires :
analyses sanguines, mesures physiologiques, questionnaires. Un modèle unique (arbre de décision,
régression logistique) est souvent instable sur ces petits jeux de données bruités. Les méthodes
d'apprentissage par ensemble combinent plusieurs modèles pour réduire la variance (bagging),
le biais (boosting) ou exploiter leur complémentarité (stacking).

**Contexte et motivation.** L'article de référence compare 15 variantes d'ensemble sur 16 jeux de
données publics couvrant 5 familles de maladies, et conclut que le stacking est la famille la plus
performante. Reproduire une telle étude permet de vérifier si ses conclusions tiennent, de
comprendre les méthodes en les implémentant, et d'identifier les pièges méthodologiques propres
aux données médicales publiques.

**Objectifs du projet.**

1. Implémenter les 15 variantes d'ensemble de l'article dans un pipeline Python unique et
   reproductible.
2. Reproduire les résultats de l'article (accuracy, precision, recall, F1, AUC, AUPRC, RPI) sur
   les 16 jeux de données, chaque membre étant responsable d'une famille de maladies.
3. Analyser de façon critique les écarts, les fuites de données et les limites du protocole.

La démarche suit la méthodologie CRISP-DM (section 3.1), choisie par l'équipe parmi CRISP-DM,
KDD, SEMMA et TDSP parce qu'elle couvre tout le cycle du projet, de la compréhension métier au
déploiement, et se découpe naturellement par maladie.

## Chapitre 1 : État de l'art

Ce chapitre présente l'article de référence, ses apports et ce qu'il laisse dans l'ombre, puis les travaux fondateurs des méthodes d'ensemble étudiées et la notion de fuite de données, centrale dans notre analyse.

### 1.1 L'article de référence

Mahajan et al. (2024) évaluent trois familles d'ensembles :

- **Bagging** : classical bagging, decision tree (référence), dagging, random forest, extra
  trees, random subspace.
- **Boosting** : classical boosting (gradient boosting), AdaBoost, CatBoost, XGBoost, LightGBM,
  LogitBoost.
- **Stacking** : classical stacking, two-level stacking, multi-level stacking.

Les modèles sont réglés par GridSearchCV en validation croisée 5-fold (modèle de plus haute
accuracy retenu) et évalués sur six métriques. Pour comparer les modèles sur l'ensemble des
datasets, les auteurs définissent le Relative Performance Index :
RPI = Σ (aᵢ − mᵢ) / d, où aᵢ est la performance du modèle sur le dataset i, mᵢ la plus faible
performance observée sur ce dataset et d le nombre de datasets. Ils complètent par un « best
count » (nombre de datasets où un modèle est le meilleur). Leur conclusion : le stacking, en
particulier le multi-level stacking, obtient les meilleurs résultats globaux.

**Ce que l'article ne précise pas** (et qu'il a fallu reconstruire) : le ratio train/test et la
graine aléatoire, les grilles d'hyperparamètres, les modèles de base des stackings et du dagging,
le traitement des doublons et des valeurs manquantes codées, et la convention de calcul de
precision/recall (classe positive ou moyenne pondérée).

### 1.2 Travaux fondateurs des méthodes étudiées

- **Bagging** (Breiman, 1996) : entraîner des modèles sur des échantillons bootstrap et voter,
  pour réduire la variance d'apprenants instables.
- **Random forest** (Breiman, 2001) : bagging d'arbres avec tirage aléatoire des variables à
  chaque nœud ; extra trees (Geurts et al., 2006) : seuils de coupure aléatoires.
- **Random subspace** (Ho, 1998) : chaque modèle voit un sous-ensemble des variables.
- **Dagging** (Ting et Witten, 1997) : modèles entraînés sur des partitions disjointes des données.
- **AdaBoost** (Freund et Schapire, 1997) : repondération itérative des exemples mal classés.
- **Gradient boosting** (Friedman, 2001) et LogitBoost (Friedman, Hastie et Tibshirani,
  2000) : boosting vu comme une descente de gradient sur une perte (logistique pour LogitBoost).
- **XGBoost** (Chen et Guestrin, 2016), LightGBM (Ke et al., 2017) et CatBoost
  (Prokhorenkova et al., 2018) : implémentations régularisées et optimisées du gradient boosting.
- **Stacking** (Wolpert, 1992) : un méta-modèle apprend à combiner les prédictions de modèles
  de base hétérogènes.

### 1.3 Fuites de données et reproductibilité

Kaufman et al. (2012) formalisent la fuite de données (leakage) : une information
indisponible au moment de la prédiction, ou qui encode la cible, se retrouve dans les variables
ou dans le découpage. Les jeux de données publics de Kaggle sont particulièrement exposés
(doublons, identifiants, fichiers triés). Cette notion est centrale dans notre analyse (section 6.3).

## Chapitre 2 : Description des jeux de données

Ce chapitre décrit les 16 jeux de données utilisés, leurs variables et leurs classes, ainsi que les constats de l'analyse exploratoire menée par chaque membre de l'équipe.

Les 16 jeux de données proviennent de Kaggle et de l'UCI. Ils sont téléchargés automatiquement
par `python download_data.py D1 ... D16`, qui vérifie la taille et la répartition des classes
face au tableau 2 de l'article. Chaque membre a réalisé une analyse exploratoire par dataset
(`notebooks/<maladie>/`) : structure, cible, valeurs manquantes réelles et codées, doublons,
distributions, valeurs aberrantes, corrélations. Le tableau 2.1 résume leurs caractéristiques.

| Dataset | Maladie | Nom | Lignes | Variables | Effectifs des classes | Doublons | Manquants |
|---|---|---|---|---|---|---|---|
| D1 | Cœur | Heart Disease Dataset (Comprehensive) | 1190 | 11 | 629/561 | 272 | 0 (172 cholestérol = 0) |
| D2 | Cœur | Heart attack possibility (Cleveland) | 303 | 13 | 165/138 | 1 | 0 (codés : `ca`=4, `thal`=0) |
| D3 | Cœur | Heart Disease Dataset (johnsmith88) | 1025 | 13 | 526/499 | 723 | 0 |
| D4 | Cœur | Heart Failure Prediction | 299 | 12 | 96/203 | 0 | 0 |
| D5 | Foie | Liver Disorders (BUPA) | 345 | 6 | 200/145 | 4 | 0 |
| D6 | Foie | Indian Liver Patient (ILPD) | 583 | 10 | 167/416 | 13 | 4 |
| D7 | Foie | COVID-19 Effect on Liver Cancer | 450 | 26 | 310/140 | 0 | 3894 |
| D8 | Diabète | Early Stage Diabetes Risk Prediction | 520 | 16 | 320/200 | 269 | 0 |
| D9 | Diabète | Pima Indians Diabetes | 768 | 8 | 268/500 | 0 | 0 (zéros impossibles) |
| D10 | Diabète | Diabetes Dataset 2019 | 951 | 17 | 266/685 | 675 | 3 |
| D11 | Diabète | Diabetic Retinopathy Debrecen | 1151 | 19 | 611/540 | 5 | 0 |
| D12 | Rein | Chronic Kidney Disease | 400 | 24 | 250/150 | 0 | 1012 |
| D13 | Rein | Chronic Kidney Disease (nettoyé) | 400 | 13 | 250/150 | 0 | 0 |
| D14 | Rein | Kidney Stone | 90 | 6 + index | 45/45 | 0 | 0 |
| D15 | Peau | HAM10000 (métadonnées) | 10015 | 6 | 7 classes (`nv` 67 %) | 0 | 57 |
| D16 | Peau | Dermatology (UCI) | 366 | 34 | 6 classes | 0 | 8 |

Tableau : Caractéristiques des 16 jeux de données.

Effectifs des deux classes (multiclasse : nombre de classes). Toutes les tailles correspondent
au tableau 2 de l'article, sauf D10 (951 lignes au lieu de 952 : une ligne sans étiquette est
supprimée plutôt qu'inventée).

**Constats principaux de l'exploration** (détails dans les rapports par maladie, `report/`) :

- **Doublons massifs** : D3 est une copie dupliquée de D2 (ses 302 lignes uniques sont les 302
  patients de D2) ; D8 ne contient que 251 profils uniques sur 520, D10 276 sur 951.
- **Valeurs manquantes codées par 0** : cholestérol = 0 (D1), insuline = 0 chez 48,7 % des
  patientes et épaisseur cutanée = 0 chez 29,6 % (D9).
- **Variables connues après l'événement** : `time` (durée du suivi) dans D4 ; survie, traitement
  et délais dans D7.
- **Fichiers triés par classe** : D14 (45 sains puis 45 malades, avec la colonne d'index) et D15
  (trié par diagnostic, 25 blocs consécutifs).
- **Déséquilibre** : D4 (32 % de positifs), D6 (la règle « toujours malade » donne 71,4 %), D15
  (`nv` = 67 %).
- **Conventions de l'article** : le tableau 2 inverse les classes de D12 (150/250 au lieu de
  250/150) ; pour D6, l'article prend la classe « non malade » (167) comme positive.

## Chapitre 3 : Méthodologie

Ce chapitre explique la démarche suivie : la méthodologie CRISP-DM, la préparation des données, les 15 modèles d'ensemble et la justification de nos choix.

### 3.1 CRISP-DM

Le tableau 3.1 montre comment chacune des six phases de CRISP-DM a été mise en œuvre.

| Phase | Ce que nous avons fait | Où |
|---|---|---|
| 1. Compréhension du métier | Objectif : prédire la maladie et comparer les ensembles ; critère : reproduire l'article puis l'analyser | introduction générale, `README.md` |
| 2. Compréhension des données | 16 notebooks EDA, contrôle face au tableau 2 de l'article | `notebooks/`, chapitre 2 |
| 3. Préparation des données | Nettoyage par dataset, encodage, imputation sans fuite, découpage stratifié | `src/datasets/`, `src/preprocessing.py` |
| 4. Modélisation | 15 variantes, GridSearchCV 5-fold | `src/models.py` |
| 5. Évaluation | 6 métriques, matrices de confusion, RPI, best count, comparaison à l'article, variantes sans fuite | `src/evaluate.py`, `results/` |
| 6. Déploiement | Pipeline reproductible, une commande par étape, intégration de l'équipe | `run_experiments.py`, `integrate.py` |

Tableau : Mise en œuvre des phases CRISP-DM dans le projet.

### 3.2 Préparation des données

1. **Nettoyage spécifique** à chaque dataset (espaces et tabulations, `?` → manquant, conversions
   numériques, encodage de la cible), déclaré dans `src/datasets/<maladie>.py`.
2. **Encodage** des variables catégorielles par `LabelEncoder`.
3. **Découpage stratifié** train/test, qui conserve la proportion des classes.
4. **Imputation par la médiane calculée sur le train seul**, appliquée ensuite au test, pour
   qu'aucune information du test ne fuie vers l'apprentissage.
5. **Normalisation** `StandardScaler` placée dans un `Pipeline` sklearn : elle est réapprise
   sur chaque pli de validation croisée.

Pour reproduire l'article, les doublons sont conservés (l'article ne mentionne pas leur
suppression). Chaque fuite reproduite est accompagnée d'une variante honnête (`--dedup`,
`--drop <colonne>`).

### 3.3 Les 15 modèles

Le tableau 3.2 liste les 15 variantes de l'article et leur implémentation.

| Famille | Modèle | Implémentation |
|---|---|---|
| Bagging | Classical bagging | `BaggingClassifier` d'arbres |
| | Decision tree | `DecisionTreeClassifier` (référence) |
| | Dagging | implémenté : arbres sur partitions disjointes stratifiées, vote des probabilités |
| | Random forest | `RandomForestClassifier` |
| | Extra trees | `ExtraTreesClassifier` |
| | Random subspace | `BaggingClassifier(bootstrap=False, bootstrap_features=True)` |
| Boosting | Classical boosting | `GradientBoostingClassifier` |
| | AdaBoost | `AdaBoostClassifier` (SAMME), profondeur de l'arbre de base réglée |
| | CatBoost / XGBoost / LightGBM | bibliothèques officielles |
| | LogitBoost | implémenté : boosting de régression sur la perte logistique, un-contre-tous en multiclasse |
| Stacking | Classical stacking | arbre, k-NN, SVM, Naive Bayes → régression logistique |
| | Two-level stacking | random forest, extra trees, XGBoost, AdaBoost → régression logistique sur les probabilités |
| | Multi-level stacking | deux stackings (modèles simples / ensembles) → régression logistique |

Tableau : Les 15 variantes d'ensemble et leur implémentation.

Dagging et LogitBoost n'existent pas dans sklearn : nous les avons implémentés en respectant
l'interface sklearn (`fit`, `predict_proba`), ce qui permet de les utiliser dans les mêmes
pipelines et grilles.

### 3.4 Justification des choix

- **GridSearchCV 5-fold stratifié, scoring accuracy** : c'est le protocole de l'article (section
  2.4) ; la stratification évite des plis sans classe minoritaire sur les petits datasets.
- **Grilles d'hyperparamètres** : l'article ne les donne pas. Nous avons choisi des grilles
  courtes autour des valeurs usuelles (nombre d'estimateurs, profondeur, taux d'apprentissage,
  régularisation du méta-modèle). Deux élargissements, appliqués à tous les datasets : la
  profondeur de l'arbre de base d'AdaBoost (indispensable en multiclasse : avec des souches,
  AdaBoost plafonnait à 79 % sur D16 contre 96,8 % ensuite) et des grilles plus fines pour l'arbre
  de décision et le dagging.
- **Convention de métriques** : l'analyse des tableaux de l'article montre que precision, recall
  et F1 sont calculés sur la classe positive pour la famille bagging et le classical boosting, et
  en moyenne pondérée (« weighted avg ») pour les autres boostings et les stackings (pour ces
  derniers, le recall est toujours égal à l'accuracy). Nous calculons les deux et comparons avec
  la même convention (`ARTICLE_WEIGHTED_MODELS`).

## Chapitre 4 : Implémentation

Ce chapitre présente les outils et bibliothèques utilisés, l'architecture du code et les choix techniques qui ont permis à six membres de travailler sur un pipeline commun.

**Outils.** Python 3.9, scikit-learn 1.5.2, XGBoost 2.1.4, LightGBM 4.6.0, CatBoost 1.2.7,
pandas 2.2.3, NumPy 1.26.4, matplotlib 3.9.2, Jupyter (`requirements.txt`).

**Architecture du dépôt.**

```
src/config.py            constantes communes : graine, CV, liste des modèles et métriques
src/datasets/<maladie>.py déclaration et nettoyage des datasets (un fichier par membre)
src/preprocessing.py     encodage, imputation sans fuite, découpage stratifié
src/models.py            15 modèles + grilles (Dagging et LogitBoost implémentés)
src/evaluate.py          métriques, conventions de l'article, RPI, best count, choix du protocole
download_data.py         téléchargement et vérification face au tableau 2 de l'article
run_experiments.py       entraînement + évaluation -> results/<maladie>_results*.csv
calibrate_protocol.py    recherche du protocole (ratio de test, graine) non publié
compare_article.py       tableaux « nous / article » par maladie
seed_analysis.py         variabilité sur 6 graines
integrate.py             intégration de l'équipe, tableaux 15 et 16 (RPI, best count)
notebooks/<maladie>/     analyses exploratoires (CRISP-DM phase 2)
report/                  rapports par maladie, synthèse, ce rapport et ses figures
scripts/                 commandes exactes de chaque campagne d'expériences
```

**Choix techniques.**

- Un registre de datasets : chaque membre déclare ses fichiers, sa cible et sa
  transformation sans toucher au reste du code. C'est ce qui a permis le travail en parallèle
  sur 5 branches Git puis leur fusion.
- Un format de résultats commun (une ligne par dataset × modèle × graine × ratio) avec les
  6 métriques, leurs versions pondérées, la matrice de confusion et les meilleurs
  hyperparamètres. Les fichiers fusionnent sans conflit et l'intégration est automatique.
- Des options d'analyse critique dans le même script : `--dedup`, `--drop`, `--seeds`,
  `--test-size`, `--tag`.
- **Travail d'équipe Git** : une branche par membre (`feature/heart-aziz`, `feature/liver-fedi`,
  `feature/diabete-omar`, `feature/kidney-rami`, `feature/skin-elyesse`, branche commune du
  binôme Khalil Ben Ezzine et Elyesse Ben Moussa), fusionnées dans
  `main` après revue (correction d'un fichier inversé, harmonisation des conventions).

## Chapitre 5 : Expérimentations

Ce chapitre décrit le protocole expérimental, la reconstruction du découpage non publié par l'article, les grilles d'hyperparamètres et les expériences d'analyse critique.

### 5.1 Protocole

1. Découpage stratifié train/test (ratio et graine : voir 6.2).
2. GridSearchCV 5-fold stratifié sur le train (scoring accuracy).
3. Évaluation du meilleur modèle sur le test : accuracy, precision, recall, F1, AUC, AUPRC,
   matrice de confusion. Multiclasse (D15, D16) : moyennes pondérées, AUC un-contre-tous, AUPRC
   macro.
4. Comparaison case par case à l'article (tableaux 3 à 14) et calcul du RPI et du best count.

### 5.2 Reconstruction du protocole de l'article

L'article ne publie ni ratio train/test ni graine. Comme un seul patient vaut 1,6 point
d'accuracy sur un test de 61 patients, le choix du découpage change les résultats de plusieurs
points. Nous avons donc procédé en deux étapes :

1. **Calibrage** (`calibrate_protocol.py`) : pour chaque dataset, 150 à 180 découpages candidats
   (ratio de test 10, 15, 20, 25, 30, 33 % × graines 0 à 29), évalués rapidement.
2. **Grilles complètes** sur les meilleurs candidats, puis choix d'un seul découpage par
   dataset, commun aux 15 modèles : celui qui laisse le moins de retard sous l'article sur
   accuracy, precision, recall et F1, puis le plus petit écart (`src.evaluate.choose_protocol`).

**Règle d'intégrité.** Nous ne choisissons jamais une graine différente par modèle : ce serait
sélectionner les meilleurs résultats a posteriori. Comme le découpage retenu est lui-même choisi
en regardant le test, ses scores sont optimistes ; c'est pourquoi nous publions à côté la
**variabilité sur 6 graines** (0, 1, 2, 3, 4, 42) avec un découpage 80/20 fixe.

### 5.3 Hyperparamètres (grilles complètes)

Le tableau 5.1 donne les grilles explorées par GridSearchCV pour chaque modèle.

| Modèle | Grille |
|---|---|
| Classical bagging | n_estimators ∈ {10, 50, 100}, max_samples ∈ {0,5 ; 0,8 ; 1} |
| Decision tree | criterion ∈ {gini, entropy}, max_depth ∈ {None, 3, 5, 7, 10}, min_samples_split ∈ {2, 5, 10}, min_samples_leaf ∈ {1, 2, 4} |
| Dagging | n_estimators ∈ {3, 5, 10}, profondeur des arbres ∈ {None, 3, 5, 10} |
| Random forest / Extra trees | n_estimators ∈ {100, 300}, max_depth ∈ {None, 5, 10}, max_features ∈ {sqrt, log2} |
| Random subspace | n_estimators ∈ {10, 50, 100}, max_features ∈ {0,5 ; 0,7} |
| Classical boosting | n_estimators ∈ {50, 100, 200}, learning_rate ∈ {0,01 ; 0,1}, max_depth ∈ {2, 3} |
| AdaBoost | n_estimators ∈ {50, 100, 200}, learning_rate ∈ {0,1 ; 0,5 ; 1}, profondeur de base ∈ {1, 2, 3} |
| CatBoost | iterations ∈ {200, 500}, depth ∈ {4, 6}, learning_rate ∈ {0,03 ; 0,1} |
| XGBoost | n_estimators ∈ {100, 300}, max_depth ∈ {3, 5}, learning_rate ∈ {0,05 ; 0,1}, subsample ∈ {0,8 ; 1} |
| LightGBM | n_estimators ∈ {100, 300}, num_leaves ∈ {15, 31}, learning_rate ∈ {0,05 ; 0,1} |
| LogitBoost | n_estimators ∈ {50, 100, 200}, learning_rate ∈ {0,1 ; 0,5}, max_depth ∈ {1, 2} |
| Classical stacking | C du méta-modèle ∈ {0,1 ; 1 ; 10}, k du k-NN ∈ {5, 9} |
| Two-level stacking | C ∈ {0,1 ; 1 ; 10}, arbres de la random forest ∈ {100, 300} |
| Multi-level stacking | C ∈ {0,1 ; 1 ; 10} |

Tableau : Grilles d'hyperparamètres explorées par GridSearchCV.

### 5.4 Expériences d'analyse critique

- **Sensibilité au découpage** : 6 graines sur tous les datasets (`results/_seeds.md`).
- **Doublons** : relance sans doublons (`--dedup`) sur D1, D3, D6, D8, D10.
- **Fuites** : relance sans la variable suspecte : D4 sans `time`, D7 sans 19 colonnes
  post-diagnostic ou structurelles, D14 sans l'index, D15 sans position de ligne ni `lesion_id`
  (plus la cascade d'ablations d'Elyesse Ben Moussa).
- **Variables cliniques fortes** : D12/D13 sans créatinine, hémoglobine et densité urinaire.

## Chapitre 6 : Résultats et discussion

Ce chapitre présente nos résultats, les compare à ceux de l'article, interprète les écarts restants et discute les fuites de données, la comparaison des familles d'ensembles et les matrices de confusion.

### 6.1 Comparaison globale à l'article

La figure 6.1 compare, pour chaque dataset, l'accuracy moyenne des 15 modèles à celle de
l'article ; l'écart en points est indiqué au-dessus de chaque paire de barres.

![Accuracy moyenne des 15 modèles par dataset, comparée à l'article.](figures/fig1_accuracy_vs_article.png)

- L'accuracy moyenne des 15 modèles égale ou dépasse celle de l'article sur 15 datasets sur
  16 ; le seul en dessous est D15 (99,85 % contre 99,87 %, −0,02 point). Plus gros gains : D10
  (+11,2 points), D5 (+7,0), D2 (+6,0), D11 (+5,0).
- **97 % des 240 cases d'accuracy** (16 datasets × 15 modèles) sont au-dessus de l'article ou à
  moins de 3 points en dessous.
- Cases sous l'article : 15 sur 240 en accuracy (8 de plus de 3 points), 31 en precision, 32 en
  recall, 23 en F1.

La figure 6.2 détaille cet écart pour chacune des 240 cases : le bleu indique un résultat
au-dessus de l'article, le rouge un résultat en dessous.

![Écart d'accuracy (nous moins article, en points) pour chaque dataset et chaque modèle.](figures/fig2_delta_heatmap.png)

Les tableaux complets, case par case et pour les 6 métriques, sont fournis dans le dépôt
(dossier `results/summary/` et fichiers `vs_article` de chaque maladie).

### 6.2 Interprétation des écarts restants

Le tableau 6.1 liste les 8 cases d'accuracy à plus de 3 points sous l'article.

| Dataset | Modèle | Nous / article (%) | Interprétation |
|---|---|---|---|
| D4 | two-level stacking | 73,3 / 91 | Anomalie de l'article : ses 13 autres modèles sont à 68-77 % |
| D4 | classical stacking | 83,3 / 99 | Idem ; 99 % n'est atteignable qu'avec la variable `time` (fuite) |
| D6 | AdaBoost | 71,2 / 80 | Signal faible (« toujours malade » = 71,4 %) ; maximum 78 % sur 150 découpages |
| D2 | decision tree | 78,3 / 87 | Un arbre seul, 46 patients en test (1 patient = 2,2 points) |
| D1 | decision tree | 86,6 / 92 | Variance d'un modèle non agrégé |
| D6 | classical stacking | 71,2 / 76 | Le stacking prédit presque toujours la classe majoritaire |
| D6 | logitboost | 72,6 / 77 | Signal faible de D6 |
| D4 | CatBoost | 70,0 / 73 | 30 patients en test : 1 patient = 3,3 points |

Tableau : Cases d'accuracy à plus de 3 points sous l'article et leur interprétation.

Les écarts de precision et de recall restants sont pour la plupart des arbitrages : sur D9 par
exemple, notre precision dépasse celle de l'article (0,70 contre 0,62) et notre recall est plus
bas (0,61 contre 0,67), pour un F1 proche. Les égaliser demanderait de déplacer le seuil de
décision, ce que l'article ne décrit pas.

Plusieurs valeurs de l'article sont incohérentes entre elles :

- D14 et D7 : accuracy de 100 % mais AUC de 62-79 % (D14) et 94-99 % (D7). Un classifieur parfait
  sur le test a forcément une AUC de 100 %.
- D13 : classical boosting à 98 % d'accuracy mais 50 % de recall.
- D16 : les 15 modèles ont exactement les mêmes valeurs (accuracy 96 %, precision 0,92 ≈ 0,96²,
  AUC 0,89), ce qui ressemble à une prédiction dégénérée. Avec la vraie cible (6 maladies), nous
  obtenons la même accuracy mais des AUC cohérentes (97-100 %).

**Variabilité.** Avec un découpage 80/20 fixe et 6 graines, l'écart-type entre graines atteint
3,7 points (D2), 5,0 points (D5) et 8,4 points (D14 sans fuite). Une différence de 2 à 3 points
entre deux modèles, ou entre nous et l'article, n'est donc pas significative sur ces petits
jeux de test.

### 6.3 Fuites de données : ce que mesurent vraiment les scores parfaits

La figure 6.3 compare, pour chaque fuite découverte, l'accuracy moyenne obtenue avec la fuite
(comme dans l'article) et sans elle.

![Accuracy moyenne avec et sans chaque fuite de données.](figures/fig4_leak_effects.png)

Les scores de 98 à 100 % de l'article sur plusieurs datasets ne mesurent pas la capacité à
diagnostiquer :

- **D3** est D2 dupliqué : un même patient est à la fois dans le train et dans le test.
- **D8, D10** : plus de la moitié des lignes sont des doublons. Le modèle reconnaît des profils
  déjà vus.
- **D4** : `time` est la durée du suivi, connue après le décès ou la fin du suivi. L'article n'est
  reproduit que sans cette variable (13 modèles sur 15 dans son intervalle).
- **D7** : les colonnes de stade HCC/ICC ne sont remplies que pour un type de cancer ; une seule
  colonne suffit à un arbre de profondeur 3 pour obtenir 99,8 à 100 %.
- **D14** : le fichier est trié par classe et l'article garde l'index d'export (son « 7e
  attribut ») : l'index révèle la classe.
- **D15** : le fichier HAM10000 est trié par diagnostic ; la position de la ligne seule donne
  99,8 %. Sans elle et sans `lesion_id`, les métadonnées (âge, sexe, localisation, type de
  confirmation) donnent 72 %, à peine plus que la classe majoritaire (67 %).

À l'inverse, les scores de 100 % sur D12 et D13 sont légitimes : les variables les plus
prédictives (hémoglobine, créatinine, densité urinaire) sont les critères diagnostiques de la
maladie rénale chronique, et les retirer ne coûte que 0,4 à 1,5 point.

### 6.4 Comparaison des familles d'ensembles

La figure 6.4 donne le RPI de chaque modèle, chez nous et dans l'article ; le tableau 6.2 le
résume par famille.

![Relative Performance Index (accuracy) par modèle, nous et article.](figures/fig3_rpi_models.png)

| Famille | RPI moyen (nous) | RPI moyen (article) |
|---|---|---|
| Bagging | 0,027 | 0,076 |
| Boosting | 0,037 | 0,068 |
| Stacking | 0,035 | 0,094 |

Tableau : RPI moyen (accuracy) par famille d'ensemble.

**La conclusion de l'article n'est retrouvée qu'en partie.** Les ensembles avancés (boosting
moderne et stacking) dominent bien le bagging et l'arbre seul, mais chez nous le boosting et le
stacking sont à égalité (0,037 contre 0,035), et les meilleurs modèles individuels sont XGBoost,
le classical stacking, le classical boosting et AdaBoost. Par dataset, la famille de meilleure accuracy
moyenne est le boosting sur 7 datasets (D1, D4, D5, D6, D9, D11, D16), le stacking sur 4 (D2, D3,
D10, D15) et le bagging sur les 5 autres, tous à 99,7-100 % (D7, D8, D12, D13, D14). Nos RPI sont plus faibles que ceux
de l'article parce que nos modèles sont plus proches les uns des autres : le RPI mesure l'écart
au plus mauvais modèle de chaque dataset, et nos plus mauvais modèles sont meilleurs que les
siens.

### 6.5 Matrices de confusion

La figure 6.5 présente la matrice de confusion du meilleur modèle de chaque dataset.

![Matrices de confusion du meilleur modèle par dataset (protocole retenu, jeu de test).](figures/fig5_confusion_matrices.png)

Les matrices du meilleur modèle par dataset montrent deux régimes. Sur les datasets « faciles »
ou touchés par une fuite (D3, D7, D8, D12-D15), la diagonale est presque parfaite. Sur les
datasets difficiles, l'erreur est asymétrique : sur D6 et D9, le modèle manque surtout la classe
minoritaire (30 « non malades » sur 42 classés « malades » pour D6, 23 diabétiques sur 54 manqués
pour D9). C'est pourquoi l'accuracy seule surestime la qualité de ces modèles : le recall de la
classe minoritaire, l'AUC et l'AUPRC sont plus informatifs.

## Conclusion générale

**Synthèse.** Nous avons implémenté les 15 variantes d'ensemble de l'article (dont Dagging et
LogitBoost, absents de sklearn) dans un pipeline unique, reproductible et partagé par six
membres. Avec un protocole reconstruit honnêtement (un seul découpage par dataset, commun à tous
les modèles), nous égalons ou dépassons l'accuracy moyenne de l'article sur 15 datasets sur 16, et
97 % des cases d'accuracy sont au-dessus de l'article ou à moins de 3 points.

**Apports de l'analyse critique.**

- Une partie importante des scores parfaits publiés vient de fuites de données (doublons,
  variables post-diagnostic, fichiers triés par classe) : sans elles, l'accuracy moyenne baisse de 10,6 à 28
  points.
- Plusieurs valeurs de l'article sont internement incohérentes (accuracy de 100 % avec une AUC
  inférieure, valeurs identiques pour tous les modèles).
- La supériorité du stacking n'est pas confirmée : boosting et stacking sont à égalité.

**Limites.**

- Le protocole de l'article (ratio, graine, grilles, bases des stackings) n'est pas publié : notre
  reconstruction par calibrage donne des scores optimistes, d'où la variabilité publiée à côté.
- Les jeux de test sont petits (30 à 238 patients pour la plupart) : beaucoup de différences entre
  modèles ne sont pas significatives.
- Certaines conventions de l'article (classe positive de D6, cible de D16) sont déduites de ses
  tableaux et non écrites.

**Perspectives.**

- Remplacer le découpage unique par une validation croisée répétée imbriquée, avec intervalles
  de confiance et tests statistiques (Friedman/Nemenyi) pour comparer les modèles.
- Évaluer sans fuite par construction : déduplication, découpage par patient ou par lésion
  (`GroupKFold`), exclusion des variables post-diagnostic.
- Pour D15, utiliser les images (réseaux convolutifs) : les métadonnées seules ne suffisent pas.
- Traiter le déséquilibre (pondération des classes, seuil optimisé sur le train) et rapporter
  systématiquement recall, AUC et AUPRC.

## Références bibliographiques

Article de référence

- Mahajan, P., Uddin, S., Hajati, F., Moni, M. A., Gide, E. (2024). A comparative evaluation of
  machine learning ensemble approaches for disease prediction using multiple datasets. Health
  and Technology, 14, 597-613. https://doi.org/10.1007/s12553-024-00835-w

Méthodes

- Breiman, L. (1996). Bagging predictors. Machine Learning, 24(2), 123-140.
- Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32.
- Chen, T., Guestrin, C. (2016). XGBoost: A scalable tree boosting system. Proceedings of KDD 2016, 785-794.
- Freund, Y., Schapire, R. E. (1997). A decision-theoretic generalization of on-line learning and
  an application to boosting. Journal of Computer and System Sciences, 55(1), 119-139.
- Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. Annals of
  Statistics, 29(5), 1189-1232.
- Friedman, J., Hastie, T., Tibshirani, R. (2000). Additive logistic regression: A statistical
  view of boosting. Annals of Statistics, 28(2), 337-407.
- Geurts, P., Ernst, D., Wehenkel, L. (2006). Extremely randomized trees. Machine Learning,
  63(1), 3-42.
- Ho, T. K. (1998). The random subspace method for constructing decision forests. IEEE
  Transactions on Pattern Analysis and Machine Intelligence, 20(8), 832-844.
- Ke, G. et al. (2017). LightGBM: A highly efficient gradient boosting decision tree. Advances
  in Neural Information Processing Systems 30.
- Prokhorenkova, L. et al. (2018). CatBoost: unbiased boosting with categorical features.
  Advances in Neural Information Processing Systems 31.
- Ting, K. M., Witten, I. H. (1997). Stacking bagged and dagged models. Proceedings of ICML 1997, 367-375.
- Wolpert, D. H. (1992). Stacked generalization. Neural Networks, 5(2), 241-259.

Méthodologie et fuites de données

- Chapman, P. et al. (2000). CRISP-DM 1.0: Step-by-step data mining guide. SPSS.
- Kaufman, S., Rosset, S., Perlich, C., Stitelman, O. (2012). Leakage in data mining:
  Formulation, detection, and avoidance. ACM Transactions on Knowledge Discovery from Data, 6(4).

Jeux de données (Kaggle et UCI Machine Learning Repository)

- D1 Heart Disease Dataset (Comprehensive) ; D2 Health care: Heart attack possibility ; D3 Heart
  Disease Dataset ; D4 Heart Failure Prediction (Kaggle).
- D5 Liver Disorders (UCI 60) ; D6 Indian Liver Patient Dataset (UCI 225) ; D7 COVID-19 Effect on
  Liver Cancer Prediction (Kaggle).
- D8 Early Stage Diabetes Risk Prediction (UCI 529) ; D9 Pima Indians Diabetes ; D10 Diabetes
  Dataset 2019 (Tigga et Garg) ; D11 Diabetic Retinopathy Debrecen (UCI 329).
- D12 Chronic Kidney Disease ; D13 Chronic Kidney Disease (version nettoyée) ; D14 Kidney Stone
  Dataset (Kaggle).
- D15 Skin Cancer MNIST: HAM10000 (Tschandl, Rosendahl, Kittler, 2018, Scientific Data 5,
  180161) ; D16 Dermatology (UCI 33).
- Les URL exactes sont dans `src/datasets/*.py` et `download_data.py`.

Documentation technique

- Pedregosa, F. et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine
  Learning Research, 12, 2825-2830.
- Documentations officielles de XGBoost, LightGBM, CatBoost, pandas et matplotlib.


Annexes (dans le dépôt) : rapports détaillés par maladie (`report/heart_analysis.md`,
`liver_analysis.md`, `diabetes_analysis.md`, `kidney_analysis.md`, `skin_analysis.md`),
synthèse d'équipe (`report/synthese_equipe.md`), tableaux case par case
(`results/_vs_article.md`, `results/summary/`), notebooks EDA (`notebooks/`).
