# Software Environment Setup

## Purpose

This project uses Google Colab for implementation,
evaluation, explainability and reproducibility.

The reference verification environment used
Python 3.13.18 and the direct dependency versions
listed in requirements.txt.

These versions represent the verified reproduction
environment, not an independently established
historical training environment.

## Recommended runtime

- Google Colab
- CPU runtime
- Python 3.13
- Internet access for publisher dataset retrieval
- Sufficient memory and disk space for saved models

A GPU is not required for the validated evaluation
workflow.

## Installation

From the repository root in Colab, run:

    %pip install -r requirements.txt

Restart the Colab session after installation if
required, particularly when scientific libraries
have already been imported.

After restarting, return to the repository directory.

## Environment verification

Run the following command in a Colab code cell:

    !python setup/verify_environment.py

The verification script checks Python compatibility,
11 package versions, 11 package imports and six
basic scientific-library operations.

The expected total is 29 successful checks.

Do not bypass a failed package-version check.

If the current Colab Python major/minor version
differs from the reference environment, use a
compatible runtime where available or document and
validate the alternative environment before claiming
reproducibility.

Python patch-version differences are reported but
are not automatically treated as equivalent evidence.

## Dataset preparation

After successful environment verification, run:

    !python setup/prepare_dataset.py

The default dataset input directory is:

    /content/heart_disease_inputs

The setup script downloads the verified publisher
dataset and reconstructs eight additional files.

All nine files must match their expected SHA-256
fingerprints.

## Saved model security

Joblib model files use Python serialization.

Only deserialize trusted, verified project artefacts
in an appropriate environment.

A matching SHA-256 fingerprint confirms file identity
relative to a trusted reference. It does not establish
that arbitrary serialized content is safe.

## Limitations

The requirements file pins direct project dependencies
but is not a complete transitive dependency lockfile.

The standalone environment verification has been
tested in the existing reproduction environment.

A clean installation in a separate examiner runtime
requires additional validation.

This project is for academic research using synthetic
data and is not a clinical diagnostic system.
