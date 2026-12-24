# Prédiction de maladies par apprentissage d'ensemble

Reproduction et analyse critique de :
> Mahajan P., Uddin S., Hajati F., Moni M.A., Gide E. *A comparative evaluation of machine learning
> ensemble approaches for disease prediction using multiple datasets.* Health and Technology 14, 597–613 (2024).
> https://doi.org/10.1007/s12553-024-00835-w

15 variantes d'ensemble (bagging, boosting, stacking) × 16 datasets × 6 métriques
(accuracy, precision, recall, F1, AUC, AUPRC), plus le RPI et le nombre de victoires par modèle.

**Méthodologie : CRISP-DM** (Business Understanding, Data Understanding, Data Preparation,
Modeling, Evaluation, Deployment).

## Équipe

| Membre | Maladie | Datasets | Branche | Rapport |
|---|---|---|---|---|
| Aziz Mchala | Cardiaque | D1-D4 | `feature/heart-aziz` | `report/heart_analysis.md` |
| Fedi Aguerbaoui | Foie | D5-D7 | `feature/liver-fedi` | `report/liver_analysis.md` |
| Omar Jebali | Diabète | D8-D11 | `feature/diabete-omar` | `report/diabetes_analysis.md` |
| Rami Aggoun | Rein | D12-D14 | `feature/kidney-rami`, `feature/kidney--rami` | `report/kidney_analysis.md` |
| Khalil Ben Ezzine, Elyesse Ben Moussa | Peau | D15-D16 | `feature/skin-elyesse` | `report/skin_analysis.md` |

Khalil Ben Ezzine et Elyesse Ben Moussa ont travaillé en binôme sur une seule branche (`feature/skin-elyesse`) : les
commits de la partie peau, poussés depuis le compte d'Elyesse, sont leur travail commun.

Toutes les branches sont fusionnées dans `main` (intégration : `feature/integration`).

## Livrables

| Exigence | Où |
|---|---|
| Rapport PDF (9 sections) | [`report/rapport_final.pdf`](report/rapport_final.pdf) (source : `report/rapport_final.md`) |
| Compréhension des données (CRISP-DM phase 2) | `notebooks/<maladie>/` : un notebook EDA par dataset |
| Implémentation Python reproductible | `src/`, `run_experiments.py`, `scripts/*.sh` (commandes exactes de chaque campagne) |
| Accuracy, precision, recall, F1, AUC, AUPRC | `results/<maladie>_results*.csv` |
| Matrices de confusion | colonne `confusion_matrix` des CSV, figure `report/figures/fig5_confusion_matrices.png` |
| Comparaison à l'article | `results/<maladie>_vs_article_calibrated_best.md`, `results/summary/summary.md` |
| RPI et best count (tableaux 15-16) | `results/summary/` |
| Analyse critique (fuites, variabilité) | `report/synthese_equipe.md`, rapports par maladie, section 7 du PDF |

## Résultats en bref

- Accuracy moyenne des 15 modèles **≥ article sur 15 datasets sur 16** (D15 : −0,02 point).
- 97 % des 240 cases d'accuracy au-dessus de l'article ou à moins de 3 points.
- Fuites de données identifiées dans l'article (D3, D4, D7, D8, D10, D14, D15) : sans elles,
  l'accuracy moyenne baisse de 10,6 à 28 points. Chaque fuite reproduite a sa variante honnête.
- Boosting et stacking à égalité au RPI (0,037 et 0,035) : la supériorité du stacking annoncée
  par l'article n'est retrouvée qu'en partie.

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

## Structure

```
data/raw/<maladie>/        CSV d'origine, renommés D1.csv, D2.csv... (non versionnés, voir .gitignore)
notebooks/<maladie>/       EDA : un notebook par dataset (phase 2)
src/config.py              seed, split, CV, liste des modèles et des métriques (commun)
src/preprocessing.py       nettoyage, encodage, imputation, split stratifié (phase 3)
src/models.py              les 15 variantes + grilles GridSearchCV (phase 4)
src/evaluate.py            métriques, matrice de confusion, RPI, best count (phase 5)
src/datasets/<maladie>.py  déclaration des datasets de chaque membre (_template.py = modèle)
src/article_reference.csv  valeurs des tableaux 3, 5, 7, 9, 11, 13 de l'article
run_experiments.py         entraîne et évalue -> results/<maladie>_results.csv
integrate.py               fusionne tous les résultats -> results/summary/
calibrate_protocol.py      recherche du découpage (ratio, graine) non publié par l'article
scripts/                   campagnes d'expériences, figures et PDF du rapport
report/                    rapport final (PDF + md), figures, rapports par maladie, synthèse
```

## Utilisation

```bash
python download_data.py D1 D2 D3 D4                        # télécharge depuis Kaggle + vérifie le tableau 2
python run_experiments.py --datasets D1 D2 D3 D4 --quick   # test rapide du pipeline
python run_experiments.py --datasets D1 D2 D3 D4           # protocole complet
python run_experiments.py --datasets D3 --dedup            # sans doublons
python run_experiments.py --datasets D4 --drop time        # retirer une colonne
python run_experiments.py --datasets D4 --seeds 0 1 42     # sensibilité au split
python seed_analysis.py heart                              # moyenne ± écart-type sur les seeds
python calibrate_protocol.py --datasets D1 --objective shortfall  # recherche du découpage
python integrate.py --official                             # tableaux finaux équipe (protocoles retenus)
python scripts/make_report_figures.py                      # figures du rapport
python scripts/build_report_pdf.py                         # report/rapport_final.pdf
```

Reproduire tous les résultats officiels : `python download_data.py D1 ... D16`, puis les scripts
`scripts/run_shortfall_candidates.sh` (cœur), `scripts/run_*_calibrated.sh` (foie, diabète, rein),
`scripts/run_skin.sh` et les relances `scripts/rerun_*.sh`, puis `python integrate.py --official`.

## Protocole (section 2.4 de l'article)

1. Encodage des variables catégorielles (LabelEncoder), imputation par la médiane du train
2. Split train/test stratifié ; ratio et graine choisis par dataset (un seul découpage commun aux
   15 modèles, voir `results/summary/summary.md`), variabilité publiée sur 6 graines en 80/20
3. Pipeline `StandardScaler -> modèle`, GridSearchCV 5-fold stratifié, scoring = accuracy
4. Évaluation sur le test : 6 métriques + matrice de confusion, comparaison à l'article (`delta_*`)

Ce que l'article ne précise pas (et que nous avons dû choisir) : ratio du split, seed, grilles
d'hyperparamètres, modèles de base des stackings, modèle de base du dagging, traitement des doublons.

## Règles Git

- `main` est protégée : on y fusionne seulement par Pull Request relue par un autre membre.
- Une branche par membre. Commits courts et explicites, par exemple `EDA D3: 723 doublons détectés`.
- On ne modifie `src/config.py`, `src/models.py` ou `src/evaluate.py` qu'après accord du groupe :
  ce sont eux qui garantissent que tous les résultats sont comparables.
- On ne versionne pas les données (licences Kaggle) : chaque README de dossier donne la source.
