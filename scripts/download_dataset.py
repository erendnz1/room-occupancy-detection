"""Download and extract the UCI Occupancy Detection source files."""

from __future__ import annotations

from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "uci_occupancy"
DATASET_URL = "https://archive.ics.uci.edu/static/public/357/occupancy+detection.zip"
EXPECTED_FILES = {"datatraining.txt", "datatest.txt", "datatest2.txt"}


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    archive_path = DATA_DIR / "occupancy_detection.zip"

    print(f"Downloading UCI dataset from {DATASET_URL}")
    with urlopen(DATASET_URL, timeout=60) as response, archive_path.open("wb") as archive:
        archive.write(response.read())

    with ZipFile(archive_path) as archive:
        members = {Path(name).name: name for name in archive.namelist()}
        missing = EXPECTED_FILES - members.keys()
        if missing:
            raise RuntimeError(f"The UCI archive is missing expected files: {sorted(missing)}")
        for filename in sorted(EXPECTED_FILES):
            destination = DATA_DIR / filename
            destination.write_bytes(archive.read(members[filename]))
            print(f"Extracted {destination.relative_to(PROJECT_ROOT)}")

    print("Dataset download is complete. The original train/test splits are preserved.")


if __name__ == "__main__":
    main()
