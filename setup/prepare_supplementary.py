
"""Prepare verified supplementary heart disease artefacts."""

import argparse
import hashlib
import json
import shutil
import stat
import tempfile
import urllib.request
import zipfile

from pathlib import Path, PurePosixPath
from urllib.parse import urlparse


EXPECTED_MANIFEST_SHA256 = (
    "20d1ac37ba653322a592656ab335bf559"
    "817d6e9e395952b84058a1b7ac6f528"
)


def require(condition, message):

    if not condition:
        raise RuntimeError(message)


def sha256_stream(stream):

    digest = hashlib.sha256()

    for block in iter(
        lambda: stream.read(1024 * 1024),
        b""
    ):
        digest.update(block)

    return digest.hexdigest()


def sha256_file(path):

    with Path(path).open("rb") as stream:
        return sha256_stream(stream)


def safe_relative_path(value):

    path = PurePosixPath(value)

    require(
        bool(value)
        and not path.is_absolute()
        and ".." not in path.parts
        and "\\" not in value
        and ":" not in value
        and path.as_posix() == value,
        f"Unsafe relative path: {value}"
    )

    return path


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


def download_archive(url, destination, expected_size):

    require(
        urlparse(url).scheme == "https",
        "Only HTTPS download URLs are supported."
    )

    received = 0

    with urllib.request.urlopen(
        url,
        timeout=120
    ) as response:

        require(
            urlparse(response.geturl()).scheme == "https",
            "Download redirected outside HTTPS."
        )

        with destination.open("xb") as output:

            while True:

                block = response.read(1024 * 1024)

                if not block:
                    break

                received += len(block)

                require(
                    received <= expected_size,
                    "Download exceeds expected archive size."
                )

                output.write(block)

    require(
        received == expected_size,
        "Downloaded archive size differs."
    )


def prepare_archive(archive_path, manifest, input_root):

    require(
        archive_path.stat().st_size
        == manifest["archive_size_bytes"],
        "Archive size mismatch."
    )

    require(
        sha256_file(archive_path)
        == manifest["archive_sha256"],
        "Archive SHA-256 mismatch."
    )

    entries = manifest["files"]

    require(
        len(entries)
        == manifest["expected_file_count"]
        == 25,
        "Unexpected manifest file count."
    )

    entry_map = {}

    for entry in entries:

        name = entry["relative_path"]

        safe_relative_path(name)

        require(
            name not in entry_map,
            "Duplicate manifest entry."
        )

        entry_map[name] = entry

    require(
        sum(e["size_bytes"] for e in entries)
        == manifest["uncompressed_size_bytes"],
        "Manifest total size mismatch."
    )

    input_root = input_root.resolve()

    destinations = {}

    for name, entry in entry_map.items():

        relative = safe_relative_path(name)

        destination = input_root.joinpath(
            *relative.parts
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
                    f"Conflicting parent path: {name}"
                )

        if destination.exists():
            verify_file(destination, entry)

        destinations[name] = destination

    # Verify every archive member before extraction.

    with zipfile.ZipFile(archive_path, "r") as archive:

        members = archive.infolist()

        names = [member.filename for member in members]

        require(
            len(names) == len(set(names)) == 25,
            "Unexpected or duplicate archive members."
        )

        require(
            set(names) == set(entry_map),
            "Archive contents differ from manifest."
        )

        for member in members:

            name = member.filename

            safe_relative_path(name)

            mode = member.external_attr >> 16

            require(
                not member.is_dir()
                and not stat.S_ISLNK(mode),
                f"Unsupported archive member: {name}"
            )

            entry = entry_map[name]

            require(
                member.file_size == entry["size_bytes"],
                f"Internal size mismatch: {name}"
            )

            with archive.open(member, "r") as stream:

                digest = sha256_stream(stream)

            require(
                digest == entry["sha256"],
                f"Internal SHA-256 mismatch: {name}"
            )

        print("Archive internal verification: 25/25 PASS")

        # Extract only verified members.
        # Never overwrite an existing file.

        created_files = []

        try:

            for name, entry in entry_map.items():

                destination = destinations[name]

                if destination.exists():

                    verify_file(destination, entry)

                    action = "EXISTING IDENTICAL"

                else:

                    destination.parent.mkdir(
                        parents=True,
                        exist_ok=True
                    )

                    with archive.open(name, "r") as source:

                        with destination.open("xb") as output:

                            created_files.append(destination)

                            shutil.copyfileobj(
                                source,
                                output,
                                length=1024 * 1024
                            )

                    verify_file(destination, entry)

                    action = "EXTRACTED"

                print(f"PASS | {action} | {name}")

            for name, entry in entry_map.items():

                verify_file(
                    destinations[name],
                    entry
                )

        except Exception:

            # Remove only files created by this execution.

            for path in reversed(created_files):

                if path.exists():
                    path.unlink()

            raise

    print("Verified supplementary files: 25/25")
    print("Newly extracted files:", len(created_files))
    print("Existing identical files:", 25 - len(created_files))
    print("Models deserialised: 0")
    print("Status: SUPPLEMENTARY PREPARATION PASS")


def main():

    parser = argparse.ArgumentParser(
        description="Prepare verified supplementary artefacts."
    )

    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(__file__).with_name(
            "supplementary_artefact_manifest.json"
        )
    )

    parser.add_argument(
        "--input-root",
        type=Path,
        default=Path("/content/heart_disease_inputs")
    )

    source = parser.add_mutually_exclusive_group(
        required=True
    )

    source.add_argument("--archive", type=Path)

    source.add_argument("--url")

    args = parser.parse_args()

    require(
        sha256_file(args.manifest)
        == EXPECTED_MANIFEST_SHA256,
        "Manifest SHA-256 mismatch."
    )

    manifest = json.loads(
        args.manifest.read_text(encoding="utf-8")
    )

    require(
        manifest["manifest_version"] == 1,
        "Unsupported manifest version."
    )

    if args.archive:

        prepare_archive(
            args.archive,
            manifest,
            args.input_root
        )

    else:

        with tempfile.TemporaryDirectory(
            prefix="supplementary_download_"
        ) as folder:

            archive_path = (
                Path(folder) / manifest["archive_filename"]
            )

            download_archive(
                args.url,
                archive_path,
                manifest["archive_size_bytes"]
            )

            prepare_archive(
                archive_path,
                manifest,
                args.input_root
            )


if __name__ == "__main__":
    main()
