# Examiner Quick Start

## Purpose

These instructions describe how to prepare and execute the
MSc heart disease prediction project using Google Colab.

The default execution route evaluates verified saved models.
Independent reproduction of the complete original training
experiment is not claimed.

The project uses synthetic data and is intended exclusively
for academic research.

Current distribution status:

PRIVATE RELEASE CANDIDATE - PUBLICATION CLEARANCE PENDING.

## Step 1 - Obtain the repository

Obtain an authorised copy of the repository.

Place the repository contents in the following Colab directory:

    /content/heart-disease-explainable-ml

The directory should contain README.md, requirements.txt,
notebooks/, setup/ and the associated evidence folders.

The public repository URL will be provided after publication
clearance and accessibility verification.

The following commands assume the repository is available
at the directory specified above.

## Step 2 - Verify the software environment

Run the following commands in a Google Colab code cell:

    %cd /content/heart-disease-explainable-ml
    !python setup/verify_environment.py

The reference verification environment used Python 3.13.18.

If dependency versions are missing or incompatible, consult:

    documentation/ENVIRONMENT_SETUP.md

The direct dependency installation command is:

    %pip install -r requirements.txt

Restart the Colab session if required, then repeat the
environment verification.

Installing Python packages does not change the underlying
Python interpreter version.

Do not proceed with saved-model execution if the required
environment checks fail.

Fresh dependency installation has not yet been independently
validated. A complete transitive dependency lock is not provided.

## Step 3 - Prepare repository runtime inputs

Run:

    !python setup/prepare_repository_inputs.py --input-root /content/heart_disease_inputs

Expected successful result:

    Repository runtime files: 44/44
    Status: REPOSITORY INPUT PREPARATION PASS

This script copies and verifies the repository runtime files
and figures using their recorded SHA-256 fingerprints.

Identical existing files are accepted without overwriting.

## Step 4 - Download and reconstruct dataset inputs

Run:

    !python setup/prepare_dataset.py --input-root /content/heart_disease_inputs

This script downloads the dataset from the verified,
commit-pinned publisher repository.

It reconstructs the cleaned dataset, development and final
test indices, and historical and primary SHAP sampling indices.

Expected result: nine downloaded or reconstructed files
matching their recorded fingerprints.

An internet connection to the publisher source is required.

The original and cleaned datasets are not distributed directly
within the proposed repository package.

## Step 5 - Prepare supplementary artefacts

Obtain an authorised copy of:

    heart_disease_supplementary_artefacts.zip

The archive contains ten saved model files and fifteen
derived research evidence files.

Compressed archive size: approximately 173.90 MiB.

Place the archive at:

    /content/heart_disease_supplementary_artefacts.zip

Run:

    !python setup/prepare_supplementary.py --archive /content/heart_disease_supplementary_artefacts.zip --input-root /content/heart_disease_inputs

Expected successful result:

    Verified supplementary files: 25/25
    Status: SUPPLEMENTARY PREPARATION PASS

The preparation script verifies the manifest fingerprint,
archive fingerprint and all 25 internal file fingerprints.

The script also supports an authorised direct HTTPS download
using its --url argument.

The HTTPS download branch has not yet been independently
tested against a public distribution endpoint.

The archive remains in private staging. A verified public
download link is not currently available.

Only trusted saved-model artefacts should be deserialised.

## Step 6 - Verify the combined input directory

The expected input allocation is:

| Input source | Files |
|---|---:|
| Repository runtime and figure files | 44 |
| Dataset and index reconstruction | 9 |
| Supplementary archive files | 25 |
| Total | 78 |

Run the following Python code in a Colab cell:

    from pathlib import Path

    input_root = Path("/content/heart_disease_inputs")

    prepared_files = [
        path for path in input_root.rglob("*")
        if path.is_file()
    ]

    print("Prepared input files:", len(prepared_files))

    assert len(prepared_files) == 78

The expected count assumes a dedicated input directory
without unrelated files.

The three preparation scripts perform individual file
integrity checks. The file count alone is not a substitute
for those checks.

## Step 7 - Execute the notebooks

Open working copies of the following notebooks in Google Colab.

Execute each notebook from top to bottom.

| Order | Notebook | Purpose |
|---|---|---|
| 1 | 01_Heart_Disease_Prediction.ipynb | Main implementation and model evaluation |
| 2 | 02_SHAP_Explainability.ipynb | Primary SHAP explanations |
| 3 | 03_Software_Testing.ipynb | Formal software verification |
| 4 | 04_Reproducibility_Verification.ipynb | Saved-model numerical reproduction |

All four notebooks are located in the notebooks/ directory.

Keep the main implementation notebook in its default
evaluation mode.

Optional training should be used only when explicitly
required. It may require additional computing resources.

Do not modify the clean reference notebooks.

Each notebook requires access to:

    /content/heart_disease_inputs

Colab local storage is runtime-specific. If a notebook opens
in a separate runtime, repeat Steps 1-6 in that runtime
as necessary.

Notebook-generated outputs should remain separate from the
verified reference inputs.

## Step 8 - Interpret the verification results

Previously recorded research and verification results include:

- Nine model-feature configurations.
- 180,000 reproduced predictions.
- 89 original formal software tests.
- 99 numerical metric and confusion count comparisons.
- Primary SHAP analysis using 500 final test records.
- Historical supplementary SHAP analysis using 2,000 records.

The release reproducibility review recorded six out of six
substantive evidence files and 58 out of 58 substantive
fields passing the reviewed equivalence checks.

Runtime metadata and warning-frequency differences were
documented and accepted without changing numerical tolerances.

These are previously observed results, not a guarantee
of identical future execution times, warning frequencies
or environment metadata.

Full independent model training reproduction is not claimed.

## Troubleshooting

### Environment verification fails

Consult documentation/ENVIRONMENT_SETUP.md.

Check the Python interpreter and direct dependency versions.

Do not bypass compatibility checks merely to obtain a
successful execution status.

### File fingerprint verification fails

Obtain the correct reference file or archive.

Do not disable the fingerprint verification.

### Existing input file conflicts

Investigate the conflicting file or prepare a separate,
clean input directory.

The preparation scripts do not silently overwrite
conflicting existing files.

### Supplementary download is unavailable

The archive is subject to documented redistribution conditions.

Use an authorised copy when available. Contact the project
researcher or supervisor for clarification.

### Colab runtime disconnects

Local runtime files may be lost when the session terminates.

Repeat the preparation steps before executing the notebooks
in a new runtime.

## Responsible use and release conditions

The dataset contains synthetic records and simulated wearable
measurements.

The project has not established external clinical validity
and must not be used to make medical decisions.

See README.md and documentation/release_governance/ for
dataset attribution, licensing assessment and release conditions.

Public repository access, public supplementary downloading,
fresh dependency installation and combined fresh-runtime
execution remain pending verification.
