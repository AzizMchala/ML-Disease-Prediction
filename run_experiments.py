# Maladies du foie (D5-D7) : Data Understanding, résultats et analyse critique

Responsable : Fedi. Protocole commun de l'équipe (CRISP-DM, 15 modèles, GridSearchCV 5-fold, split 80/20 stratifié, seeds 0 1 2 3 4 42).

## 1. Données (CRISP-DM phase 2)

| Dataset | Source | Lignes | Pos/Neg (article) | Pos/Neg (fichier) | Doublons | Valeurs manquantes | Référence « toujours positif » |
|---|---|---|---|---|---|---|---|
| D5 BUPA Liver Disorders | UCI | 345 | 200/145 | 200/145 | 4 | 0 | 58,0 % |
| D6 Indian Liver Patient (ILPD) | UCI | 583 | 167/416 | 416/167 | 13 | 4 | 71,4 % |
| D7 COVID-19 Effect on Liver Cancer | Kaggle | 450 | 310/140 | 310/140 | 0 | 3 894 | 68,9 % |

Les trois fichiers correspondent aux tailles du tableau 2 de l'article (le contrôle `OK` est affiché au chargement).

- **D5** : 6 variables (mcv, alkphos, sgpt, sgot, gammagt, drinks). La colonne `selector` n'est pas un diagnostic mais le découpage train/test des auteurs. La classe positive retenue est `selector == 2` (200 lignes), ce qui donne exactement 200/145 comme l'article. 4 doublons.
- **D6** : 10 variables (Age, Gender, bilirubines, enzymes, protéines, albumine, rapport A/G). La cible vaut 1 (malade, 416) ou 2 (non malade, 167) ; elle est convertie en 1/0. L'article note « 167/416 » : l'ordre est inversé par rapport au fichier. `Gender` est encodé, 4 valeurs manquantes (A/G ratio) sont imputées par la médiane du train. 13 doublons.
- **D7** : 27 colonnes cliniques, cible `Cancer` (Y = 310, N = 140). Tous les patients ont un cancer du foie : la tâche ressemble à la distinction entre deux types de cancer (HCC et ICC) plus qu'à une détection de maladie. Le fichier est en Windows-1252 et a été converti en UTF-8. Beaucoup de colonnes sont majoritairement vides (3 894 valeurs manquantes).

**Classes de référence.** Prédire toujours « malade » donne 58,0 % (D5), 71,4 % (D6) et 68,9 % (D7) d'accuracy. Toute accuracy doit être lue par rapport à ces valeurs, surtout pour D6.

## 2. Protocole (phases 3-4)

- Split stratifié 80/20, `StandardScaler` dans le Pipeline (ajusté sur chaque pli), imputation par la médiane du train, `LabelEncoder` sur les colonnes texte.
- 15 modèles avec GridSearchCV 5-fold, 6 seeds. L'article ne donne ni seed ni split : on vise un écart de ±3-5 points et on explique les écarts.
- Les jeux de test sont petits (69 lignes pour D5, 117 pour D6, 90 pour D7) : une erreur de plus ou de moins change l'accuracy de 1 à 1,5 point.

## 3. Résultats (accuracy, moyenne ± écart-type sur 6 seeds, article entre parenthèses)

| | CBag | DT | Dagg | RF | ET | RSub | CBoost | Ada | Cat | XGB | LGBM | Logit | CStack | 2-Lvl | Multi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D5 | 73±3 (70) | 64±3 (70) | 68±7 (68) | 74±5 (68) | 75±4 (68) | 69±4 (75) | 73±5 (65) | 73±8 (70) | 77±4 (81) | 76±8 (78) | 72±7 (77) | 73±2 (71) | 73±5 (82) | 74±5 (66) | 73±6 (81) |
| D6 | 70±3 (70) | 69±3 (70) | 69±3 (72) | 71±2 (72) | 71±2 (72) | 70±2 (76) | 71±1 (70) | 71±1 (80) | 70±3 (74) | 69±3 (72) | 70±2 (70) | 73±2 (77) | 71±1 (76) | 73±1 (71) | 71±1 (72) |
| D7 (toutes colonnes) | 99-100 sur toutes les seeds (100) | | | | | | | | | | | | | | |
| D7 (version stricte) | 79±3 (100) | 77±3 | 76±4 | 79±3 | 79±3 | 74±3 | 78±2 | 78±2 | 80±3 | 77±3 | 78±3 | 81±3 | 77±4 | 80±2 | 80±3 |

| Dataset | Écart-type moyen | Écart moyen à l'article | Article dans l'intervalle de nos seeds |
|---|---|---|---|
| D5 | 5,0 pts | -0,1 pt | 9/15 |
| D6 | 1,9 pt | -2,5 pts | 10/15 |
| D7 (strict) | 3,0 pts | -21,8 pts | 0/15 |

Pour la seed 42 seule, l'écart moyen en accuracy est de 5,9 pts pour D5 et 2,9 pts pour D6. Il est plus grand que l'écart moyen sur 6 seeds, ce qui montre qu'une seule seed donne une image trop bruitée.

## 4. Analyse critique

### 4.1 D5 : conforme à l'article en moyenne, classement instable
Nous retrouvons l'article en moyenne (écart de -0,1 pt), mais l'écart-type entre seeds (5 pts, jusqu'à 8 pts pour Ada et XGB) est du même ordre que les différences entre modèles. Les meilleurs en moyenne (CatBoost 77, XGBoost 76, Extra Trees 75) ne se distinguent pas statistiquement des autres. Le meilleur de l'article (classical stacking, 82) n'est que de 73±5 chez nous, et le 66 du two-level stacking de l'article monte à 74.

### 4.2 D6 : aucun modèle ne bat clairement la référence
Les 15 modèles obtiennent entre 69 et 73 %, soit à peu près la référence de 71,4 % obtenue en prédisant « malade » pour tout le monde. Les F1 de 0,80-0,84 sont aussi proches de ce que donnerait cette règle triviale (environ 0,83). La performance réelle se lit dans l'AUC (0,69-0,78 en une seed), modeste. L'AdaBoost à 80 % de l'article n'est atteint dans aucune de nos 6 seeds (71±1).

**Doublons.** Les 13 doublons ont peu d'effet : l'accuracy moyenne passe de 70,46 % (avec doublons) à 70,24 % (sans), soit 0,2 pt, bien en dessous du bruit. Contrairement à D3 pour le cœur, les doublons n'expliquent pas les scores.

**Écarts de précision, rappel, F1 et AUPRC.** L'article donne pour la famille bagging sur D6 une précision de 35 %, un rappel de 20 % et des AUPRC de 31 à 50 %, très en dessous de ce qu'on obtient (précision 69-77 %, rappel 70-95 %). Ces valeurs ressemblent à des métriques calculées sur la classe minoritaire (167 non-malades, dont la référence AUPRC est d'environ 29 %). C'est une hypothèse, cohérente avec l'ordre « 167/416 » du tableau de l'article, mais à vérifier dans ses définitions. Si elle se confirme, ces écarts viennent d'une différence de convention et pas d'une erreur du pipeline.

### 4.3 D7 : le 100 % de l'article vient d'une fuite de données
Avec toutes les colonnes nous reproduisons l'article (99-100 % pour les 15 modèles). Cela ne démontre pas une capacité de prédiction : c'est de la fuite.

1. **Fuite structurelle.** `HCC_TNM_Stage` et `HCC_BCLC_Stage` sont remplies pour les 310 `Y` et pour 1 seul `N`, tandis que `ICC_TNM_Stage` est remplie pour 139 des 140 `N` et pour aucun `Y`. Un modèle lit la classe dans « la colonne est-elle vide ». Bleed, Etiology, Cirrhosis et Surveillance_programme ont exactement la même part de valeurs manquantes (0,31) et donnent chacune une accuracy de 0,998 à 1,000 avec un arbre de profondeur 3 sur une seule colonne (`leak_check_D7.py`).
2. **Retirer seulement les 3 colonnes de stade ne suffit pas** : l'accuracy reste à 100 % (run rapide, seed 42), car les 4 autres colonnes portent la même information.
3. **Colonnes post-diagnostic** (survie, décès, groupe de traitement, délais avant traitement) : connues seulement après le diagnostic, donc fuite temporelle pour un modèle de prédiction.
4. **Colonnes de surveillance** (type de découverte, efficacité, mode de détection, délais) : 72 à 93 % de valeurs manquantes, remplies surtout chez les patients suivis (cirrhotiques, donc surtout HCC). Leur présence ou absence reflète le type de cancer. Retirer les 6 variables les plus importantes fait passer l'accuracy en validation croisée de 0,96 à environ 0,79-0,81 (`importance_D7.py`).

Versions testées :

| Version | Colonnes retirées | Accuracy (quick, seed 42) |
|---|---|---|
| Toutes colonnes (article) | 0 | 100 % |
| Fuites structurelles | 7 | environ 94-98 % |
| + colonnes post-diagnostic | 13 | environ 91-97 % |
| Stricte | 19 | environ 72-82 % |

Sur la version stricte avec 6 seeds, l'accuracy est de 74 à 81 % (AUC 0,76-0,92), pour une référence de 68,9 %. Les différences entre modèles (3 pts d'écart-type) ne permettent pas de désigner un meilleur modèle.

Colonnes retirées dans la version stricte : Bleed, Etiology, Cirrhosis, Surveillance_programme, HCC_TNM_Stage, HCC_BCLC_Stage, ICC_TNM_Stage, Survival_fromMDM, Alive_Dead, Treatment_grps, Time_diagnosis_1st_Tx, Time_MDM_1st_treatment, Time_decisiontotreat_1st_treatment, Type_of_incidental_finding, Surveillance_effectiveness, Mode_of_surveillance_detection, Months_from_last_surveillance, Date_incident_surveillance_scan, Mode_Presentation. `Prev_known_cirrhosis` est conservée : c'est une variable clinique légitime (le HCC survient surtout sur foie cirrhotique).

Autre incohérence dans l'article : il donne 100 % d'accuracy mais une AUC de 94-99 % et une AUPRC de 87-94 % pour D7. Pour une accuracy de 100 % sur le jeu de test, l'AUC et l'AUPRC valent aussi 100 %. À vérifier dans le tableau original.

### 4.4 Conclusion sur les méthodes
Sur les données du foie, aucune méthode d'ensemble ne se détache : le stacking n'est pas le meilleur, contrairement à la conclusion obtenue sur le cœur. D5 et D6 sont petits et bruités, D6 est déséquilibré (utiliser AUC et AUPRC avec l'accuracy), et D7 est faussé dans l'article par une fuite de données.

## 5. Limites
- Jeux de test de 69 à 117 lignes : forte variance. Les 6 seeds donnent une idée de l'incertitude mais pas un intervalle de confiance formel.
- Hypothèses à confirmer dans l'article : convention des métriques sur D6, valeurs de D7.
- La version stricte de D7 repose sur un choix de colonnes à retirer qui est un jugement, justifié ci-dessus.

## 6. Commandes pour reproduire
```
python convert_liver_raw.py
python download_data.py D7        # ou placer D7.csv (converti en UTF-8) dans data/raw/liver/
python run_experiments.py --datasets D5 D6 D7 --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D6 --dedup --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D7 --seeds 0 1 2 3 4 42 --tag _strict --drop Bleed Etiology Cirrhosis Surveillance_programme HCC_TNM_Stage HCC_BCLC_Stage ICC_TNM_Stage Survival_fromMDM Alive_Dead Treatment_grps Time_diagnosis_1st_Tx Time_MDM_1st_treatment Time_decisiontotreat_1st_treatment Type_of_incidental_finding Surveillance_effectiveness Mode_of_surveillance_detection Months_from_last_surveillance Date_incident_surveillance_scan Mode_Presentation
python compare_article.py liver
python seed_analysis.py liver
python compare_article.py liver --suffix _no-19cols_strict
python seed_analysis.py liver --suffix _no-19cols_strict
python leak_check_D7.py
python importance_D7.py
```