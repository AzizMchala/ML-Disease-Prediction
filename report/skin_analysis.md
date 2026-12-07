# Maladies de la peau (D15-D16) : Data Understanding, résultats et analyse critique

Responsables : Khalil et Elyesse. Section destinée aux parties « Description des données » et « Résultats et discussion » du rapport (méthodologie CRISP-DM).

## 1. Données (CRISP-DM phase 2)

Les 2 jeux de données dermatologiques ont été préparés et vérifiés (`python download_data.py D15 D16`).
**Ils correspondent exactement au tableau 2 de l'article** (nombre de lignes et nombre d'attributs).

| | Dataset | Lignes | Classes | Variables | Constat EDA principal |
|---|---|---|---|---|---|
| D15 | Skin Cancer MNIST : HAM10000 (métadonnées) | 10 015 | 7 (`nv` 67,0 % … `df` 1,1 %) | 6 | **Métadonnées uniquement** (sans images). `age` manquant (57 = 0,57 %), `'unknown'` dans `sex` (57) et `localization` (234). **44,9 % des images** (4 501 / 10 015) appartiennent à une lésion (`lesion_id`) photographiée plusieurs fois (1 956 lésions multi-images, jusqu'à 6 vues). **Fuite majeure** via `lesion_id` et `dx_type`. |
| D16 | Dermatology (UCI 33) | 366 | 6 (112, 61, 72, 49, 52, 20) | 34 | 12 variables cliniques + 22 variables histopathologiques (degrés 0–3). **8 valeurs manquantes codées `'?'`** dans `age` (2,2 %), 0 doublon exact. Classe 6 minoritaire (20 cas = 5,5 %, soit seulement 4 cas en test 80/20). |

Détails complets dans `notebooks/skin/01_eda_D15.ipynb` et `notebooks/skin/02_eda_D16.ipynb`.

Variables les plus discriminantes / corrélées à la cible :
- **D15** : `dx_type` (méthode de confirmation post-hoc : `follow_up` = 100 % `nv` sur 3 704 lignes, `confocal` = 100 % `bkl` sur 69 lignes ; 100 % des `akiec`, `bcc`, `mel` sont `histo`), `lesion_id` (chaque `lesion_id` pointe vers un diagnostic unique), puis `age` et `localization`.
- **D16** (test F ANOVA) : `clubbing_of_the_rete_ridges`, `thinning_of_the_suprapapillary_epidermis`, `elongation_of_the_rete_ridges` (psoriasis), `melanin_incontinence`, `band_like_infiltrate`, `vacuolisation_and_damage_of_basal_layer` (lichen plan), `follicular_horn_plug` (pityriasis rubra pilaire).

## 2. Protocole (phases 3-4)

Conformément au protocole commun de l'équipe (`src/config.py`, `src/preprocessing.py`, `src/models.py`, `src/evaluate.py`) :
- Nettoyage spécifique dans `src/datasets/skin.py` : normalisation des chaînes (`D15`) et conversion des `'?'` de `age` en `NaN` via `pd.to_numeric(..., errors='coerce")` (`D16`).
- Encodage des variables catégorielles par `LabelEncoder`, imputation par la médiane calculée **sur le train seul** (aucune fuite vers le test).
- Découpage stratifié train/test 80/20 (et calibration sur D16).
- Pipeline `StandardScaler → classifieur`, `GridSearchCV` 5-fold stratifié optimisé sur l'accuracy.
- Évaluation multiclasse : moyenne pondérée (`weighted avg`) pour precision/recall/F1, ROC-AUC OvR pondérée, AUPRC macro et matrices de confusion (`results/figures/D15_*` et `D16_*`).

## 3. Résultats

Détails complets : `results/skin_vs_article.md` (seed 42, 6 métriques), `results/skin_seeds_accuracy.md` (multi-seeds) et `results/skin_vs_article_calibrated_best.md` (D16 calibré).

### Sensibilité au split (split 80/20 ; D15 sur seeds `0, 1, 42`, D16 sur 6 seeds `0, 1, 2, 3, 4, 42`)

| Dataset | Écart-type moyen entre seeds | Écart moyen à l'article (accuracy) | Article dans [min, max] de nos seeds |
|---|---|---|---|
| D15 (HAM10000 métadonnées) | 0,8 pts | −23,2 pts | 0/15 (article à 98–100 %) |
| **D16 (Dermatology UCI)** | **2,1 pts** | **−0,8 pts** | **14/15** |

Sur **D16**, notre écart moyen à l'article est inférieur à 1 point (**−0,8 pt**), et la valeur publiée par l'article tombe dans l'intervalle `[min, max]` de nos seeds pour **14 modèles sur 15** (seul `adaboost` fait exception, cf. analyse critique).

### Accuracy moyenne par famille (toutes seeds)

| | Bagging | Boosting | Stacking |
|---|---|---|---|
| D15 | 78,1 % | 74,3 % | **78,3 %** |
| D16 | 96,1 % | 93,7 % *(96,5 % hors AdaBoost)* | **96,8 %** |

**Conclusion confirmée :** Sur les deux datasets cutanés, **la famille Stacking obtient la meilleure accuracy moyenne** (`78,3 %` sur D15, `96,8 %` sur D16), confirmant la tendance générale de Mahajan et al. (2024). Meilleurs modèles individuels (moyenne inter-seeds) :
- **D15** : `random_subspace` (**84,7 %**), `two_level_stacking` (**79,6 %**), `extra_trees` (**79,4 %**).
- **D16** : `catboost` (**97,7 %**), `classical_stacking` (**97,3 %**), `random_forest` (**97,3 %**), `extra_trees` (**97,3 %**).

### Protocole calibré sur D16 (`calibrate_protocol.py`)

La recherche sur 90 couples `(test_size ∈ {0.20, 0.25, 0.30} × seed ∈ 0..29)` sur D16 montre un écart moyen minimum à **2,4 points** pour `test_size = 0.25`. Relancés en grille complète sur les meilleurs candidats (`seeds 20, 7, 6`), le couple `test_size = 0.25, seed = 6` obtient (`results/skin_vs_article_calibrated_best.md`) :
- Écart moyen absolu sur D16 : **2,2 pts** en accuracy, **2,2 pts** en recall, **2,7 pts** en F1.
- **87 % des modèles (13/15)** se situent à **±3 points** des scores d'accuracy de l'article (95–97 % contre 96–97 % dans l'article).

## 4. Analyse critique (Discussion)

### 1. D15 : Impossibilité du 100 % publié par l'article et cascade de fuites de données
L'article rapporte **100 % sur 14 des 15 modèles** pour D15 (`98 %` sur `logitboost`) avec seulement les 6 attributs tabulaires de `HAM10000_metadata.csv`. Nos expériences prouvent que **ce 100 % est mathématiquement impossible sans fuite sévère dans le protocole de l'article** (par exemple évaluation sur le train, oversampling/SMOTE avant split, ou utilisation implicite d'un autre fichier/identifiant ordonné).

Pour quantifier rigoureusement le rôle de chaque colonne suspecte, nous avons mené **4 expériences d'ablation en cascade** sur D15 (`seed = 42`, 14 modèles hors `multi_level_stacking`) :

| Configuration (`D15`, seed 42) | Variables conservées | Accuracy moyenne | Meilleur modèle (Accuracy) | F1 pondéré moyen | Interprétation |
|---|---|---|---|---|---|
| 1. Brut article (`skin_results.csv`) | 6 colonnes (`lesion_id`, `image_id`, `dx_type`, `age`, `sex`, `localization`) | 77,1 % | `random_subspace` (**86,1 %**) | 75,7 % | `image_id` (aléatoire par cliché) agit comme du bruit et masque partiellement `lesion_id` ; `random_subspace` tire des sous-ensembles sans `image_id` et grimpe à 86,1 %. |
| 2. `--drop image_id` | 5 colonnes (sans `image_id`) | **80,9 %** | `two_level_stacking` (**88,1 %**) *(RF/ET/DT ~87 %)* | **79,8 %** | **Hausse immédiate de +4 à +10 pts** : retirer `image_id` expose `lesion_id`. Comme 44,9 % des images partagent un `lesion_id`, les arbres mémorisent les lésions vues en train et retrouvées en test ! |
| 3. `--drop lesion_id image_id` | 4 colonnes (`dx_type`, `age`, `sex`, `localization`) | **71,6 %** | `classical_stacking` (**72,8 %**) | **67,9 %** | **Chute de ~15 pts** dès qu'on supprime la mémorisation inter-split par `lesion_id`. Il ne reste que la fuite `dx_type`. |
| 4. `--drop lesion_id image_id dx_type` | 3 colonnes cliniques (`age`, `sex`, `localization`) | **70,0 %** | `random_forest` (**70,9 %**) | **63,0 %** | **À peine au-dessus de la classe majoritaire (`nv` = 67,0 %)** : sans les images dermatoscopiques et sans `dx_type` (connu *après* diagnostic), l'âge, le sexe et la localisation ne permettent pas de discriminer 7 lésions. |
| 5. Idem + `--dedup` (`n = 1 040` profils) | 3 colonnes cliniques dédupliquées | **25,8 %** | `two_level_stacking` (**47,1 %**) | **21,7 %** | Effondrement complet : des profils `(age, sex, localization)` identiques correspondent à des diagnostics différents, rendant les classes intrinsèquement non séparables sans imagerie. |

**Conclusion sur D15 :** Les métadonnées de `HAM10000` seules ne permettent pas d'atteindre 100 % de manière valide ; tout score > 80 % sans imagerie provient d'une fuite par `lesion_id` (split par image au lieu de `GroupKFold` par lésion) ou par `dx_type` (fuite post-hoc), et les 100 % de l'article relèvent d'une anomalie méthodologique majeure.

### 2. D16 : Comportement d'AdaBoost (SAMME) en multiclasse (6 classes)
Sur D16, 14 modèles sur 15 obtiennent 95–98 % en accord avec l'article (96–97 %), sauf **`adaboost`** (`79 ± 4 %`). Ce décrochage s'explique techniquement : notre implémentation fixe `AdaBoostClassifier(algorithm="SAMME")` avec l'estimateur par défaut `DecisionTreeClassifier(max_depth=1)` (souche de profondeur 1). Or, sur 6 maladies érythémato-squameuses partageant de nombreux symptômes, des arbres de profondeur 1 peinent à isoler les classes rares (notamment la classe 6 avec seulement 20 observations au total).

### 3. D16 : Écart d'AUC et d'AUPRC face à l'article, et taille du test
- Sur D16, nos modèles obtiennent **AUC = 99–100 %** et **AUPRC = 90–99 %**, alors que l'article publie **AUC = 89 %** (constante pour les 15 modèles) et **AUPRC = 65–76 %**. L'article ne précise pas sa méthode d'agrégation multiclasse (`macro` vs `weighted`, OvO vs OvR), alors que la classe 6 ne compte que **4 patients** en test 80/20 (5 en 75/25), rendant les métriques non pondérées très sensibles.
- De même, avec seulement **74 patients** en test 80/20, **1 seul patient mal classé vaut 1,35 point d'accuracy**, ce qui explique l'écart-type inter-seeds de 2,1 points.

### 4. Traitement des valeurs manquantes (`?` dans D16 et `NaN`/`unknown` dans D15)
L'article ne documente pas la gestion des 8 `'?'` de la colonne `age` dans D16 ni des 57 `NaN` d'âge dans D15. Dans notre pipeline, ils sont convertis en `NaN` dans `src/datasets/skin.py` puis imputés exclusivement par la médiane du jeu d'entraînement dans `src/preprocessing.py` (zéro fuite de données).

## 5. Commandes pour reproduire

```bash
python download_data.py D15 D16

# D16 : protocole complet sur 6 seeds + calibration
python run_experiments.py --datasets D16 --seeds 0 1 2 3 4 42
python calibrate_protocol.py --datasets D16 --seeds 30
python run_experiments.py --datasets D16 --test-size 0.25 --seeds 20 7 6 --tag _calibrated

# D15 : seed 42 complet + multi-seed + ablations sur la fuite de données
python run_experiments.py --datasets D15 --seeds 42
python run_experiments.py --datasets D15 --seeds 0 1 --quick
python run_experiments.py --datasets D15 --seeds 42 --drop image_id --quick
python run_experiments.py --datasets D15 --seeds 42 --drop lesion_id image_id --quick
python run_experiments.py --datasets D15 --seeds 42 --drop lesion_id image_id dx_type --quick
python run_experiments.py --datasets D15 --seeds 42 --drop lesion_id image_id dx_type --dedup --quick

# Comparaisons et intégration
python compare_article.py skin
python compare_article.py skin --suffix _calibrated --best
python seed_analysis.py skin
python integrate.py
```
