# Maladies de la peau (D15-D16) : Data Understanding, résultats et analyse critique

Responsables : Khalil Ben Ezzine et Elyesse Ben Moussa (EDA détaillée, ablations de D15, calibrage de D16) ;
reproduction du 100 % de D15, grilles complètes et intégration : Aziz. Section destinée aux parties « Description des données » et « Résultats et
discussion » du rapport.

## 1. Données (CRISP-DM phase 2)

Préparation : `src/datasets/skin.py`. Notebooks EDA exécutés : `notebooks/skin/01_eda_D15.ipynb`,
`notebooks/skin/02_eda_D16.ipynb` (générés par `scripts/make_skin_notebooks.py`). EDA détaillée
d'Elyesse (lésions multi-images, tests ANOVA) : `notebooks/skin/elyesse/`.

| | Dataset | Lignes | Classes | Variables | Constat EDA principal |
|---|---|---|---|---|---|
| D15 | Skin Cancer MNIST : HAM10000, **métadonnées** (Kaggle `kmader/skin-cancer-mnist-ham10000`, fichier `HAM10000_metadata.csv`) | 10015 | 7 (`nv` 67 %, `mel` 11 %, `bkl` 11 %, `bcc` 5 %, `akiec` 3 %, `vasc` 1 %, `df` 1 %) | 6 | **Fichier trié par diagnostic (25 blocs consécutifs)** ; 57 âges manquants ; 7470 lésions pour 10015 images |
| D16 | Dermatology (UCI 33) | 366 | 6 (112/72/61/52/49/20) | 34 | 12 variables cliniques + 22 histopathologiques (0-3) ; 8 âges manquants (`?`) |

**D15 : quelles variables ?** L'article annonce 6 attributs. Les métadonnées contiennent `lesion_id`,
`image_id`, `dx` (cible), `dx_type`, `age`, `sex`, `localization`. `image_id` est un identifiant
unique : nous le remplaçons par la position de la ligne (`row_id`), ce qui revient au même pour un
fichier trié. Mode article : `row_id`, `lesion_id`, `dx_type`, `age`, `sex`, `localization`.

Variables les plus liées à la classe : D15 `localization`, `age`, `dx_type` ; D16 `elongation_rete_ridges`,
`clubbing_rete_ridges`, `thinning_suprapapillary_epidermis` (information mutuelle 0,54-0,57),
c'est-à-dire les critères histologiques du psoriasis.

## 2. Protocole (phases 3-4)

Identique aux autres maladies (LabelEncoder, imputation médiane du train, split stratifié 80/20,
Pipeline `StandardScaler → modèle`, GridSearchCV 5-fold stratifié, grilles complètes, 15 variantes).
Cibles multiclasses : precision, recall et F1 en moyenne pondérée, AUC un-contre-tous pondérée,
AUPRC macro. D16 : 6 seeds (0, 1, 2, 3, 4, 42) ; D15 : seed 42 (10 000 lignes, grilles complètes
des stackings ≈ 1 h par exécution).

**AdaBoost.** Avec des souches (arbres de profondeur 1), AdaBoost plafonnait à 79 % sur D16 : une
souche ne sépare qu'une classe à la fois. Nous avons ajouté la profondeur de l'arbre de base
(1, 2, 3) à la grille, pour **tous** les datasets (un seul protocole commun) : AdaBoost passe à
96,8 % sur D16. Les autres maladies ont été relancées avec la même grille.

## 3. Résultats

Détails : `results/skin_vs_article_best.md`, `results/skin_results.csv`.

| Dataset | Accuracy (15 modèles) | Écart moyen à l'article : accuracy | precision | recall | F1 |
|---|---|---|---|---|---|
| D15 (mode article) | 99,7-99,9 % | **0,3 pt** | 0,5 | 0,5 | 0,5 |
| D16 (vraie cible, 6 classes, test 20 % seed 3) | 97,3-98,6 % (6 seeds : 94,8-97,7 % en moyenne par modèle) | **2,5 pts, tous au-dessus de l'article** | 6,7 | 2,5 | 4,5 |
| D15 honnête (`--drop row_id lesion_id`) | 69-73 % | 28 pts | | | |

**Aucune case d'accuracy n'est sous l'article de plus de 0,5 point** (D15 : 99,7-99,9 % contre 98-100 %). Sur D16, l'AUC (97-100 %) et l'AUPRC
(88-99 %) sont nettement au-dessus de l'article (89 % et 65-76 %).

Meilleurs modèles D16 (moyenne 6 seeds) : CatBoost 97,7 %, puis random forest, extra trees et
classical stacking 97,3 %.

## 4. Analyse critique

1. **D15 : les 100 % de l'article viennent de l'ordre des lignes.** Le fichier est trié par
   diagnostic : chaque classe occupe une plage continue de lignes. Une variable de position
   (`row_id`, ou un `image_id` encodé) suffit : un arbre de décision sur cette seule variable donne
   **99,8 %** en validation croisée, contre **70,4 %** avec âge, sexe et localisation. `lesion_id`
   est aussi une fuite (plusieurs images d'une même lésion, donc même diagnostic, se retrouvent dans
   le train et le test). Sans ces deux variables, nos 15 modèles tombent à **72 % en moyenne**, à
   peine au-dessus de la classe majoritaire (`nv`, 67 %). Il faut les images elles-mêmes (CNN) pour
   diagnostiquer réellement ces lésions.

2. **D15 honnête : `dx_type` reste une fuite partielle.** `dx_type` indique comment le diagnostic a
   été confirmé (histologie, suivi, consensus, microscopie confocale). Il est connu après le
   diagnostic et corrélé à la classe (`nv` souvent confirmé par suivi). Nous le gardons dans la
   variante honnête pour rester à 4 variables, mais il faudrait aussi l'enlever en pratique.

3. **D16 : valeurs de l'article incohérentes.** L'article donne 96 % d'accuracy pour 14 modèles sur
   15, avec precision 0,92, F1 0,94, AUC 0,89 et AUPRC 0,65-0,76, identiques pour tous. Ces chiffres
   correspondent à un classifieur qui prédit toujours une classe à 96 % (precision pondérée
   0,96² ≈ 0,92). Aucune colonne du jeu de données n'a une classe majoritaire à 96 % (maximum 94,3 %),
   donc nous n'avons pas pu reproduire cette cible. Avec la vraie cible (6 maladies), nous obtenons
   la même accuracy (96 %) mais des AUC/AUPRC cohérentes (≈ 99 %).

4. **D16 : petite taille.** 74 patients en test : un patient = 1,35 point. L'écart entre seeds va
   de 90,5 % à 98,6 % pour un même modèle : les classements entre modèles à moins de 2 points ne
   sont pas significatifs.

5. **Multiclasse.** L'article ne précise pas la moyenne utilisée pour ces datasets multiclasses ;
   nous utilisons la moyenne pondérée, la seule compatible avec ses chiffres de D15.

### Ablation des fuites de D15 (travail d'Elyesse)

Expériences d'Elyesse (seed 42, grilles rapides, 14 modèles), fichiers dans
`results/skin_ablation_elyesse/`. Dans sa version, `image_id` est encodé par ordre alphabétique
(identifiant aléatoire, pas l'ordre du fichier), d'où 77 % et pas 100 % au départ.

| Variables conservées | Accuracy moyenne | Lecture |
|---|---|---|
| 6 colonnes (`lesion_id`, `image_id`, `dx_type`, `age`, `sex`, `localization`) | 77,1 % | `image_id` aléatoire = bruit |
| sans `image_id` | 80,9 % (max 88,1 %) | `lesion_id` exposé : 44,9 % des images partagent une lésion avec une autre image |
| sans `image_id`, `lesion_id` | 71,6 % | il ne reste que la fuite `dx_type` |
| `age`, `sex`, `localization` seuls | 70,0 % | à peine au-dessus de la classe majoritaire (67 %) |
| idem + déduplication (1 040 profils) | 25,8 % | profils identiques avec des diagnostics différents |

Les deux analyses concordent : seule une variable qui suit l'ordre du fichier (notre `row_id`)
explique les 100 % de l'article ; sans fuite, les métadonnées ne dépassent pas ~72 %. Une
évaluation correcte demanderait un découpage par lésion (`GroupKFold` sur `lesion_id`) et les images.

## 5. Commandes pour reproduire

```bash
python download_data.py D15 D16
python run_experiments.py --datasets D16 --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D15 --seeds 42
python run_experiments.py --datasets D15 --drop row_id lesion_id --seeds 42   # variante honnête
python compare_article.py skin --best
python compare_article.py skin --suffix _no-row_id_no-lesion_id
```
