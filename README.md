# An Explainable Machine Learning Framework for Heart Disease Prediction Using Synthetic Clinical, Lifestyle and Wearable Data

## 1. Project overview

This repository supports an individual MSc Information Technology
research project at the University of the West of Scotland.

The study investigates whether lifestyle information and simulated
wearable measurements improve heart disease classification beyond
clinical and demographic information.

Three machine learning algorithms are compared using progressively
expanded feature groups. SHAP is used to explain the selected model
and investigate correct and incorrect predictions.

This is an academic research prototype using synthetic data.
It is not a clinically validated diagnostic system.

## 2. Research question

What is the improvement in the classification of heart disease with
the addition of lifestyle information followed by simulated wearable
measurements compared to clinical and demographic information alone?

## 3. Research objectives

1. Critically compare relevant research and create a literature matrix
   of data sources, validation, explainability and limitations.
2. Document the dataset, label coding and feature groups; check data
   quality and potential leakage prior to training.
3. Repeatable preprocessing and train Logistic Regression,
   Random Forest and XGBoost.
4. Compare nine combinations of models and features with the same
   splitting sets and a different final test set.
5. Interpret the chosen model and explore true and false predictions
   using SHAP.
6. Deliver documented code, results and an individual discussion of
   findings, limitations, ethics and lessons learned.

## 4. Dataset and provenance

Dataset: Heart Disease Prediction Dataset 2026.

Publisher: Mohan Krishna Thalla.

Kaggle source:

https://www.kaggle.com/datasets/mohankrishnathalla/heart-disease-prediction-dataset-2026

Publisher repository:

https://github.com/mohan13krishna/Heart-Disease-Prediction-Dataset-2026

Verified publisher commit:

93210d47eabc1d4ac580756c4b71f6af4bc4a428

The dataset contains 100,000 synthetic records and 26 original
columns.

The previous_heart_event variable was excluded as a precaution
against potential outcome-related leakage.

The final modelling dataset contains 24 predictors and one
binary target.

The original Kaggle download version has not been independently
established. However, the commit-pinned publisher dataset was
verified to match the original research dataset byte for byte.

The dataset contains synthetic records rather than actual patient
observations. Wearable measurements are simulated.

## 5. Experimental design

- Group A: 16 clinical and demographic predictors.
- Group B: Group A plus six lifestyle predictors.
- Group C: Group B plus two simulated wearable predictors.
- Algorithms: Logistic Regression, Random Forest and XGBoost.
- Nine model-feature combinations.
- Fixed stratified 80/20 development and final test split.
- Development records: 80,000.
- Final test records: 20,000.
- Random seed: 42.
- Five-fold stratified development cross-validation.
- Fold-specific preprocessing through machine learning pipelines.
- One-hot encoding of categorical predictors.
- Standardisation of numerical predictors for Logistic Regression.
- ROC-AUC-based hyperparameter and SHAP model selection.
- Fixed classification threshold of 0.5.
- Majority-class baseline.
- Calibration and Brier score assessment.
- 1,000 paired bootstrap repetitions.

The final test set was excluded from model fitting and
hyperparameter selection. Initial dataset-level descriptive
analysis was conducted before splitting.

The primary SHAP analysis uses 500 final test records and
1,000 development background records.

The historical 2,000-record SHAP analysis is retained as
supplementary evidence. The primary 500-record analysis was
prepared retrospectively using a deterministic subset to align
with the submitted specification.

## 6. Principal findings

| Model | Group A ROC-AUC | Group B ROC-AUC | Group C ROC-AUC |
|---|---:|---:|---:|
| Logistic Regression | 0.838352 | 0.851867 | 0.853370 |
| Random Forest | 0.832944 | 0.843762 | 0.844925 |
| XGBoost | 0.837083 | 0.850733 | 0.851589 |

Logistic Regression with Group C was selected using development
cross-validation.

Its final test performance was:

| Metric | Result |
|---|---:|
| ROC-AUC | 0.853370 |
| Accuracy | 0.773250 |
| Precision | 0.764613 |
| Recall | 0.733832 |
| Specificity | 0.806936 |
| F1 score | 0.748906 |
| Brier score | 0.154996 |

Lifestyle predictors provided a larger improvement in ROC-AUC
than the additional simulated wearable predictors across all
three algorithms.

The observed lifestyle improvements ranged from approximately
1.08 to 1.37 ROC-AUC percentage points.

The additional wearable improvements ranged from approximately
0.086 to 0.150 ROC-AUC percentage points.

These results are specific to the synthetic dataset and
experimental configuration.

The publisher-described synthetic target-generation process
may favour models such as Logistic Regression. This is a
possible explanation rather than an experimentally established
causal finding.

## 7. Repository structure

    notebooks/
        01_Heart_Disease_Prediction.ipynb
        02_SHAP_Explainability.ipynb
        03_Software_Testing.ipynb
        04_Reproducibility_Verification.ipynb
    setup/
        prepare_dataset.py
        dataset_reconstruction_manifest.json
        verify_environment.py
        prepare_supplementary.py
        supplementary_artefact_manifest.json
        prepare_repository_inputs.py
        repository_runtime_manifest.json
    results/
    figures/
    specification_shap_500/
    testing/
    documentation/
    requirements.txt
    README.md
    EXAMINER_QUICK_START.md

## 8. Software environment

Google Colab is the reference execution platform.

The reference verification environment used Python 3.13.18.

Direct dependency versions are recorded in requirements.txt.

The environment verification script checks the reference
interpreter, dependency versions, imports and basic operations.

A complete transitive dependency lock and a fresh installation
from requirements.txt have not yet been independently verified.

See documentation/ENVIRONMENT_SETUP.md for further information.

## 9. Input preparation

The notebooks use the portable input directory:

    /content/heart_disease_inputs

Three preparation scripts are provided:

- setup/prepare_repository_inputs.py
- setup/prepare_dataset.py
- setup/prepare_supplementary.py

The complete prepared input allocation consists of:

| Input source | Files |
|---|---:|
| Repository runtime and figure files | 44 |
| Downloaded and reconstructed files | 9 |
| Supplementary archive files | 25 |
| Total | 78 |

Each preparation mechanism has passed its individual
file-integrity and execution checks.

Combined execution in a fresh runtime remains pending.

See EXAMINER_QUICK_START.md for the ordered execution instructions.

## 10. Supplementary artefacts

The supplementary ZIP archive contains ten saved model files
and fifteen derived research evidence files.

Archive filename:

    heart_disease_supplementary_artefacts.zip

Compressed size: approximately 173.90 MiB.

Uncompressed size: approximately 858.74 MiB.

Archive SHA-256:

    ff7073a45763c9246820c71d36d53699b5006de107248c17fffa676a75458e97

All 25 archive members passed size and SHA-256 verification.

Independent local extraction reproduced all 25 files.

Repeat execution, conflicting file rejection, modified manifest
rejection and invalid archive rejection were tested successfully.

The archive remains in private staging.

Public downloading has not yet been verified.

## 11. Notebook execution order

### 01 - Main implementation

Implements the heart disease classification framework.

The default evaluation mode uses the verified saved models.

An optional training mode is provided, but complete independent
reproduction of the original training experiment is not claimed.

### 02 - SHAP explainability

Examines the selected Logistic Regression Group C model using
the primary 500-record SHAP analysis.

Correct and incorrect predictions are investigated through
global and local explanations.

### 03 - Software testing

Checks data integrity, splitting, preprocessing, saved models,
evaluation metrics, bootstrap evidence and historical SHAP evidence.

The original formal software testing suite contains 89 tests.

### 04 - Reproducibility verification

Checks saved-model inference and numerical agreement with
historical experimental evidence.

The clean repository notebooks should be preserved.
Execution should use working copies.

## 12. Testing and reproducibility evidence

The original formal software testing suite passed 89/89 tests.

Saved-model reproducibility verification covered:

- Nine model configurations.
- 180,000 predictions.
- 63 metric comparisons.
- 36 confusion matrix count comparisons.
- 99 combined numerical checks.

All 99 combined checks passed.

The maximum observed probability difference was approximately
1.11e-16 and the maximum metric difference was approximately
8.33e-17, against a numerical tolerance of 1e-8.

The subsequent release reproducibility review recorded:

- Strict evidence file equivalence: 5/6.
- Strict field equivalence: 58/59.
- Reviewed substantive file equivalence: 6/6.
- Reviewed substantive field equivalence: 58/58.
- No new warning types.
- Documented metadata and warning-frequency differences.

The appropriate conclusion is saved-model inference reproduction
with documented runtime differences.

Full independent training reproduction has not been established.

## 13. Licensing and release conditions

The Kaggle licensing metadata and publisher documentation
contain a CC0/MIT licensing discrepancy.

The original and cleaned datasets are not included in the
proposed distribution package.

They are prepared locally using the verified publisher source
and deterministic reconstruction script.

Redistribution clearance for saved models, derived evidence
and other candidate research outputs remains pending.

The current package is a private release candidate, not an
approved public distribution.

See documentation/release_governance/ for the licensing
assessment and release conditions.

Only trusted saved-model files should be deserialised.

File fingerprints establish identity and integrity relative
to the reference evidence. They do not establish general
deserialisation safety.

## 14. Limitations and responsible use

- The dataset is synthetic.
- Wearable measurements are simulated.
- External clinical validation has not been demonstrated.
- Bootstrap intervals are exploratory, unadjusted for multiple
  comparisons and conditional on the fitted models.
- SHAP explanations describe model behaviour rather than
  causal medical relationships.
- Full independent model retraining remains unverified.
- Historical training environment versions remain unverified.

This project is intended for academic research and must not
be used to make medical decisions.

## 15. Academic attribution

Dataset attribution:

Mohan Krishna Thalla, Heart Disease Prediction Dataset 2026.

Relevant dataset, research and software sources are acknowledged
in the accompanying dissertation.

The dissertation provides the detailed literature review,
research methodology, implementation, evaluation, ethical
discussion and academic references.

## 16. Release status

PRIVATE RELEASE CANDIDATE - PUBLICATION CLEARANCE PENDING.

Public repository access, public supplementary retrieval,
fresh dependency installation and combined fresh-runtime
execution remain to be verified.
