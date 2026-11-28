
import argparse
import hashlib
import json
import shutil

from pathlib import Path, PurePosixPath

EXPECTED_MANIFEST_HASH = "6086f89f767f8da4f08e6f60686fc4b77d81a722e781eb199165c4c276ac6043"


def require(condition, message):

    if not condition:
        raise RuntimeError(message)


def sha256_file(path):

    digest = hashlib.sha256()

    with path.open("rb") as stream:

        for block in iter(
            lambda: stream.read(1024 * 1024),
            b""
        ):
            digest.update(block)

    return digest.hexdigest()


def verify_file(path, entry):

    require(
        path.is_file(),
        f"Missing file: {path}"
    )

    require(
        path.stat().st_size == entry["size_bytes"],
        f"Size mismatch: {path}"
    )

    require(
        sha256_file(path) == entry["sha256"],
        f"SHA-256 mismatch: {path}"
    )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--repository-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent
    )

    parser.add_argument(
        "--input-root",
        type=Path,
        default=Path("/content/heart_disease_inputs")
    )

    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(__file__).with_name(
            "repository_runtime_manifest.json"
        )
    )

    args = parser.parse_args()

    require(
        sha256_file(args.manifest)
        == EXPECTED_MANIFEST_HASH,
        "Manifest SHA-256 mismatch."
    )

    manifest = json.loads(
        args.manifest.read_text(encoding="utf-8")
    )

    entries = manifest["files"]

    require(
        manifest["manifest_version"] == 1,
        "Unsupported manifest version."
    )

    require(
        len(entries)
        == manifest["expected_file_count"]
        == 44,
        "Unexpected runtime file count."
    )

    repository_root = args.repository_root.resolve()
    input_root = args.input_root.resolve()

    require(
        repository_root != input_root
        and repository_root not in input_root.parents
        and input_root not in repository_root.parents,
        "Repository and input roots must be separate."
    )

    plan = []
    seen = set()

    for entry in entries:

        name = entry["relative_path"]
        relative = PurePosixPath(name)

        require(
            bool(name)
            and not relative.is_absolute()
            and ".." not in relative.parts
            and "\\" not in name
            and ":" not in name
            and relative.as_posix() == name,
            f"Unsafe relative path: {name}"
        )

        require(
            name not in seen,
            f"Duplicate path: {name}"
        )

        seen.add(name)

        source = repository_root.joinpath(
            *relative.parts
        )

        destination = input_root.joinpath(
            *relative.parts
        )

        require(
            repository_root in source.resolve().parents,
            f"Source escapes repository: {name}"
        )

        require(
            input_root in destination.resolve().parents,
            f"Destination escapes input root: {name}"
        )

        require(
            not destination.is_symlink(),
            f"Symbolic link destination: {name}"
        )

        for parent in destination.parents:

            if parent == input_root:
                break

            require(
                not parent.is_symlink(),
                f"Symbolic link parent: {name}"
            )

            if parent.exists():

                require(
                    parent.is_dir(),
                    f"Conflicting parent: {name}"
                )

        verify_file(source, entry)

        if destination.exists():
            verify_file(destination, entry)

        plan.append(
            (source, destination, entry)
        )

    created = []

    try:

        for source, destination, entry in plan:

            if not destination.exists():

                destination.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                with source.open("rb") as reader:

                    with destination.open("xb") as writer:

                        created.append(destination)

                        shutil.copyfileobj(
                            reader,
                            writer
                        )

            verify_file(destination, entry)

        for source, destination, entry in plan:

            verify_file(source, entry)
            verify_file(destination, entry)

    except Exception:

        for path in reversed(created):

            if path.exists():
                path.unlink()

        raise

    print("Repository runtime files: 44/44")
    print("New files copied:", len(created))
    print("Existing identical files:", 44 - len(created))
    print("Status: REPOSITORY INPUT PREPARATION PASS")


if __name__ == "__main__":
    main()
