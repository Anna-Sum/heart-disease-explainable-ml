
"""
Verify the MSc heart disease research environment.

This script does not install packages, train models
or deserialize saved model artefacts.
"""

from importlib.metadata import version
from pathlib import Path

import argparse
import importlib
import json
import platform
import sys

EXPECTED_VERSIONS = {
    "numpy": "2.4.6",
    "pandas": "2.2.3",
    "scipy": "1.16.3",
    "scikit-learn": "1.6.1",
    "xgboost": "3.4.1",
    "shap": "0.54.1",
    "matplotlib": "3.10.0",
    "seaborn": "0.13.2",
    "joblib": "1.6.0",
    "Pillow": "11.3.0",
    "tqdm": "4.67.3"
}

IMPORT_NAMES = {
    "scikit-learn": "sklearn",
    "Pillow": "PIL"
}


def verify_environment():

    checks = []

    def record(name, passed, details):

        checks.append({

            "Check": name,

            "Status": (
                "PASS" if passed else "FAIL"
            ),

            "Details": str(details)
        })

        print(
            checks[-1]["Status"],
            "|", name,
            "|", details
        )

    print("Python:", platform.python_version())
    print("Platform:", platform.platform())
    print("Architecture:", platform.machine())

    # The reference Python minor version is required.
    # Patch differences are reported separately.

    python_compatible = (
        sys.version_info[:2] == (3, 13)
    )

    record(
        "Python major/minor version",
        python_compatible,
        platform.python_version()
    )

    print(
        "Exact reference Python patch matched:",
        platform.python_version() == "3.13.18"
    )

    # Verify package versions and importability.

    for package, expected in (
        EXPECTED_VERSIONS.items()
    ):

        try:

            installed = version(package)

            record(

                f"{package} version",

                installed == expected,

                f"Expected={expected}; "
                f"Installed={installed}"
            )

        except Exception as error:

            record(
                f"{package} version",
                False,
                error
            )

        try:

            module_name = IMPORT_NAMES.get(
                package,
                package
            )

            importlib.import_module(
                module_name
            )

            record(
                f"{package} import",
                True,
                module_name
            )

        except Exception as error:

            record(
                f"{package} import",
                False,
                error
            )

    # Basic scientific-library functionality.

    try:

        import numpy as np
        import pandas as pd

        from scipy.special import expit
        from sklearn.metrics import roc_auc_score

        from sklearn.model_selection import (
            train_test_split
        )

        from PIL import Image

        values = np.array(
            [1.0, 2.0, 3.0]
        )

        record(

            "NumPy numerical operation",

            bool(np.mean(values) == 2.0),

            "Mean of test array"
        )

        table = pd.DataFrame({
            "value": values
        })

        record(

            "Pandas DataFrame operation",

            table.shape == (3, 1),

            table.shape
        )

        record(

            "SciPy sigmoid operation",

            bool(expit(0.0) == 0.5),

            expit(0.0)
        )

        score = roc_auc_score(

            [0, 0, 1, 1],

            [0.1, 0.2, 0.8, 0.9]
        )

        record(

            "Scikit-learn metric operation",

            bool(score == 1.0),

            score
        )

        indices = np.arange(20)

        labels = np.array(
            [0, 1] * 10
        )

        train, test = train_test_split(

            indices,

            test_size=0.20,

            random_state=42,

            stratify=labels
        )

        record(

            "Scikit-learn stratified splitting",

            (
                len(train) == 16
                and len(test) == 4
                and len(
                    np.intersect1d(train, test)
                ) == 0
            ),

            f"Train={len(train)}; Test={len(test)}"
        )

        image = Image.new(
            "RGB",
            (10, 10)
        )

        record(

            "Pillow image operation",

            image.size == (10, 10),

            image.size
        )

    except Exception as error:

        record(
            "Scientific functionality",
            False,
            error
        )

    passed = sum(

        check["Status"] == "PASS"

        for check in checks
    )

    failed = len(checks) - passed

    print("\nENVIRONMENT VERIFICATION SUMMARY")

    print("Checks:", len(checks))
    print("Passed:", passed)
    print("Failed:", failed)

    return {

        "python_version":
            platform.python_version(),

        "reference_python_version":
            "3.13.18",

        "platform":
            platform.platform(),

        "architecture":
            platform.machine(),

        "checks": checks,

        "passed": passed,

        "failed": failed,

        "status": (
            "PASS"
            if failed == 0
            else "FAIL"
        )
    }


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--report",
        default=None
    )

    args = parser.parse_args()

    result = verify_environment()

    if args.report:

        report_path = Path(
            args.report
        )

        with report_path.open(
            "x",
            encoding="utf-8"
        ) as file:

            json.dump(
                result,
                file,
                indent=2,
                allow_nan=False
            )

    sys.exit(
        0 if result["failed"] == 0 else 1
    )
