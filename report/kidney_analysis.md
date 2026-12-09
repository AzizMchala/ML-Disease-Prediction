# Kidney disease analysis - D12, D13 and D14

Responsible member: Rami

## 1. Introduction

This report documents the kidney contribution of the ML-Disease-Prediction project. It covers D12 (Chronic Kidney Dataset), D13 (Chronic Kidney Disease), and D14 (Kidney Stone Dataset). The implementation reuses the shared preprocessing, 15-model registry, GridSearchCV, evaluation, integration, and article-comparison framework. No heart or other disease contribution was modified.

## 2. CRISP-DM methodology

The contribution follows the same CRISP-DM process used by the team:

1. Business understanding: reproduce and critically compare kidney disease prediction results.
2. Data understanding: verify sources, dimensions, targets, missing values, duplicates, distributions, and zero values.
3. Data preparation: clean D12, encode targets as 1=sick/0=not sick, and apply only source-specific transformations.
4. Modeling: run the 15 shared ensemble variants with 5-fold stratified GridSearchCV.
5. Evaluation: accuracy, precision, recall, F1, AUC, and AUPRC, plus seed and article analyses.
6. Deployment: prepare a clean branch contribution and final integration files.

## 3. Dataset descriptions

| Dataset | Source | Rows | Columns after preparation | Target | Prepared distribution |
|---|---|---:|---:|---|---|
| D12 | mansoordaku/ckdisease | 400 | 25 | `classification` | 250 CKD / 150 non-CKD |
| D13 | abhia1999/chronic-kidney-disease | 400 | 13 features + `Class` | `Class` | 250 positive / 150 negative |
| D14 | harshghadiya/kidneystone | 90 | 6 features + `target` | `target` | 45/45 |

D12 and D13 are chronic-kidney-disease datasets; D14 is a kidney-stone binary dataset.

## 4. Data preparation

The kidney registry is implemented in `src/datasets/kidney.py`.

- D12: text whitespace and tab characters are stripped, `?` and empty strings become missing values, `pcv`, `wc`, and `rc` are coerced to numeric, the `id` column is removed, and `classification` is mapped as `ckd=1`, `notckd=0`.
- D13: the `Class` column is verified as 0/1 and retained without unnecessary transformations.
- D14: the Kaggle export's `Unnamed: 0` index column is removed. The `target` column is retained as 0/1.

Independent load checks passed for all three datasets.

## 5. Exploratory data analysis

Executed notebooks:

- `notebooks/kidney/01_eda_D12.ipynb`
- `notebooks/kidney/01_eda_D13.ipynb`
- `notebooks/kidney/01_eda_D14.ipynb`

Each notebook includes dimensions, observations, types, descriptive statistics, target distribution, missing values, duplicates, zero-value analysis, distributions, categorical distributions, and correlation. All three notebooks were executed successfully.

## 6. Missing values and duplicates

| Dataset | Missing values | Duplicate rows |
|---|---:|---:|
| D12 | 1012 | 0 |
| D13 | 0 | 0 |
| D14 | 0 | 0 |

D12 missingness was retained and is handled with train-only median imputation in the shared preprocessing framework. D13 and D14 required no imputation or deduplication. No observations were removed without an explicitly reported transformation.

## 7. Class distributions

D12 has 250 CKD records and 150 non-CKD records. D13 has 250 class-1 records and 150 class-0 records. D14 is exactly balanced with 45 records in each class.

## 8. D12 article class-order discrepancy

The article table reports D12 as 150 positive and 250 negative, but the actual downloaded dataset contains 250 `ckd` records and 150 `notckd` records. This appears to be an inversion or reversal of class ordering in the article table. The implementation does not repeat that reversal:

- `ckd = 1`
- `notckd = 0`

Therefore D12 positive-class precision, recall, F1, and article comparisons use CKD as the positive class.

## 9. D13 and D14 label verification

D13: `Class` is the target. Values are 0 (150) and 1 (250). Kaggle documentation describes the problem as predicting whether a patient has chronic kidney disease, and the 250/150 distribution matches the article. The mapping is treated as 1=CKD and 0=no CKD.

D14: `target` is the target. Values are 45 zeros and 45 ones. Kaggle documentation describes the file inconsistently: it calls the target a continuous “Risk of Stone” value but the downloaded CSV is binary. Because balanced class counts do not establish label meaning, the framework assumption for this project is that 1=presence of kidney stone. This mapping is not confirmed independently beyond the article/protocol convention and should remain an explicit assumption.

## 10. Data leakage investigation

### D12

`sc` (serum creatinine), `hemo` (hemoglobin), and `sg` (specific gravity) were investigated. `sc` and `hemo` are clinically meaningful measurements that can reflect kidney function but may still be highly predictive. `sg` is also a direct urine laboratory characteristic. None is an obvious post-outcome identifier, and no evidence of target leakage was found.

Seed-42 quick comparison after dropping `sc`, `hemo`, and `sg`:

- Baseline mean accuracy across 15 models: 99.25%.
- Dropped-feature mean accuracy: 97.75%.
- Mean accuracy change: -1.50 percentage points.
- Random Forest, Extra Trees, and CatBoost remained 100% accuracy.
- Decision Tree fell from 97.5% to 90.0%.

This supports genuine predictive value for the dropped features, but also shows that high performance can remain after removing them.

### D13

`Hemo` and `Sc` were investigated. Hemoglobin and serum creatinine are plausible clinical indicators of kidney disease and are not intrinsically post-outcome identifiers. The seed-42 quick comparison after dropping both features:

- Baseline mean accuracy: 99.08%.
- Dropped-feature mean accuracy: 98.67%.
- Mean accuracy change: -0.42 percentage points.

Most models remained close to baseline. No actual leakage evidence was established; the result suggests strong clinical signal rather than a confirmed target proxy or identifier.

Zero values were not automatically converted to missing values. Feature-specific clinical interpretation is required:

- D12 `sg=0`, `sc=0`, and `hemo=0` are suspicious or implausible, but zero handling was not silently assumed.
- D13 `Sc=0` and `Hemo=0` are clinically suspicious if present and were not removed.
- D14 zeros were not automatically treated as missing; they are not inherently impossible without feature definitions.

## 11. Experimental methodology

The quick pipeline and full experiment used the shared framework:

1. 80/20 stratified train/test split.
2. Median imputation from training data only.
3. Label encoding for categorical features.
4. StandardScaler inside each model pipeline.
5. 5-fold stratified GridSearchCV optimized on accuracy.
6. Evaluation on the test set.

The full kidney run used seeds `0, 1, 2, 3, 4, 42`.

## 12. Description of the 15 models

The shared registry contains classical bagging, decision tree, dagging, random forest, extra trees, random subspace, classical boosting, AdaBoost, CatBoost, XGBoost, LightGBM, LogitBoost, classical stacking, two-level stacking, and multi-level stacking.

The exact stacking bases and hyperparameter grids are documented in `src/models.py`. No model implementation was rewritten for this contribution.

## 13. GridSearchCV 5-fold

The quick run used reduced grids. The full run used the shared complete grids with `StratifiedKFold(n_splits=5, shuffle=True)`, while seeds were varied in the outer train/test split.

## 14. Six evaluation metrics

Every seed result contains accuracy, precision, recall, F1, AUC, AUPRC, and a confusion matrix. The result file for the full run is `results/kidney_results.csv`.

The 270-row result set contains 15 models × 3 datasets × 6 seeds.

## 15. Comparison with article results

The article comparison was run with seed 42. Seed-42 absolute mean gaps were:

| Metric | Mean absolute gap |
|---|---:|
| Accuracy | 10.1 percentage points |
| Precision | 10.4 |
| Recall | 10.5 |
| F1 | 10.3 |
| AUC | 4.4 |
| AUPRC | 11.4 |

The gap is strongly concentrated in D14: D14 has only 18 test observations and many article values may not be reproducible under an unknown split or preprocessing protocol. D12 and D13 remain close to their article values. D12's class-order discrepancy also complicates direct historical interpretation.

This is not an exact reproducibility claim. The article does not specify all random seeds or data splits.

## 16. Seed analysis

Six-seed files were generated for every metric:

- `results/kidney_seeds_accuracy.md`
- `results/kidney_seeds_precision.md`
- `results/kidney_seeds_recall.md`
- `results/kidney_seeds_f1.md`
- `results/kidney_seeds_auc.md`
- `results/kidney_seeds_auprc.md`

Across D12 and D13, accuracy standard deviations were generally small (dataset averages approximately 0.4 and 1.0 percentage points). D14 showed much larger sensitivity, with an average accuracy standard deviation of approximately 8.4 percentage points across models.

Across all 45 dataset-model-metric cases by metric, the seed interval contained the article value:

- Accuracy: 26/45
- Precision: 33/45
- Recall: 29/45
- F1: 25/45
- AUC: 20/45
- AUPRC: 11/45

The seed files retain mean, standard deviation, minimum, maximum, and article-range status for each dataset-model pair.

## 17. D14 small-sample limitation

D14 has 90 records. With an 80/20 split, the test set has approximately 18 records. A single incorrect prediction changes accuracy by about 5.6 percentage points. This makes D14 unusually sensitive to seed selection and split composition.

For the six seeds, D14 model accuracy ranged approximately from 50% to 89% within individual models and seeds. That seed variability should not be interpreted as a stable estimate of real-world performance. Cross-validation and repeated external validation would be preferable.

## 18. RPI results and limitations

The integration run generated seed-42 summary files, including:

- `results/summary/table15_rpi_ours.csv`
- `results/summary/table16_best_count_ours.csv`

The article calculates RPI using all 16 datasets. The kidney-only RPI is an internal comparison among D12-D14 and is not directly comparable to the article's full-16-dataset RPI. It is useful only for ranking within the kidney subset.

## 19. Critical discussion

Verified facts:

- D12, D13, and D14 load successfully under the kidney registry.
- D12 is 400×26 raw and 400×25 after removing `id`.
- D13 is 400×14 and D13 target class 1 has 250 records.
- D14 is 90×8 raw and 90×7 after removing the export index.
- D12 has 1012 missing values, while D13 and D14 have none.
- D14 seed sensitivity is substantial because of the small test set.

Assumptions:

- D13 class 1=CKD.
- D14 class 1=kidney stone presence.

Limitations:

- D12 article class-order discrepancy.
- D14's Kaggle description is inconsistent about continuous versus binary target semantics.
- Article split ratio and seed are unknown.
- The kidney-only RPI cannot be compared to the article's 16-dataset RPI.
- Calibration was not used as a claim of exact reproduction.

## 20. Conclusion

The kidney contribution is implemented and validated. D12 and D13 generally retain strong performance across seeds, while D13/D12 leakage investigations found no evidence of obvious target leakage and identified clinically meaningful but potentially highly predictive features. D14 is much more uncertain because it is small, balanced, and sensitive to random splits.

The delivered results should be reported as a critical reproduction, not as exact article replication.

## Kidney deliverables checklist

- [x] Current branch verified as `feature/kidney-rami`.
- [x] `src/datasets/kidney.py` created.
- [x] D12, D13, and D14 downloaded and validated.
- [x] D12 target mapped as `ckd=1`, `notckd=0`.
- [x] D13 target verified as `Class`, 250/150.
- [x] D14 target mapped and uncertainty documented.
- [x] Three EDA notebooks created and executed.
- [x] Quick experiments executed.
- [x] Full six-seed experiments executed.
- [x] All six seed-analysis metrics generated.
- [x] D12/D13 feature-drop experiments executed.
- [x] Seed-42 article comparison generated.
- [x] Seed-42 integration and RPI files generated.
- [ ] Commit and push remain pending explicit approval.
- [ ] Pull Request remains pending explicit approval.
