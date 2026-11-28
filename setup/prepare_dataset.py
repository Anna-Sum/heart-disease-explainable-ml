
"""
Prepare the verified dataset and deterministic indices.

MSc Information Technology research project.

Research use only. Not a clinical diagnostic system.

The original dataset is downloaded directly from the
publisher rather than redistributed with this project.
"""

from pathlib import Path
from io import BytesIO, StringIO
from urllib.request import urlopen
from importlib.metadata import version

import argparse
import hashlib
import json

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split


def sha256_bytes(content):

    return hashlib.sha256(content).hexdigest()


def npy_bytes(array):

    buffer = BytesIO()

    np.save(
        buffer,
        array,
        allow_pickle=False
    )

    return buffer.getvalue()


def verify_content(relative_path, content, manifest):

    reference = manifest["files"][relative_path]

    if len(content) != reference["size_bytes"]:

        raise ValueError(
            f"Size mismatch: {relative_path}"
        )

    if sha256_bytes(content) != reference["sha256"]:

        raise ValueError(
            f"SHA-256 mismatch: {relative_path}"
        )


def prepare_dataset(input_root, manifest_path):

    input_root = Path(input_root).resolve()

    manifest = json.loads(
        Path(manifest_path).read_text(
            encoding="utf-8"
        )
    )

    # Verify the reconstruction environment.

    for package, expected in (
        manifest["software_versions"].items()
    ):

        installed = version(package)

        if installed != expected:

            raise RuntimeError(
                f"{package}: expected {expected}, "
                f"found {installed}"
            )

    print("Software versions: VERIFIED")

    # Download the exact publisher dataset.

    print("Downloading verified publisher dataset...")

    with urlopen(
        manifest["publisher_download_url"],
        timeout=120
    ) as response:

        raw_content = response.read()

    verify_content(
        "data/raw_data.csv",
        raw_content,
        manifest
    )

    print("Publisher dataset SHA-256: VERIFIED")

    raw = pd.read_csv(
        BytesIO(raw_content)
    )

    if raw.shape != (100000, 26):

        raise ValueError(
            f"Unexpected dataset shape: {raw.shape}"
        )

    # Reconstruct the historical cleaned dataset.

    clean = raw.drop(
        columns=["previous_heart_event"]
    )

    assert clean.shape == (100000, 25)

    assert clean.isna().sum().sum() == 0

    assert clean.duplicated().sum() == 0

    clean_buffer = StringIO()

    clean.to_csv(
        clean_buffer,
        index=False
    )

    clean_content = (
        clean_buffer.getvalue().encode("utf-8")
    )

    # Reconstruct development and test partitions.

    train_indices, test_indices = train_test_split(

        np.arange(
            len(clean),
            dtype=np.int64
        ),

        test_size=0.20,

        random_state=42,

        stratify=clean["heart_disease"],

        shuffle=True
    )

    assert len(train_indices) == 80000

    assert len(test_indices) == 20000

    assert len(
        np.intersect1d(
            train_indices,
            test_indices
        )
    ) == 0

    # Reconstruct historical SHAP sampling.

    background_indices = (
        clean.iloc[train_indices]
        .sample(
            n=1000,
            random_state=42,
            replace=False
        )
        .index.to_numpy()
    )

    explanation_indices = (
        clean.iloc[test_indices]
        .sample(
            n=2000,
            random_state=42,
            replace=False
        )
        .index.to_numpy()
    )

    # Reconstruct the primary SHAP 500 subset.

    selected_positions = np.sort(

        np.random.default_rng(42).choice(

            len(explanation_indices),

            size=500,

            replace=False
        )
    )

    primary_explanation_indices = (
        explanation_indices[selected_positions]
    )

    # Prepare all nine files in memory.

    generated = {

        "data/raw_data.csv":
            raw_content,

        "data/clean_data.csv":
            clean_content,

        "data/train_indices.npy":
            npy_bytes(train_indices),

        "data/test_indices.npy":
            npy_bytes(test_indices),

        "data/shap_background_indices.npy":
            npy_bytes(background_indices),

        "data/shap_explanation_indices.npy":
            npy_bytes(explanation_indices),

        "specification_shap_500/data/"
        "background_indices.npy":
            npy_bytes(background_indices),

        "specification_shap_500/data/"
        "explanation_indices.npy":
            npy_bytes(primary_explanation_indices),

        "specification_shap_500/data/"
        "original_sample_positions.npy":
            npy_bytes(selected_positions)
    }

    assert set(generated) == set(
        manifest["files"]
    )

    # Verify all generated content before writing.

    for relative_path, content in generated.items():

        verify_content(
            relative_path,
            content,
            manifest
        )

    # Refuse to overwrite any mismatching existing file.

    for relative_path, content in generated.items():

        destination = (
            input_root / relative_path
        )

        if destination.exists():

            if destination.read_bytes() != content:

                raise FileExistsError(
                    "Existing file differs: "
                    f"{destination}"
                )

    # Write verified files only.

    for relative_path, content in generated.items():

        destination = (
            input_root / relative_path
        )

        destination.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not destination.exists():

            with destination.open("xb") as file:

                file.write(content)

        verify_content(
            relative_path,
            destination.read_bytes(),
            manifest
        )

        print(f"PASS: {relative_path}")

    print("\nDATASET PREPARATION COMPLETE")
    print("Verified files: 9/9")
    print("Development observations: 80000")
    print("Test observations: 20000")
    print("Historical SHAP observations: 2000")
    print("Primary SHAP observations: 500")
    print("Input directory:", input_root)

    return input_root


if __name__ == "__main__":

    parser = argparse.ArgumentParser(

        description=(
            "Prepare the verified heart disease "
            "research dataset and sampling indices."
        )
    )

    parser.add_argument(

        "--input-root",

        default="/content/heart_disease_inputs"
    )

    parser.add_argument(

        "--manifest",

        default=str(

            Path(__file__).resolve().parent
            / "dataset_reconstruction_manifest.json"
        )
    )

    args = parser.parse_args()

    prepare_dataset(
        args.input_root,
        args.manifest
    )
