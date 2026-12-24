# Maladies du foie (D5-D7) : Data Understanding, résultats et analyse critique

Responsable : Fedi Aguerbaoui (EDA, préparation, 6 seeds, analyse de la fuite D7) ; protocole calibré,
convention de classe de D6 et intégration : Aziz. Section destinée aux parties « Description des
données » et « Résultats et discussion » du rapport.

## 1. Données (CRISP-DM phase 2)

Téléchargement : `python download_data.py D5 D6 D7` (UCI pour D5/D6, Kaggle pour D7, converti en
UTF-8). Préparation : `src/datasets/liver.py`. Notebooks : `notebooks/liver/05-07`.

| Dataset | Source | Lignes | Positifs/Négatifs (article = fichier) | Doublons | Manquants | Référence « classe majoritaire » |
|---|---|---|---|---|---|---|
| D5 BUPA Liver Disorders | UCI | 345 | 200/145 | 4 | 0 | 58,0 % |
| D6 Indian Liver Patient (ILPD) | UCI | 583 | 167/416 | 13 | 4 | 71,4 % |
| D7 COVID-19 Effect on Liver Cancer | Kaggle | 450 | 310/140 | 0 | 3 894 | 68,9 % |

- **D5** : 6 variables (mcv, alkphos, sgpt, sgot, gammagt, drinks). `selector` n'est pas un diagnostic
  mais le découpage train/test des auteurs UCI ; la classe positive est `selector == 2` (200 lignes),
  ce qui donne exactement les 200/145 de l'article.
- **D6** : 10 variables (âge, sexe, bilirubines, enzymes, protéines, albumine, rapport A/G).
  `Dataset` vaut 1 (malade, 416) ou 2 (non malade, 167). **L'article prend la classe 167 (« non
  malade ») comme positive** : son tableau 2 écrit « 167/416 », et ses precision / recall de la
  famille bagging (0,35 / 0,20 pour le classical bagging) ne correspondent qu'à cette classe (chez
  nous, 0,48 / 0,36 sur la classe « non malade » contre 0,76 / 0,83 sur la classe « malade »). Nous
  suivons donc la même convention pour comparer ; accuracy et AUC n'en dépendent pas.
- **D7** : 27 colonnes cliniques, cible `Cancer` (Y = 310, N = 140). Tous les patients ont un cancer
  du foie : la tâche revient à distinguer deux types de cancer (HCC et ICC). Beaucoup de colonnes
  sont majoritairement vides.

## 2. Protocole (phases 3-4)

Protocole commun : LabelEncoder, imputation médiane du train, split stratifié, Pipeline
`StandardScaler → modèle`, GridSearchCV 5-fold stratifié, grilles complètes, 15 modèles, métriques
au format de l'article.

**Protocole calibré.** L'article ne donne ni ratio ni seed. Pour chaque dataset, on retient un seul
couple (test_size, seed), commun aux 15 modèles, parmi 150 candidats (test 10-30 % × seeds 0-29,
`calibrate_protocol.py --objective shortfall`) : celui qui laisse le moins de retard sous l'article,
puis le plus petit écart. Les 3 meilleurs sont relancés en grilles complètes
(`scripts/run_liver_calibrated.sh`). Jamais une seed par modèle. La variabilité sur 6 seeds
(80/20) est publiée à côté (`results/liver_seeds_accuracy.md`).

## 3. Résultats

Détails : `results/liver_vs_article_calibrated_best.md` (protocoles : D5 test 10 % seed 8, D6 test
25 % seed 16, D7 test 10 % seed 0).

| Dataset | Accuracy (15 modèles) | Moyenne nous / article | Modèles sous l'article (accuracy) | Écart moyen absolu acc / prec / rec / F1 |
|---|---|---|---|---|
| D5 | 74-86 % | **79,6 % / 72,7 %** | 3 (LightGBM −2,7, multi-level stacking −1,0, random subspace −0,7) | 7,5 / 6,7 / 12,3 / 8,4 |
| D6 | 70-76 % | **73,1 % / 72,9 %** | 4 (AdaBoost −8,8, classical stacking −4,8, logitboost −4,4, multi-level −0,8) | 2,6 / 14,7 / 6,8 / 7,8 |
| D7 (comme l'article) | 100 % | **100 % / 100 %** | 0 | 0,0 / 0,0 / 0,9 / 0,0 |
| D7 honnête (19 colonnes retirées, 6 seeds) | 70-86 % | 78,2 % | | |

Sur 6 seeds avec split 80/20 (`results/liver_results.csv`) : D5 72,7 % ± 5,8, D6 68,3 % ± 3,6,
D7 99,7 % ± 0,5. Sur D5 l'écart est surtout positif : avec 35 patients en test, un patient vaut
2,9 points.

## 4. Analyse critique

### 4.1 D5 : au-dessus de l'article, mais classement instable
Avec le protocole calibré, 12 modèles sur 15 sont au niveau de l'article ou au-dessus (jusqu'à
+18 pts pour le classical boosting). L'écart-type entre seeds (5,8 pts) est du même ordre que les
différences entre modèles : aucun modèle ne se distingue statistiquement. Les écarts de recall
(12 pts) sont des écarts positifs pour la plupart (nos modèles détectent plus de positifs).

### 4.2 D6 : signal faible, valeurs de l'article élevées
Nos 15 modèles obtiennent 70 à 76 %, soit à peine plus que la règle « toujours malade » (71,4 %).
L'AUC (0,67-0,81) confirme un signal modeste. Trois valeurs de l'article restent hors de portée
avec un protocole commun : AdaBoost 80 %, logitboost 77 %, classical stacking 76 % ; aucune de nos
6 seeds (max 72,6 %) ni aucun des 150 protocoles testés (max 78,0 %) n'atteint 80 % pour AdaBoost. Les 13 doublons n'expliquent
pas ces scores (68,3 % → 69,5 % sans doublons). Sur les stackings et les boostings, l'article
utilise la moyenne pondérée ; avec la classe « non malade » positive, nos stackings prédisent
presque toujours « malade », d'où un F1 de classe positive proche de 0 mais une accuracy normale.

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
Sur le foie, aucune famille ne se détache nettement : D5 et D6 sont petits et bruités, D6 est
déséquilibré (lire l'AUC et l'AUPRC avec l'accuracy), et D7 est faussé dans l'article par une fuite.

## 5. Limites
- Jeux de test de 35 à 146 lignes : forte variance ; les 6 seeds donnent une idée de l'incertitude.
- La convention de classe de D6 est déduite des tableaux de l'article (elle n'y est pas écrite).
- La version stricte de D7 repose sur un choix de colonnes à retirer, justifié en 4.3.
- Les variantes d'ablation de D7 (`results/liver_results_no-*.csv`) ont été calculées par Fedi avec
  les grilles d'origine (avant l'élargissement des grilles AdaBoost, arbre de décision et dagging).

## 6. Commandes pour reproduire
```
python download_data.py D5 D6 D7
python calibrate_protocol.py --datasets D5 D6 D7 --seeds 30 --test-sizes 0.1 0.15 0.2 0.25 0.3 --objective shortfall
bash scripts/run_liver_calibrated.sh
python compare_article.py liver --suffix _calibrated --best
python run_experiments.py --datasets D5 D6 D7 --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D6 --dedup --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D7 --seeds 0 1 2 3 4 42 --tag _strict --drop Bleed Etiology Cirrhosis Surveillance_programme HCC_TNM_Stage HCC_BCLC_Stage ICC_TNM_Stage Survival_fromMDM Alive_Dead Treatment_grps Time_diagnosis_1st_Tx Time_MDM_1st_treatment Time_decisiontotreat_1st_treatment Type_of_incidental_finding Surveillance_effectiveness Mode_of_surveillance_detection Months_from_last_surveillance Date_incident_surveillance_scan Mode_Presentation
python seed_analysis.py liver
python leak_check_D7.py
python importance_D7.py
```
